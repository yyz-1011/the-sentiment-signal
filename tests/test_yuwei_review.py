"""Guard archived-fold replay and assistant-review joins with invented fixtures."""
from pathlib import Path
import sys
import tempfile
import unittest

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from replay_development_folds import load_pairs
from audit_yuwei_handoff import checked_semantic_review


class HandoffReviewTests(unittest.TestCase):
    def data(self):
        dev = pd.DataFrame({'source_record': [2, 1, 4, 3], 'text_group_id': ['a', 'a', 'b', 'b']})
        rows = []
        for fold, validation in [(1, {1, 2}), (2, {3, 4})]:
            for row in dev.itertuples():
                rows.append({'fold': fold, 'role': 'validation' if row.source_record in validation else 'train',
                             'source_record': row.source_record, 'text_group_id': row.text_group_id})
        return dev, pd.DataFrame(rows)

    def test_replay_keeps_source_order_when_manifest_rows_are_shuffled(self):
        dev, membership = self.data()
        fit, val = load_pairs(dev, membership.sample(frac=1, random_state=11))[0]
        self.assertEqual(fit.tolist(), [2, 3])
        self.assertEqual(val.tolist(), [0, 1])

    def test_reserved_or_unknown_record_cannot_enter_development(self):
        dev, membership = self.data()
        membership.loc[0, 'source_record'] = 99
        with self.assertRaisesRegex(ValueError, 'development IDs'):
            load_pairs(dev, membership)

    def test_replay_rejects_a_text_group_crossing_a_fold(self):
        dev, membership = self.data()
        for fold in [1, 2]:
            val_ids = {1, 3} if fold == 1 else {2, 4}
            mask = membership.fold.eq(fold)
            membership.loc[mask, 'role'] = membership.loc[mask, 'source_record'].map(
                lambda value: 'validation' if value in val_ids else 'train')
        with self.assertRaisesRegex(ValueError, 'text group'):
            load_pairs(dev, membership)

    def test_semantic_review_rejects_missing_ids_and_conflicting_duplicate_text(self):
        dev, _ = self.data()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'review.tsv'
            review = pd.DataFrame({'source_record': [1, 2, 3, 4],
                                   'assistant_label': ['positive', 'positive', 'negative', 'negative'],
                                   'reason': ['invented fixture'] * 4})
            review.iloc[:-1].to_csv(path, sep='\t', index=False)
            with self.assertRaisesRegex(ValueError, 'every source ID'):
                checked_semantic_review(dev, path)
            review.loc[1, 'assistant_label'] = 'negative'
            review.to_csv(path, sep='\t', index=False)
            with self.assertRaisesRegex(ValueError, 'Conflicting included labels'):
                checked_semantic_review(dev, path)


if __name__ == '__main__':
    unittest.main()
