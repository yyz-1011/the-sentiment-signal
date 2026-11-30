# Initial model training and evaluation

**The Sentiment Signal — 30 November 2026**  
**Team:** Yizhou Yan, Yuwei Zhang and Liwen Xu.

This package completes an initial supervised classification experiment: a majority baseline, TF-IDF logistic regression and TF-IDF linear SVM have been trained and evaluated. The strongest development candidate is linear SVM, with **38.58% accuracy and 0.1941 macro-F1**. These scores measure agreement with the publisher's supplied emotion labels. Independent human-reviewed positive/negative/neutral labels remain unavailable, so this experiment does not establish reviewed-polarity performance or final-model performance.

## Question and scope

**Can post text predict the supplied emotion categories better than a majority-class baseline, and how much does explicit hashtag information affect that result?**

This is an initial feasibility question within the project's larger goal of exploring country differences and building a defensible sentiment classifier. Inputs are post text only. Country, platform, interactions, usernames and the separate hashtags column are not predictors. Country comparisons remain a separate descriptive analysis; this experiment does not demonstrate cultural differences, causation or real-world generalization.

## Step 1 — Fix the source and target

Read the existing canonical `data/processed/sentiment_cleaned.csv`, without changing it. It contains 710 posts, 26 columns and 191 distinct supplied sentiment labels. The file SHA-256 is `4c38dc7cc2a8a06a96c13e989541c024ce31e9ee6af890a5f429fbe1f892ec6a`. The training runner rejects a different snapshot.

Use the existing `sentiment` column as the target. Do not silently collapse emotions into polarity, replace targets with machine suggestions, or imply that the team has reviewed them. The publisher describes this sample as synthetic. A classifier that learns supplied labels is evidence of a modeling workflow and within-sample predictability, not evidence of human annotation quality.

## Step 2 — Separate development from a reserved set

Use `GroupShuffleSplit(test_size=0.2, random_state=6074)` on the existing normalized `text_group_id`. The split uses groups, not labels or country. It yields **565 development posts in 564 groups** and **145 reserved posts in 142 groups**. Group proportions, rather than exact row proportions, determine the split size.

The reserved rows are never used to fit vocabulary, train, select models, predict, or calculate evaluation scores. Their IDs and groups are recorded in `results/split_manifest.csv`. The original input file is loaded as a whole; the claim is that reserved targets are not used for evaluation or model decisions, not that the source file is physically inaccessible. Corpus-wide label counts were already part of the project audit.

Within development, use three shuffled grouped folds with seed 6074. Identical normalized text cannot occur on both sides of a fold or across the reserved boundary. Each development row receives exactly one validation prediction per candidate and text variant.

**Important limitation:** these group identifiers guard against identical normalized texts, not all near-duplicates, shared templates, users or temporal dependencies. This is not a country-held-out or chronological evaluation.

## Step 3 — Fit candidates inside each fold

1. **Majority baseline:** predict the most frequent label in that training fold.
2. **Logistic regression:** TF-IDF word unigrams and bigrams, sublinear term frequency, default tokenization and no stop-word removal; logistic regression with `C=1`, `max_iter=2000` and seed 6074.
3. **Linear SVM:** the same TF-IDF transformation, then `LinearSVC(C=1, max_iter=5000, random_state=6074)`.

The vocabulary and inverse document frequencies are learned using each fold's training rows only. No hyperparameter search, class weighting or score-driven label filtering is performed. There are 18 fold fits: three candidates × three folds × two text variants.

The primary input removes explicit hashtag tokens matching `#\w+` from post text. The sensitivity input retains original text. The independent hashtags column is never joined to either input. This reduces one obvious source of target cues; remaining emotion words and other template cues can still make synthetic text unusually predictable.

## Step 4 — Evaluate all development posts

Pool the out-of-fold predictions and calculate macro-F1 across **all 170 labels observed in development**, including labels the model never predicts. Zero-division values are set to zero. Macro-F1 gives each class equal weight; accuracy and weighted-F1 give complementary information. The primary metric is pooled macro-F1, not the average of fold macro-F1 values.

### Primary results: explicit hashtags removed

| Candidate | Accuracy | Macro-F1 | Weighted-F1 |
|---|---:|---:|---:|
| Majority baseline | 5.49% | 0.0011 | 0.0111 |
| Logistic regression | 10.80% | 0.0096 | 0.0528 |
| Linear SVM | **38.58%** | **0.1941** | **0.3511** |

![Development model comparison](figures/development_comparison.png)

SVM exceeds the baseline by **33.10 percentage points of accuracy** and approximately **0.1931 macro-F1**. Its fold accuracies range from 35.98% to 41.49%. We have not tested the statistical significance of these differences.

Development contains **77 singleton labels**. For **99 of 565 validation posts (17.52%)**, the true label is absent from the corresponding training fold. Those posts remain included in the headline scores. A multiclass classifier cannot learn a label it has never observed; sparse labels therefore impose a severe limitation. The 46.78% SVM accuracy conditional on a label being seen in training is a secondary diagnostic, not the reported overall performance.

