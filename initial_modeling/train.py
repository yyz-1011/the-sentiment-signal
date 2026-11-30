"""Reproduce initial emotion-label modeling; reserved text groups remain unevaluated."""
from pathlib import Path
import hashlib
import json
import platform
import re
import sys
import time
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data/processed/sentiment_cleaned.csv'
EXPECTED='4c38dc7cc2a8a06a96c13e989541c024ce31e9ee6af890a5f429fbe1f892ec6a'
SEED=6074

def clean(text):return text.map(lambda t:re.sub(r'#\w+','',t))
def factories():
    vectorizer=lambda:TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True)
    return {'majority':lambda:DummyClassifier(strategy='most_frequent'),
            'logistic_regression':lambda:make_pipeline(vectorizer(),LogisticRegression(C=1,max_iter=2000,random_state=SEED)),
            'linear_svm':lambda:make_pipeline(vectorizer(),LinearSVC(C=1,random_state=SEED,max_iter=5000))}

def run(out):
    rawhash=hashlib.sha256(SOURCE.read_bytes()).hexdigest();assert rawhash==EXPECTED
    d=pd.read_csv(SOURCE);assert d.shape==(710,26)
    # Holdout selection uses only IDs/groups, never country, publisher labels or scores.
    develop,reserved=next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=SEED).split(d,groups=d.text_group_id))
    assert not set(d.iloc[develop].text_group_id)&set(d.iloc[reserved].text_group_id)
    dev=d.iloc[develop].reset_index(drop=True)
    labels=sorted(dev.sentiment.unique())
    folds=list(GroupKFold(n_splits=3,shuffle=True,random_state=SEED).split(dev,groups=dev.text_group_id))
    out.mkdir(parents=True,exist_ok=True);res=out/'results';res.mkdir(exist_ok=True)
    figures=out/'figures';figures.mkdir(exist_ok=True)
    split=d[['source_record','text_group_id']].copy();split['partition']='development';split.loc[reserved,'partition']='reserved_not_evaluated'
    split.to_csv(res/'split_manifest.csv',index=False)
    dev.sentiment.value_counts().rename_axis('supplied_label').rename('posts').to_csv(res/'development_label_support.csv')
    foldrows=[];diagnostic=[]
    for number,(fit,val) in enumerate(folds,1):
        a,b=dev.iloc[fit],dev.iloc[val]
        assert not set(a.text_group_id)&set(b.text_group_id)
        unseen=~b.sentiment.isin(a.sentiment)
        diagnostic.append({'fold':number,'training_rows':len(a),'validation_rows':len(b),
                           'training_labels':a.sentiment.nunique(),'validation_labels':b.sentiment.nunique(),
                           'validation_rows_label_absent_from_training':int(unseen.sum()),
                           'validation_singleton_rows':int(b.sentiment.map(dev.sentiment.value_counts()).eq(1).sum())})
        for role,frame in [('train',a),('validation',b)]:
            foldrows.extend({'fold':number,'role':role,'source_record':int(row.source_record),'text_group_id':row.text_group_id} for row in frame.itertuples())
    pd.DataFrame(foldrows).to_csv(res/'fold_manifest.csv',index=False)
    pd.DataFrame(diagnostic).to_csv(res/'fold_support_diagnostics.csv',index=False)
    scores=[];predictions=[];classes=[]
    for variant,text in [('without_explicit_hashtags',clean(dev.text)),('original_text',dev.text)]:
        for name,factory in factories().items():
            guesses=np.empty(len(dev),dtype=object);seen=np.zeros(len(dev),dtype=int)
            for number,(fit,val) in enumerate(folds,1):
                start=time.perf_counter();model=factory().fit(text.iloc[fit],dev.sentiment.iloc[fit]);pred=model.predict(text.iloc[val])
                guesses[val]=pred;seen[val]+=1
                scores.append({'variant':variant,'model':name,'fold':number,'validation_rows':len(val),
                               'accuracy':accuracy_score(dev.sentiment.iloc[val],pred),
                               'macro_f1_fixed_development_labels':f1_score(dev.sentiment.iloc[val],pred,labels=labels,average='macro',zero_division=0),
                               'fit_and_predict_seconds':time.perf_counter()-start})
                training_labels=set(dev.sentiment.iloc[fit])
                for index,prediction in zip(val,pred):
                    row=dev.iloc[index]
                    predictions.append({'variant':variant,'model':name,'fold':number,'source_record':int(row.source_record),
                                        'text_group_id':row.text_group_id,'actual_supplied_label':row.sentiment,'predicted':prediction,
                                        'label_absent_from_training':row.sentiment not in training_labels})
            assert (seen==1).all()
            report=classification_report(dev.sentiment,guesses,labels=labels,output_dict=True,zero_division=0)
            for label in labels:classes.append({'variant':variant,'model':name,'label':label,**report[label]})
            matrix=confusion_matrix(dev.sentiment,guesses,labels=labels)
            pd.DataFrame(matrix,index=labels,columns=labels).rename_axis('actual_supplied_label').to_csv(res/f'confusion_{variant}_{name}.csv')
    foldmetrics=pd.DataFrame(scores);foldmetrics.to_csv(res/'fold_metrics.csv',index=False)
    pred=pd.DataFrame(predictions);pred.to_csv(res/'development_oof_predictions.csv',index=False)
    pd.DataFrame(classes).to_csv(res/'per_class_metrics.csv',index=False)
    summary=[]
    for (variant,name),g in pred.groupby(['variant','model']):
        actual,guess=g.actual_supplied_label,g.predicted
        unseen=g.label_absent_from_training
        summary.append({'variant':variant,'model':name,'oof_rows':len(g),
                        'oof_accuracy':accuracy_score(actual,guess),'oof_macro_f1':f1_score(actual,guess,labels=labels,average='macro',zero_division=0),
                        'oof_weighted_f1':f1_score(actual,guess,labels=labels,average='weighted',zero_division=0),
                        'unseen_label_rows':int(unseen.sum()),'seen_label_accuracy':accuracy_score(actual[~unseen],guess[~unseen]),
                        'fold_accuracy_min':foldmetrics.query('variant == @variant and model == @name').accuracy.min(),
                        'fold_accuracy_max':foldmetrics.query('variant == @variant and model == @name').accuracy.max()})
    summary=pd.DataFrame(summary).sort_values(['variant','model']);summary.to_csv(res/'model_comparison.csv',index=False)
    primary=summary[summary.variant.eq('without_explicit_hashtags')]
    winner=primary[primary.model.ne('majority')].sort_values(['oof_macro_f1','model'],ascending=[False,True]).iloc[0].model
    p=pred[pred.variant.eq('without_explicit_hashtags')&pred.model.eq(winner)]
    errors=p[p.actual_supplied_label.ne(p.predicted)].merge(dev[['source_record','text','country','platform']],on='source_record',validate='one_to_one')
    errors.to_csv(res/'selected_model_development_errors.csv',index=False)
    errors.groupby(['actual_supplied_label','predicted']).size().rename('errors').sort_values(ascending=False).to_csv(res/'error_pairs.csv')
    model=factories()[winner]().fit(clean(dev.text),dev.sentiment)
    artifact={'pipeline':model,'target':'publisher-supplied emotion label; not independently reviewed',
              'preprocessing':r'remove explicit hashtag tokens using re.sub(r"#\w+", "", text)',
              'selected_model':winner,'source_sha256':rawhash,'training_source_records':dev.source_record.tolist(),
              'reserved_rows_not_used_for_fit':len(reserved),'sklearn_version':sklearn.__version__}
    joblib.dump(artifact,out/'initial_model.joblib',compress=3)
    # Simple plot shows development estimates; the reserved set is never predicted.
    fig,axes=plt.subplots(1,2,figsize=(11,4.8))
    colors=['#087F8C' if n==winner else '#6870BE' for n in primary.model]
    for ax,metric,title in [(axes[0],'oof_macro_f1','Development out-of-fold macro-F1'),(axes[1],'oof_accuracy','Development out-of-fold accuracy')]:
        ax.barh(primary.model,primary[metric],color=colors);ax.set_xlim(0,1);ax.set_title(title,fontsize=12)
        for i,value in enumerate(primary[metric]):ax.text(value+.01,i,f'{value:.3f}',va='center')
        ax.spines[['top','right']].set_visible(False)
    fig.suptitle('Initial models predicting supplied emotion labels',fontsize=14)
    fig.text(.01,.015,'Three grouped folds on development data only. Original sparse labels; no human-reviewed polarity or final-test claim.',fontsize=9)
    fig.tight_layout(rect=(0,.055,1,.93));fig.savefig(figures/'development_comparison.png',dpi=160);plt.close(fig)
    manifest={'source_sha256':rawhash,'seed':SEED,'source_rows':len(d),'source_emotion_labels':int(d.sentiment.nunique()),
              'development_rows':len(dev),'development_text_groups':int(dev.text_group_id.nunique()),
              'development_labels':len(labels),'development_singleton_labels':int(dev.sentiment.value_counts().eq(1).sum()),
              'reserved_rows':len(reserved),'reserved_text_groups':int(d.iloc[reserved].text_group_id.nunique()),
              'reserved_labels_used_for_evaluation':False,'final_test_opened':False,'development_folds':3,
              'primary_metric':'Pooled development out-of-fold macro-F1 over every development label (all have positive support)',
              'primary_variant':'without_explicit_hashtags','selected_model':winner,
              'target_review_status':'publisher-supplied; independent human review pending',
              'models_fit_to_project_development_data':list(factories()),'text_variants_evaluated':2,'cross_validation_model_fits':18,'development_refit_count':1,
              'refit_artifact':'initial_model.joblib; selected initial pipeline fitted on development rows only',
              'macro_zero_division':0,'vocabulary_fit_within_folds':True,'cross_group_overlap':0,
              'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scikit_learn':sklearn.__version__,
              'method_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (res/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==rawhash
    print(summary.to_string(index=False));print(json.dumps(manifest,indent=2))

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=ROOT/'generated/initial_modeling')
    a=parser.parse_args();run(a.out)
