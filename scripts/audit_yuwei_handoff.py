"""Audit country/platform evidence and a disclosed assistant semantic review."""
import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import classification_report

ROOT = Path(__file__).resolve().parents[1]
MAIN = ['USA', 'UK', 'Canada', 'Australia', 'India']
LABELS = ['negative', 'neutral', 'positive', 'exclude']
COLORS = ['#b9624b', '#b5b8b0', '#257166']
BASE = '5b0507578b3cb64be5b399f0ef484703bd16928a'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def counts(data, keys, label='reviewed_sentiment'):
    result = data.groupby(keys + [label]).size().unstack(fill_value=0).reindex(columns=LABELS, fill_value=0)
    result['included'] = result[LABELS[:3]].sum(axis=1)
    result['all_posts'] = result.included + result.exclude
    result['excluded_pct'] = 100 * result.exclude / result.all_posts
    for value in LABELS[:3]:
        result[value + '_pct'] = 100 * result[value] / result.included.replace(0, np.nan)
    return result


def compare_frame(expected, path, keys):
    actual = pd.read_csv(path).set_index(keys).sort_index()
    expected = expected.sort_index()
    pd.testing.assert_frame_equal(actual, expected[actual.columns], check_dtype=False,
                                  check_names=False, atol=1e-9, rtol=1e-10)


def checked_semantic_review(source, path):
    review = pd.read_csv(path, sep='\t', keep_default_na=False)
    if not {'source_record', 'assistant_label', 'reason'}.issubset(review):
        raise ValueError('Semantic review requires source_record, assistant_label and reason.')
    if review.source_record.duplicated().any() or set(review.source_record) != set(source.source_record):
        raise ValueError('Semantic review must cover every source ID exactly once.')
    if not review.assistant_label.isin(LABELS).all() or not review.reason.str.strip().ne('').all():
        raise ValueError('Every assistant decision needs an allowed label and a rationale.')
    merged = source.merge(review, on='source_record', validate='one_to_one')
    if merged[merged.assistant_label.ne('exclude')].groupby('text_group_id').assistant_label.nunique().gt(1).any():
        raise ValueError('Conflicting included labels within identical text groups.')
    return merged


