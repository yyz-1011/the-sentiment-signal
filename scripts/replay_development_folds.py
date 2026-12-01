"""Replay archived development folds; never predict or reopen reserved records."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn

from evaluate_sentiment import load_review, partition_indices, scores

ROOT = Path(__file__).resolve().parents[1]


def load_pairs(dev, membership):
    required = {'fold', 'role', 'source_record', 'text_group_id'}
    if not required.issubset(membership):
        raise ValueError('Incomplete archived fold membership.')
    if set(membership.role) != {'train', 'validation'}:
        raise ValueError('Unexpected fold roles.')
    expected = set(dev.source_record)
    if set(membership.source_record) != expected:
        raise ValueError('Fold membership must contain development IDs only.')
    ids = {value: i for i, value in enumerate(dev.source_record)}
    groups = dev.set_index('source_record').text_group_id
    if not membership.source_record.map(groups).eq(membership.text_group_id).all():
        raise ValueError('Archived text-group IDs changed.')
    validation = membership[membership.role.eq('validation')]
    if validation.source_record.duplicated().any() or set(validation.source_record) != expected:
        raise ValueError('Every development record must be validated exactly once.')
    pairs = []
    for _, frame in membership.groupby('fold', sort=True):
        fit = frame[frame.role.eq('train')]
        val = frame[frame.role.eq('validation')]
        if fit.source_record.duplicated().any() or val.source_record.duplicated().any():
            raise ValueError('Duplicate fold membership.')
        if set(fit.source_record) & set(val.source_record) or set(frame.source_record) != expected:
            raise ValueError('Train/validation membership is not a development partition.')
        if set(fit.text_group_id) & set(val.text_group_id):
            raise ValueError('An exact-text group crosses a development fold.')
        # Preserve the original DataFrame order within training and validation.
        pairs.append((np.array(sorted(ids[x] for x in fit.source_record)),
                      np.array(sorted(ids[x] for x in val.source_record))))
    return pairs


def replay(out):
    published = ROOT / 'reports/final/model'
    receipt = json.loads((published / 'evaluation_manifest.json').read_text())
    source = ROOT / 'data/processed/sentiment_cleaned.csv'
    labels = ROOT / 'data/reviewed/adjudicated.csv'
    for path, key in [(source, 'source'), (labels, 'reviewed_labels'),
                      (ROOT / 'scripts/evaluate_sentiment.py', 'pipeline')]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != receipt[key]:
            raise ValueError('Historical input/code hash changed: ' + str(path.relative_to(ROOT)))
    split = ROOT / 'initial_modeling/results/split_manifest.csv'
    if hashlib.sha256(split.read_bytes()).hexdigest() != receipt['input_split_manifest']:
        raise ValueError('Historical reserved boundary changed.')
    merged, included = load_review(source, labels)
    train, held = partition_indices(merged, included, split)
    dev = included.iloc[train].reset_index(drop=True)
    folds_path = published / 'development_fold_manifest.csv'
    pairs = load_pairs(dev, pd.read_csv(folds_path))
    clean = dev.text.str.replace(r'#\w+', '', regex=True)
    metrics, predictions = [], []
    for variant, text in [('without_hashtags', clean), ('original_text', dev.text)]:
        current, predicted, _ = scores(dev, pairs, text, variant)
        metrics.extend(current)
        predictions.extend(predicted)
    actual = pd.DataFrame(metrics)
    saved = pd.read_csv(published / 'development_scores.csv')
    keys = ['model', 'variant', 'fold']
    comparison = saved.merge(actual, on=keys, validate='one_to_one', suffixes=('_published', '_replayed'))
    comparison['macro_f1_difference'] = comparison.macro_f1_replayed - comparison.macro_f1_published
    oof = pd.DataFrame(predictions)
    if set(oof.source_record) & set(included.iloc[held].source_record):
        raise ValueError('Reserved records reached development predictions.')
    out.mkdir(parents=True, exist_ok=True)
    actual.to_csv(out / 'development_scores.csv', index=False)
    comparison.to_csv(out / 'score_comparison.csv', index=False)
    result = {'status': 'replayed', 'execution_actor': 'OpenAI Codex assistant',
              'development_posts': len(dev), 'reserved_posts_not_predicted': len(held),
              'development_folds': len(pairs), 'reserved_predictions': 0,
              'fold_manifest_sha256': hashlib.sha256(folds_path.read_bytes()).hexdigest(),
              'published_scikit_learn': receipt['scikit_learn'], 'runtime_scikit_learn': sklearn.__version__,
              'maximum_absolute_macro_f1_difference': float(comparison.macro_f1_difference.abs().max()),
              'matches_published_to_1e_10': bool(comparison.macro_f1_difference.abs().le(1e-10).all())}
    (out / 'replay_validation.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'generated/replay_development_folds')
    args = parser.parse_args()
    replay(args.out)
