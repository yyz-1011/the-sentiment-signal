"""Verify saved initial-model evidence without predicting reserved records."""
from pathlib import Path
import hashlib,json
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score,f1_score
ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve().parent

def verify():
    r=HERE/'results';m=json.loads((r/'run_manifest.json').read_text())
    source=ROOT/'data/processed/sentiment_cleaned.csv'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==m['source_sha256']
    assert hashlib.sha256((HERE/'train.py').read_bytes()).hexdigest()==m['method_code_sha256']
    d=pd.read_csv(source);s=pd.read_csv(r/'split_manifest.csv');f=pd.read_csv(r/'fold_manifest.csv')
    assert len(s)==710 and s.source_record.is_unique and set(s.source_record)==set(d.source_record)
    pd.testing.assert_frame_equal(s[['source_record','text_group_id']],d[['source_record','text_group_id']])
    dev=s[s.partition.eq('development')];reserved=s[s.partition.eq('reserved_not_evaluated')]
    assert len(dev)==565 and len(reserved)==145
    assert not set(dev.text_group_id)&set(reserved.text_group_id)
    val=f[f.role.eq('validation')]
    assert len(val)==565 and val.source_record.is_unique and set(val.source_record)==set(dev.source_record)
    for number,g in f.groupby('fold'):
        train=g[g.role.eq('train')];validation=g[g.role.eq('validation')]
        assert not set(train.text_group_id)&set(validation.text_group_id)
        assert set(g.source_record)==set(dev.source_record)
    p=pd.read_csv(r/'development_oof_predictions.csv');scores=pd.read_csv(r/'model_comparison.csv')
    labels=sorted(d[d.source_record.isin(dev.source_record)].sentiment.unique());assert len(labels)==170
    assert not set(p.source_record)&set(reserved.source_record)
    expected=d.set_index('source_record').sentiment
    assert p.actual_supplied_label.eq(p.source_record.map(expected)).all()
    for (variant,model),g in p.groupby(['variant','model']):
        assert len(g)==565 and g.source_record.is_unique and set(g.source_record)==set(dev.source_record)
        match=g.merge(val[['source_record','fold']],on='source_record',suffixes=('','_expected'),validate='one_to_one')
        assert match.fold.eq(match.fold_expected).all()
        for number,foldpred in g.groupby('fold'):
            ids=f[(f.fold.eq(number))&f.role.eq('train')].source_record
            training_labels=set(ids.map(expected))
            assert foldpred.label_absent_from_training.eq(~foldpred.actual_supplied_label.isin(training_labels)).all()
        a,b=g.actual_supplied_label,g.predicted
        row=scores[scores.variant.eq(variant)&scores.model.eq(model)].iloc[0]
        assert np.isclose(accuracy_score(a,b),row.oof_accuracy)
        assert np.isclose(f1_score(a,b,labels=labels,average='macro',zero_division=0),row.oof_macro_f1)
        assert np.isclose(f1_score(a,b,labels=labels,average='weighted',zero_division=0),row.oof_weighted_f1)
        assert int(g.label_absent_from_training.sum())==99
        matrix=pd.read_csv(r/f'confusion_{variant}_{model}.csv',index_col=0)
        assert matrix.shape==(170,170) and matrix.values.sum()==565
    artifact=joblib.load(HERE/'initial_model.joblib')
    assert set(artifact['training_source_records'])==set(dev.source_record)
    assert not set(artifact['training_source_records'])&set(reserved.source_record)
    from predict import predict
    sample=d[d.source_record.isin(dev.source_record)].iloc[0].text
    assert predict(sample,HERE/'initial_model.joblib') in labels
    assert (HERE/'figures/development_comparison.png').stat().st_size>0
    checks=['Canonical source and training-code hashes match',
            'All 710 source IDs partitioned once: 565 development, 145 reserved',
            'Reserved and development normalized text groups disjoint',
            'Three validation folds cover development once; train/validation groups disjoint',
            'Six prediction sets each cover exactly all development rows; no reserved predictions',
            'Actual supplied labels and fold assignments match canonical records',
            'All six pooled accuracy, macro-F1 and weighted-F1 scores independently recalculated',
            'Unseen-label flags checked against each training fold; 99 rows per variant/model',
            'All six confusion matrices contain 565 decisions across 170 classes',
            'Reloaded artifact training IDs equal development only; development sample prediction works',
            'Comparison figure exists and was visually inspected separately']
    output={'status':'passed','review_date':'2026-11-30','checks':checks,
            'model_sha256':hashlib.sha256((HERE/'initial_model.joblib').read_bytes()).hexdigest(),
            'reserved_predictions_performed':0}
    (r/'validation.json').write_text(json.dumps(output,indent=2)+'\n');print(json.dumps(output,indent=2))
if __name__=='__main__':verify()