def run(out, semantic):
    out.mkdir(parents=True, exist_ok=True)
    tables = out / 'tables'; figures = out / 'figures'; reviews = out / 'label_review'
    for path in [tables, figures, reviews]:
        path.mkdir(exist_ok=True)
    source_path = ROOT / 'data/processed/sentiment_cleaned.csv'
    label_path = ROOT / 'data/reviewed/adjudicated.csv'
    source_hash, label_hash = sha(source_path), sha(label_path)
    source = pd.read_csv(source_path)
    canonical = pd.read_csv(label_path, keep_default_na=False)
    if canonical.source_record.duplicated().any() or set(canonical.source_record) != set(source.source_record):
        raise ValueError('Canonical label join is not one-to-one and complete.')
    data = source.merge(canonical, on='source_record', validate='one_to_one')
    data['geography'] = data.country.replace({'Scotland': 'UK'})
    data['period'] = np.where(data.year.eq(2023), '2023', 'before 2023')
    data['month'] = pd.to_datetime(data.timestamp).dt.month
    checked = []
    country = counts(data, ['geography'])
    assert len(data) == 710 and data.source_record.is_unique and len(country) == 32
    assert int(data.country.eq('Scotland').sum()) == 1
    assert int(country.loc[MAIN, 'all_posts'].sum()) == 594
    assert int(country.included.sum()) == 686 and int(country.exclude.sum()) == 24
    saved = ROOT / 'reports/final/liwen/tables'
    for name, keys in [('country_polarity', ['geography']),
                       ('country_platform_polarity', ['geography', 'platform']),
                       ('country_period_polarity', ['geography', 'period'])]:
        compare_frame(counts(data, keys), saved / (name + '.csv'), keys)
        checked.append(name)
    summary = pd.read_csv(ROOT / 'reports/final/country/country_summary.csv').set_index('country_analysis')
    pd.testing.assert_series_equal(country.all_posts.sort_index(), summary.posts.sort_index(), check_names=False)
    country.to_csv(tables / 'country_labels_and_exclusions.csv')
    windows = {'all': data, 'before_2023': data[data.year.lt(2023)],
               '2023_observed': data[data.year.eq(2023)],
               '2020_2022': data[data.year.between(2020, 2022)],
               '2023_Jan_Apr': data[data.year.eq(2023) & data.month.le(4)]}
    interaction_audit = pd.concat({key: frame.groupby('geography').total_interactions.agg(
        ['size', 'mean', 'median']) for key, frame in windows.items()}, names=['window'])
    compare_frame(interaction_audit, saved / 'country_window_audit.csv', ['window', 'geography'])
    window_rows = []
    for key, frame in windows.items():
        result = counts(frame, ['geography']).reindex(country.index)
        result[LABELS + ['included', 'all_posts']] = result[LABELS + ['included', 'all_posts']].fillna(0).astype(int)
        result['window'] = key
        window_rows.append(result.reset_index())
    window_labels = pd.concat(window_rows, ignore_index=True)
    window_labels.to_csv(tables / 'country_window_polarity.csv', index=False)
    included_main = data[data.geography.isin(MAIN) & data.reviewed_sentiment.ne('exclude')].copy()
    included_main['positive_label'] = included_main.reviewed_sentiment.eq('positive').astype(int)
    reference = included_main.platform.value_counts(normalize=True).sort_index()
    cell = included_main.groupby(['geography', 'platform']).positive_label.agg(['size', 'mean'])
    assert cell['size'].min() >= 18
    positive = pd.DataFrame({'observed_positive_pct': 100 * included_main.groupby('geography').positive_label.mean(),
                            'standardized_positive_pct': 100 * cell['mean'].unstack().dot(reference),
                            'minimum_classifiable_platform_cell': cell['size'].groupby('geography').min()}).reindex(MAIN)
    compare_frame(positive, saved / 'positive_platform_sensitivity.csv', ['geography'])
    np.testing.assert_allclose(pd.read_csv(saved / 'platform_weights.csv', index_col=0).iloc[:, 0].sort_index(), reference)
    positive.to_csv(tables / 'positive_platform_sensitivity.csv')
    main_data = data[data.geography.isin(MAIN)]
    means = main_data.groupby(['geography', 'platform']).total_interactions.mean().unstack()
    scopes = {}
    for label, population in [('all_710_posts', data), ('main_five_594_posts', main_data)]:
        weights = population.platform.value_counts(normalize=True).sort_index()
        current = pd.DataFrame({'observed_mean': main_data.groupby('geography').total_interactions.mean(),
                                'standardized_mean': means.dot(weights)}).reindex(MAIN)
        current['change'] = current.standardized_mean - current.observed_mean
        scopes[label] = current
    compare_frame(scopes['all_710_posts'], saved / 'interaction_platform_sensitivity.csv', ['geography'])
    pd.concat(scopes, names=['reference_population']).to_csv(tables / 'interaction_reference_scope.csv')
    checked.extend(['country_window_audit', 'positive_platform_sensitivity', 'platform_weights',
                    'interaction_platform_sensitivity'])
    # Recompute historical platform and separate-column hashtag summaries from raw rows.
    old = ROOT / 'reports/eda/tables'
    selected = pd.read_csv(old / 'platform_sentiment_top10_pct_verified.csv').set_index('platform')
    subset = data[data.sentiment.isin(selected.columns)]
    denominator = subset.groupby('platform').size()
    pd.testing.assert_series_equal(denominator.sort_index(), pd.read_csv(old / 'platform_sentiment_top10_denominators.csv')
                                   .set_index('platform').subset_posts.sort_index(), check_names=False)
    proportions = pd.crosstab(subset.platform, subset.sentiment).reindex(columns=selected.columns).div(denominator, axis=0) * 100
    pd.testing.assert_frame_equal(proportions.sort_index(), selected.sort_index(), check_names=False, atol=1e-9)
    tags = data[['source_record', 'hashtag_list', 'total_interactions']].copy()
    tags['tag'] = tags.hashtag_list.map(json.loads)
    tags = tags.explode('tag')
    hashtag = tags.groupby('tag').agg(posts=('source_record', 'size'), mean_interactions=('total_interactions', 'mean'))
    pd.testing.assert_frame_equal(hashtag.sort_index(), pd.read_csv(old / 'hashtag_summary_verified.csv').set_index('tag').sort_index(),
                                  check_dtype=False, atol=1e-9)
    assert len(tags) == 1420 and len(hashtag) == 975 and data.hashtag_count.eq(2).all()
    embedded = int(data.text.str.contains(r'#\w+', regex=True).sum())
    assert embedded == 64
    checked.extend(['historical_platform_denominators', '975_hashtag_summaries'])
    # Paired hashtag scores and final scores are arithmetic checks, not a new test evaluation.
    model = ROOT / 'reports/final/model'
    scores = pd.read_csv(model / 'development_scores.csv')
    pairs = scores.pivot(index=['model', 'fold'], columns='variant', values='macro_f1')
    pairs['original_minus_without_hashtags'] = pairs.original_text - pairs.without_hashtags
    compare_frame(pairs, model / 'hashtag_sensitivity.csv', ['model', 'fold'])
    predictions = pd.read_csv(model / 'development_predictions.csv')
    membership = pd.read_csv(model / 'development_fold_manifest.csv')
    split = pd.read_csv(model / 'split_manifest.csv')
    reserved_ids = set(split.loc[split.partition.eq('test'), 'source_record'])
    assert not set(predictions.source_record) & reserved_ids
    assert predictions.groupby(['model', 'variant', 'source_record']).size().eq(1).all()
    val = membership[membership.role.eq('validation')].set_index('source_record')
    assert predictions.source_record.map(val.fold).eq(predictions.fold).all()
    assert predictions.groupby(['model', 'variant']).source_record.nunique().eq(544).all()
    assert split.groupby('text_group_id').partition.nunique().eq(1).all()
    for _, frame in membership.groupby('fold'):
        assert not set(frame.loc[frame.role.eq('train'), 'text_group_id']) & set(frame.loc[frame.role.eq('validation'), 'text_group_id'])
    archived_test = pd.read_csv(model / 'final_test_results.csv')
    for candidate in ['majority', 'linear_svc']:
        frame = pd.read_csv(model / ('test_predictions_' + candidate + '.csv'))
        assert set(frame.source_record) == reserved_ids and frame.source_record.is_unique
        assert frame.actual.eq(frame.source_record.map(canonical.set_index('source_record').reviewed_sentiment)).all()
        result = classification_report(frame.actual, frame.predicted, labels=LABELS[:3], output_dict=True, zero_division=0)
        for label in LABELS[:3] + ['macro avg']:
            row = archived_test[archived_test.model.eq(candidate) & archived_test.label.eq(label)].iloc[0]
            np.testing.assert_allclose([row['precision'], row.recall, row['f1-score'], row.support],
                                       [result[label][key] for key in ['precision', 'recall', 'f1-score', 'support']], atol=1e-12)
    checked.extend(['paired_hashtag_folds', 'archived_test_prediction_arithmetic'])
    exploratory = pd.read_csv(saved / 'exploratory_tests.csv').sort_values('p_raw')
    holm = (exploratory.p_raw * np.arange(len(exploratory), 0, -1)).cummax().clip(upper=1)
    np.testing.assert_allclose(holm, exploratory.p_holm)
    regenerated_tests = pd.read_csv(ROOT / 'generated/final/liwen/tables/exploratory_tests.csv').set_index('question')
    compare_frame(regenerated_tests, saved / 'exploratory_tests.csv', ['question'])
    checked.append('rerun_block_permutations_and_Holm')
    # The assistant review was drafted from source text before this comparison join.
    semantic_data = checked_semantic_review(data, semantic)
    assignment = pd.read_csv(ROOT / 'data/label_review/v1/assignment_manifest.csv')
    semantic_data = semantic_data.merge(assignment, on='source_record', validate='one_to_one')
    semantic_data['changed_from_canonical'] = semantic_data.assistant_label.ne(semantic_data.reviewed_sentiment)
    semantic_data['review_actor'] = 'OpenAI Codex assistant'
    semantic_data['human_confirmation'] = ''
    columns = ['source_record', 'text', 'reviewed_sentiment', 'assistant_label', 'reason',
               'changed_from_canonical', 'batch', 'reviewer_1', 'reviewer_2', 'adjudicator', 'review_actor', 'human_confirmation']
    semantic_data[columns].to_csv(reviews / 'all_710_assistant_reviews.csv', index=False)
    yuwei = semantic_data.reviewer_1.eq('Yuwei') | semantic_data.reviewer_2.eq('Yuwei')
    semantic_data.loc[yuwei, columns].to_csv(reviews / 'yuwei_B_C_437_assistant_reviews.csv', index=False)
    semantic_data.loc[semantic_data.adjudicator.eq('Yuwei'), columns].to_csv(reviews / 'pilot_A_273_assistant_opinions.csv', index=False)
    semantic_data.loc[semantic_data.changed_from_canonical, columns].to_csv(reviews / 'proposed_revisions_for_team.csv', index=False)
    proposal = semantic_data[['source_record', 'assistant_label', 'reason']].rename(
        columns={'assistant_label': 'reviewed_sentiment', 'reason': 'decision_note'})
    proposal.decision_note = 'AI assistant proposed revision/check; not human-adjudicated: ' + proposal.decision_note
    proposal.to_csv(reviews / 'assistant_proposed_labels_not_approved.csv', index=False)
    alternative = counts(semantic_data, ['geography'], 'assistant_label')
    sensitivity = country[['all_posts', 'included', 'exclude', 'positive_pct']].join(
        alternative[['included', 'exclude', 'positive_pct']], rsuffix='_assistant')
    sensitivity['positive_share_change_pp'] = sensitivity.positive_pct_assistant - sensitivity.positive_pct
    sensitivity.to_csv(tables / 'assistant_label_sensitivity.csv')
    label_receipt = {'reviewed_rows': len(semantic_data), 'assistant_counts': proposal.reviewed_sentiment.value_counts().to_dict(),
                     'canonical_counts': canonical.reviewed_sentiment.value_counts().to_dict(),
                     'unchanged_decisions': int((~semantic_data.changed_from_canonical).sum()),
                     'proposed_revisions': int(semantic_data.changed_from_canonical.sum()),
                     'Yuwei_B_C_records': int(yuwei.sum()), 'pilot_A_scope_records': int(semantic_data.adjudicator.eq('Yuwei').sum()),
                     'assistant_review_complete': True, 'human_review_or_signatures_created': False,
                     'canonical_labels_modified': False, 'reserved_test_retrained_or_reopened': False,
                     'method': 'Direct semantic review of all post texts with individual rationale; project context known; not blind human annotation.'}
    (reviews / 'review_summary.json').write_text(json.dumps(label_receipt, indent=2) + '\n', encoding='utf-8')
    # Publication figures make both denominator and exclusion count visible.
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={'width_ratios': [2.2, 1]})
    main = country.reindex(MAIN)
    left = np.zeros(len(MAIN))
    for value, color in zip(LABELS[:3], COLORS):
        axes[0].barh(MAIN, main[value + '_pct'], left=left, color=color, label=value.capitalize())
        left += main[value + '_pct'].to_numpy()
    for i, row in enumerate(main.itertuples()):
        axes[0].text(101, i, f'n={row.included}; {row.exclude} excluded', va='center', fontsize=9)
    axes[0].set_xlim(0, 145); axes[0].set_xticks([0, 25, 50, 75, 100]); axes[0].invert_yaxis()
    axes[0].set_xlabel('Share among classifiable posts (%)'); axes[0].legend(loc='lower left', bbox_to_anchor=(0, 1.02), ncol=3)
    axes[1].barh(MAIN, main.excluded_pct, color='#777571'); axes[1].invert_yaxis()
    axes[1].set_xlabel('Excluded / all country posts (%)')
    fig.suptitle('Country polarity and exclusions — canonical AI-assisted labels', y=1.03)
    fig.tight_layout(); fig.savefig(figures / '01_country_polarity_and_exclusions.png', dpi=170, bbox_inches='tight')
    fig.savefig(figures / '01_country_polarity_and_exclusions.svg', bbox_inches='tight'); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 5))
    matrix = window_labels[window_labels.geography.isin(MAIN)].pivot(index='geography', columns='window', values='positive_pct').reindex(index=MAIN, columns=list(windows))
    support = window_labels[window_labels.geography.isin(MAIN)].pivot(index='geography', columns='window', values='included').reindex_like(matrix)
    image = ax.imshow(matrix.to_numpy(), cmap='YlGnBu', vmin=0, vmax=100, aspect='auto')
    for i in range(len(MAIN)):
        for j in range(len(windows)):
            value = matrix.iloc[i, j]; n = int(support.iloc[i, j])
            ax.text(j, i, 'no posts' if not n else f'{value:.1f}%\nn={n}', ha='center', va='center',
                    color='white' if value >= 58 else '#132829', fontsize=10)
    ax.set_yticks(range(len(MAIN)), MAIN); ax.set_xticks(range(5), ['All dates', 'Before 2023', 'Observed 2023', '2020–2022', 'Jan–Apr 2023'])
    ax.set_title('Positive share and classifiable support in the five existing windows')
    fig.colorbar(image, ax=ax, label='Positive share (%)'); fig.tight_layout()
    fig.savefig(figures / '02_polarity_time_windows.png', dpi=170, bbox_inches='tight')
    fig.savefig(figures / '02_polarity_time_windows.svg', bbox_inches='tight'); plt.close(fig)
    result = {'base_commit': BASE, 'execution_actor': 'OpenAI Codex assistant', 'source_sha256': source_hash,
              'canonical_labels_sha256': label_hash, 'checks_passed': checked,
              'all_710_country_joined_once': True, 'canonical_included': 686, 'canonical_excluded': 24,
              'separate_column_hashtags': 1420, 'distinct_hashtags': 975, 'texts_with_embedded_hashtags': embedded,
              'selected_original_label_platform_denominators': denominator.to_dict(),
              'maximum_positive_platform_shift_pp': float((positive.standardized_positive_pct - positive.observed_positive_pct).abs().max()),
              'interaction_max_shift_by_reference': {key: float(frame.change.abs().max()) for key, frame in scopes.items()},
              'main_country_max_assistant_share_change_pp': float(sensitivity.loc[MAIN].positive_share_change_pp.abs().max()),
              'label_review': label_receipt, 'human_signoff_claimed': False, 'reserved_test_reopened': False}
    assert sha(source_path) == source_hash and sha(label_path) == label_hash
    (out / 'audit_validation.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    body = ['<!doctype html><html lang="en"><meta charset="utf-8"><title>Yuwei country review</title>',
            '<style>body{font:17px/1.6 system-ui;max-width:1100px;margin:40px auto;padding:0 24px;color:#183330}h1,h2{line-height:1.2}table{border-collapse:collapse;font-size:14px}td,th{border:1px solid #ccd7d1;padding:7px}img{max-width:100%}.note{background:#eef4ee;padding:18px}</style>',
            '<h1>Country findings and review handoff</h1><p class="note">Prepared for Yuwei. Computations and semantic review by OpenAI Codex assistant. Human sign-off remains separate. Canonical labels and published model results are preserved.</p>',
            '<h2>Three findings for the presentation</h2><ol><li>The five largest groups contain 594/710 posts, but calendar coverage and classifiable support differ. A common year does not mean common observed months.</li><li>Under the canonical AI-assisted labels, USA has 117/180 positive posts (65.0%) and India 33/65 (50.8%). Common platform weighting changes a share by at most 1.19 percentage points. This is a sample comparison, not a cultural effect.</li><li>Recorded interactions and polarity tell different stories. USA leads the main-country interaction means in the five specified windows, while Australia leads positive share in observed 2023 with only 14 classifiable posts. Window support and the chosen outcome must accompany a conclusion.</li></ol>',
            '<p class="note">All 710 texts received assistant review and a rationale. There are 22 proposed differences from the canonical labels. Their adoption is not assumed. Under that unapproved sensitivity version, the maximum main-country positive-share shift is 3.92 percentage points and the all-date ordering of the five groups is unchanged. This is not an inter-human agreement study.</p>',
            '<h2>Country polarity and excluded records</h2>', main.round(3).to_html(),
            '<h2>Platform composition sensitivity</h2>', positive.round(4).to_html(),
            '<h2>Assistant label sensitivity — proposals, not approved targets</h2>', sensitivity.loc[MAIN].round(3).to_html()]
    for path in sorted(figures.glob('*.png')):
        body.append('<img alt="' + html.escape(path.stem) + '" src="data:image/png;base64,' + base64.b64encode(path.read_bytes()).decode() + '">')
    body.extend(['<h2>Verification</h2><pre>' + html.escape(json.dumps(result, indent=2)) + '</pre></html>'])
    (out / 'report.html').write_text('\n'.join(body), encoding='utf-8')
    print(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'generated/final/yuwei')
    parser.add_argument('--semantic-review', type=Path, default=ROOT / 'reports/final/yuwei/label_review/semantic_review.tsv')
    args = parser.parse_args()
    run(args.out, args.semantic_review)
