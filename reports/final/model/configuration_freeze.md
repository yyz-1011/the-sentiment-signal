# Polarity model configuration freeze

Recorded 30 November 2026 by Codex against GitHub main commit `01003f0c185e63cd9c41f94363e657322bd8d614`, after development evaluation and before opening the reserve.

- Target `team_reviewed_v1_20261130`. The repository records set-level acceptance of AI-assisted labels under a team-review assumption. Individual independence and adjudicator confirmation are unverified.
- Use the exact reserved IDs and text groups from the original supplied-emotion experiment. Keep the 24 exclusions in coverage reports. Use four grouped, stratified development folds with seed 6074.
- Freeze linear SVM with the existing word unigram/bigram TF-IDF pipeline and embedded hashtags removed. Mean development macro-F1 was 0.6431, versus 0.3830 for logistic regression and 0.2540 for the majority baseline. Original text remains a development-only paired sensitivity.
- Open the reserve once for the fixed SVM and majority baseline. Report per-class results and the confusion matrix. No post-test adjustments.
- Python 3.12, pandas 2.2.1 and scikit-learn 1.4.1.post1 were available locally. The evaluation manifest records the runtime version. Team approval of this freeze has not been independently recorded.