SVM's higher accuracy than macro-F1 indicates that agreement is uneven across labels. The initial result supports further work on target definition and error analysis; it does not justify deployment. Inspect `per_class_metrics.csv`, the confusion matrices and `selected_model_development_errors.csv` before deciding how to revise the label system. A disagreement is an error against the supplied label, not proof that the model or publisher is semantically wrong.

### Sensitivity: original text with hashtags retained

| Candidate | Accuracy | Macro-F1 | Weighted-F1 |
|---|---:|---:|---:|
| Majority baseline | 5.49% | 0.0011 | 0.0111 |
| Logistic regression | 10.97% | 0.0097 | 0.0536 |
| Linear SVM | 38.41% | 0.1930 | 0.3489 |

Removing explicit hashtag tokens produces only a small observed change for SVM: +0.18 percentage points accuracy and +0.0011 macro-F1. This paired development comparison does not establish a significant effect or eliminate broader synthetic-data leakage concerns.

## Step 5 — Save an initial model and audit evidence

Select SVM using the primary development macro-F1 and refit it on the **565 development rows only**. Save the pipeline, training IDs, source hash, target description and preprocessing information in `initial_model.joblib`. This artifact supports reproducible initial predictions; its predictions are supplied emotion categories, not independently validated polarity or calibrated probabilities.

Because development scores selected the winner, they remain development estimates, not an independent estimate of the selected model's future performance. **No reserved-set score is reported.** Model interpretation and final validation remain subsequent work.

`verify.py` independently recalculates the saved pooled scores, checks source and method hashes, validates group separation and row coverage, verifies unseen-label flags, checks confusion totals, reloads the artifact and predicts one development example. It performs no reserved predictions. See `results/validation.json` for the passed checks and artifact checksum.

## Reproduce and use

From the repository root, using Python 3.12 and the existing pinned requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python initial_modeling/train.py
```

The default output is `generated/initial_modeling/`, so reproduction does not overwrite the published evidence. To intentionally regenerate this folder and verify it:

```bash
python initial_modeling/train.py --out initial_modeling
python initial_modeling/verify.py
python initial_modeling/predict.py --text "We enjoyed a wonderful afternoon together."
```

The predictor loads the development-fitted model beside it and applies the same explicit hashtag removal. Use the recorded library versions for loading the serialized model; retraining from source is the reproducible alternative. Exact Python and library versions are recorded in `results/run_manifest.json`; elapsed timings may vary between runs.

## Files

| Location | Purpose |
|---|---|
| `train.py`, `predict.py`, `verify.py` | Training, reuse and evidence verification |
| `initial_model.joblib` | Selected initial SVM, fitted only on development |
| `figures/development_comparison.png` | Presentation-ready comparison with development caveat |
| `results/model_comparison.csv` | All six pooled candidate/variant results |
| `results/fold_metrics.csv` | Fold accuracy, fixed-development-label macro-F1 and timing |
| `results/split_manifest.csv`, `fold_manifest.csv` | Reproducible record and text-group assignments |
| `results/development_label_support.csv`, `fold_support_diagnostics.csv` | Class sparsity and unseen-target diagnostics |
| `results/development_oof_predictions.csv` | All 3,390 validation predictions; no reserved predictions |
| `results/per_class_metrics.csv`, `confusion_*.csv` | Precision, recall, F1, support and confusion counts |
| `results/selected_model_development_errors.csv`, `error_pairs.csv` | SVM development errors and frequent label confusions |
| `results/run_manifest.json`, `validation.json` | Provenance, configuration and verification evidence |

## Downstream handoff before December 3

**Yizhou:** retain these original-label results as the initial baseline. Coordinate independent review and adjudication using the existing review worksheets; do not treat machine suggestions as human decisions. Decide whether a reviewed smaller target taxonomy is supported before training a reviewed-polarity classifier. Document the review status and any fallback honestly. Keep the reserved IDs fixed if the team intends to use this reserved set later. The existing reviewed-label evaluator has its own split procedure: reconcile it explicitly with this manifest before a future final evaluation, rather than assuming the held-out rows match. If all held-out labels are used to redesign categories, this reserved set will no longer provide an untouched validation of that design; document the change and consider independent annotated data.

**Yuwei:** continue the country analysis with explicit group sizes, platform mix and date coverage. Distinguish supplied emotion-label comparisons from any subsequently reviewed polarity comparisons. Do not substitute classifier predictions for ground truth or interpret these overall modeling results as evidence about countries or cultures. Country-level model diagnostics should use development predictions and report sparse support, not open the reserved set to explore subgroups.

**Liwen:** use `model_comparison.csv` and the comparison figure in the final presentation, stating the target, 565-row grouped development design, 170 labels, macro-F1 and untouched reserved set. Review the SVM error examples with the team to identify candidate annotation ambiguities and synthetic templates; record judgments separately rather than changing the supplied labels silently. Incorporate the reviewed country findings and label limitations into the final deck and script. Rehearse during December 1–2.

**Completion boundary:** initial model training and evaluation are complete for supplied labels. This package does not claim completion of hypothesis testing, human label review, final-model validation, a user interface or the final presentation. Any future tuning must remain within development until the final model and protocol are frozen.
