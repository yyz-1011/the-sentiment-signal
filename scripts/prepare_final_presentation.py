"""Build final scientific figures, source tables and a development-only frozen-model artifact."""
from pathlib import Path
import hashlib,json,re
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.metrics import accuracy_score,f1_score,confusion_matrix
from evaluate_sentiment import candidates,load_review,partition_indices,CLASSES
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'presentation/final';FIG=OUT/'figures';TABLE=OUT/'data'
PURPLE='#57068C';TEAL='#007F86';GREY='#6D6D6D';ORANGE='#C55321'
MAIN=['USA','UK','Canada','Australia','India']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,'axes.titlesize':19,'axes.labelsize':14,
                     'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','savefig.facecolor':'white'})
manifest=[]
def save(fig,name,caption,sources):
    fig.text(.02,.025,caption,fontsize=11,color='#444444',va='bottom')
    fig.savefig(FIG/(name+'.png'),dpi=220,bbox_inches='tight',pad_inches=.16)
    fig.savefig(FIG/(name+'.svg'),bbox_inches='tight',pad_inches=.16)
    svg=FIG/(name+'.svg')
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
    plt.close(fig);manifest.append({'figure':name,'caption':caption,'sources':sources})
def run():
    FIG.mkdir(parents=True,exist_ok=True);TABLE.mkdir(parents=True,exist_ok=True)
    merged,included=load_review(ROOT/'data/processed/sentiment_cleaned.csv',ROOT/'data/reviewed/adjudicated.csv')
    merged['geography']=merged.country.replace({'Scotland':'UK'})
    counts=merged.geography.value_counts().reindex(MAIN)
    coverage=pd.concat([counts,pd.Series({'Other 27 groups':len(merged)-counts.sum()})]).rename('posts')
    coverage.to_csv(TABLE/'country_coverage.csv',index_label='geography')
    fig,ax=plt.subplots(figsize=(11.8,5.4));fig.subplots_adjust(left=.19,right=.9,top=.86,bottom=.22)
    ax.barh(coverage.index,coverage.values,color=[PURPLE]*5+[GREY]);ax.invert_yaxis();ax.set_xlim(0,210);ax.set_xlabel('Posts, including exclusions')
    for i,n in enumerate(coverage):ax.text(n+3,i,str(n),va='center',weight='bold')
    ax.set_title('Five country groups contain 83.7% of posts',loc='left',pad=20)
    save(fig,'01_country_coverage','710 posts; all dates. Scotland (1 post) is grouped with UK. Other groups remain in the full tables.', ['data/processed/sentiment_cleaned.csv'])
    base=ROOT/'reports/final/yuwei'
    country=pd.read_csv(base/'tables/country_labels_and_exclusions.csv').set_index('geography').reindex(MAIN)
    sensitivity=pd.read_csv(base/'tables/positive_platform_sensitivity.csv').set_index('geography').reindex(MAIN)
    source=country.join(sensitivity[['standardized_positive_pct','minimum_classifiable_platform_cell']])
    source.to_csv(TABLE/'country_positive_share.csv')
    fig,ax=plt.subplots(figsize=(12.2,5.9));fig.subplots_adjust(left=.18,right=.77,top=.83,bottom=.24)
    for i,c in enumerate(MAIN):
        raw=source.loc[c,'positive_pct'];adj=source.loc[c,'standardized_positive_pct']
        ax.plot([raw,adj],[i,i],color=GREY,lw=2)
        ax.scatter(raw,i,s=105,color=PURPLE,label='Observed' if i==0 else None,zorder=3)
        ax.scatter(adj,i,s=80,marker='D',color=TEAL,label='Common platform mix' if i==0 else None,zorder=4)
        ax.text(73,i,f'{raw:.1f}%   n={int(source.loc[c,"included"])}\nExcluded: {int(source.loc[c,"exclude"])}',va='center',fontsize=12)
    ax.set_yticks(range(5),MAIN);ax.invert_yaxis();ax.set_xlim(40,72);ax.set_xlabel('Positive labels / classifiable posts (%)')
    ax.set_title('Platform weighting changes shares by at most 1.19 points',loc='left',pad=22)
    ax.legend(loc='upper left',bbox_to_anchor=(0,-.14),ncol=2,frameon=False,fontsize=12)
    save(fig,'02_country_positive_share','AI-assisted canonical labels; full-period main-five platform weights. No joint time adjustment.\nAlternative AI labels shift a main-country share by up to 3.92 points; no cultural inference.', ['reports/final/yuwei/tables/country_labels_and_exclusions.csv','reports/final/yuwei/tables/positive_platform_sensitivity.csv','reports/final/yuwei/tables/assistant_label_sensitivity.csv'])
    tests=pd.read_csv(ROOT/'reports/final/liwen/tables/exploratory_tests.csv').set_index('question')
    tests.to_csv(TABLE/'exploratory_tests.csv')
    fig,axes=plt.subplots(1,3,figsize=(13.5,5.2));fig.subplots_adjust(left=.06,right=.98,top=.77,bottom=.27,wspace=.4)
    groups=[(['Earlier','2023'],[60.40,60.29],'Positive share by period','positive_share_2023_vs_earlier',100),
            (['Facebook','Instagram','Twitter'],[58.99,62.50,59.38],'Positive share by platform','positive_share_by_platform',100),
            (['USA','Other four'],[66.7989,60.3448],'Mean recorded interactions','interactions_usa_vs_other_four',80)]
    for ax,(names,values,title,key,limit) in zip(axes,groups):
        row=tests.loc[key];ax.bar(range(len(names)),values,color=[PURPLE]+[TEAL]*(len(names)-1),width=.62)
        ax.set_xticks(range(len(names)),names,fontsize=11);ax.set_ylim(0,limit)
        ax.set_title(title+f'\nHolm p = {row.p_holm:.4f}; n = {int(row.n)}',fontsize=14,pad=18)
        ax.set_ylabel('%' if limit==100 else 'Likes + retweets per post',fontsize=12)
        for j,v in enumerate(values):ax.text(j,v+2,f'{v:.2f}',ha='center',fontsize=12)
    fig.suptitle('Exploratory tests retain null and non-null findings',fontsize=20,y=.98)
    save(fig,'03_exploratory_tests','Exact-text representatives; eligible blocks only; 4,999 within-block permutations, Holm adjustment across 3 tests.\nBar heights are unadjusted eligible-sample summaries; p-values use the blocked statistic. Synthetic data.', ['reports/final/liwen/tables/exploratory_tests.csv'])
    model=ROOT/'reports/final/model';summary=pd.read_csv(model/'development_summary.csv')
    primary=summary[summary.variant.eq('without_hashtags')].set_index('model').reindex(['majority','logistic','linear_svc'])
    testrows=[]
    for name in ['majority','linear_svc']:
        pred=pd.read_csv(model/f'test_predictions_{name}.csv')
        assert len(pred)==142 and pred.source_record.is_unique
        actual= included.set_index('source_record').reviewed_sentiment
        assert pred.actual.eq(pred.source_record.map(actual)).all()
        testrows.append({'model':name,'macro_f1':f1_score(pred.actual,pred.predicted,labels=CLASSES,average='macro'),
                         'accuracy':accuracy_score(pred.actual,pred.predicted),'posts':len(pred)})
        matrix=pd.read_csv(model/f'test_confusion_{name}.csv',index_col=0)
        assert np.array_equal(matrix.to_numpy(),confusion_matrix(pred.actual,pred.predicted,labels=CLASSES))
    test=pd.DataFrame(testrows).set_index('model');test.to_csv(TABLE/'archived_test_metrics_recalculated.csv');primary.to_csv(TABLE/'development_model_comparison.csv')
    fig,axes=plt.subplots(1,2,figsize=(12.2,5.4));fig.subplots_adjust(left=.16,right=.96,top=.8,bottom=.23,wspace=.72)
    names={'majority':'Majority','logistic':'Logistic','linear_svc':'Linear SVM'}
    for ax,frame,col,title in [(axes[0],primary,'mean','Grouped development\n544 posts; 4 folds'),(axes[1],test,'macro_f1','Archived reserved evaluation\n142 posts; fixed configuration')]:
        ax.barh([names[k] for k in frame.index],frame[col],color=[PURPLE if k=='linear_svc' else GREY for k in frame.index]);ax.invert_yaxis();ax.set_xlim(0,1);ax.set_title(title,fontsize=16,pad=18);ax.set_xlabel('Macro-F1')
        for j,v in enumerate(frame[col]):ax.text(v+.025,j,f'{v:.3f}',va='center',weight='bold')
    save(fig,'04_model_comparison','Three-class AI-assisted targets; text only; explicit hashtags removed; normalized text groups kept together.\nDevelopment values are mean fold F1; reserved values are pooled F1. Archived test predictions were checked, not regenerated.', ['reports/final/model/development_summary.csv','reports/final/model/test_predictions_majority.csv','reports/final/model/test_predictions_linear_svc.csv'])
    matrix=pd.read_csv(model/'test_confusion_linear_svc.csv',index_col=0);matrix.to_csv(TABLE/'final_confusion_matrix.csv')
    fig,ax=plt.subplots(figsize=(9.6,6.1));fig.subplots_adjust(left=.23,right=.9,top=.84,bottom=.25)
    ax.imshow(matrix.values,cmap='Purples',vmin=0,vmax=84)
    for i in range(3):
        for j in range(3):ax.text(j,i,str(matrix.iloc[i,j]),ha='center',va='center',fontsize=24,weight='bold',color='white' if matrix.iloc[i,j]>40 else '#222222')
    ax.set_xticks(range(3),[c.title() for c in CLASSES]);ax.set_yticks(range(3),[f'{c.title()} (n={int(matrix.iloc[i].sum())})' for i,c in enumerate(CLASSES)])
    ax.set_xlabel('Predicted label');ax.set_ylabel('Assigned label');ax.set_title('Only 4 of 15 neutral posts were recognized',pad=20)
    save(fig,'05_final_confusion_matrix','142 reserved posts. Recall: negative 62.8%, neutral 26.7%, positive 95.2%.\nAgreement with canonical AI-assisted targets; no external human-labeled validation.', ['reports/final/model/test_confusion_linear_svc.csv'])
    time=pd.read_csv(base/'tables/country_window_polarity.csv');subset=time[time.geography.isin(MAIN)&time.window.isin(['all','2023_Jan_Apr'])]
    subset.to_csv(TABLE/'time_window_sensitivity.csv',index=False)
    fig,ax=plt.subplots(figsize=(12.2,5.5));fig.subplots_adjust(left=.17,right=.8,top=.81,bottom=.25)
    for i,c in enumerate(MAIN):
        g=subset[subset.geography.eq(c)].set_index('window');a=g.loc['all'];b=g.loc['2023_Jan_Apr']
        ax.plot([a.positive_pct,b.positive_pct],[i,i],color=GREY)
        ax.scatter(a.positive_pct,i,color=PURPLE,s=90,label='All dates' if i==0 else None)
        ax.scatter(b.positive_pct,i,color=TEAL,s=80,marker='D',label='Jan–Apr 2023' if i==0 else None)
        ax.text(91,i,f'n={int(a.included)} / {int(b.included)}',va='center',fontsize=12)
    ax.set_yticks(range(5),MAIN);ax.invert_yaxis();ax.set_xlim(30,90);ax.set_xlabel('Positive labels / classifiable posts (%)');ax.set_title('Country rankings depend on the time window',loc='left',pad=22)
    ax.legend(loc='upper left',bbox_to_anchor=(0,-.14),ncol=2,frameon=False,fontsize=12)
    save(fig,'06_time_window_sensitivity','n labels show all dates / Jan–Apr 2023 classifiable posts. Sparse overlapping windows are descriptive.\nA shared date restriction improves comparability but does not make the synthetic sample representative.', ['reports/final/yuwei/tables/country_window_polarity.csv'])
    (OUT/'figure_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    # Reconstruct the frozen configuration on development only; no reserved prediction call.
    train,held=partition_indices(merged,included,ROOT/'initial_modeling/results/split_manifest.csv')
    dev=included.iloc[train].reset_index(drop=True);reserved=included.iloc[held]
    assert len(dev)==544 and len(reserved)==142
    assert not set(dev.text_group_id)&set(reserved.text_group_id)
    pipeline=candidates()['linear_svc']().fit(dev.text.str.replace(r'#\w+','',regex=True),dev.reviewed_sentiment)
    features=pipeline[0].get_feature_names_out();coef=pipeline[1].coef_;rows=[]
    for i,label in enumerate(pipeline[1].classes_):
        for rank,j in enumerate(np.argsort(coef[i])[-15:][::-1],1):rows.append({'class':label,'rank':rank,'term':features[j],'coefficient':coef[i,j]})
    pd.DataFrame(rows).to_csv(model/'top_model_terms.csv',index=False)
    artifact={'pipeline':pipeline,'training_source_records':dev.source_record.tolist(),'target_version':'team_reviewed_v1_20261130',
              'preprocessing':'Remove #\\w+ tokens before inference','sklearn_version':sklearn.__version__,
              'status':'Frozen-configuration reconstruction on 544 development posts; archived test not predicted again'}
    artifact_path=model/'final_polarity_pipeline.joblib';joblib.dump(artifact,artifact_path,compress=3)
    loaded=joblib.load(artifact_path);assert loaded['pipeline'].predict(['A wonderful afternoon.'])[0] in CLASSES
    receipt={'date':'2026-11-30','runtime_scikit_learn':sklearn.__version__,'fit_posts':len(dev),
             'reserved_posts_not_predicted':len(reserved),'reserved_predictions':0,
             'artifact_sha256':hashlib.sha256(artifact_path.read_bytes()).hexdigest(),
             'historical_test_runtime':'1.4.1.post1','artifact_is_original_historical_binary':False,
             'claim_limit':'Reconstructed frozen pipeline in declared current runtime; archived metrics belong to historical evaluation, not a newly scored binary.',
             'top_terms_limit':'Coefficients indicate conditional token associations, not causal effects or explanations of human emotion.'}
    (model/'artifact_manifest.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))
if __name__=='__main__':run()
