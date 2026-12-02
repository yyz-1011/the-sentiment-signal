# Three-class polarity evaluation

This experiment trains a text-only three-class polarity model using the repository’s canonical AI-assisted labels under the recorded team-acceptance assumption. It follows the earlier [supplied-emotion experiment](../../../initial_modeling/README.md), which predicted a different target.

The cleaned data contain 710 posts. We excluded 24 per the canonical labels, leaving 686 posts across 682 exact-text groups. The committed initial manifest defines an unchanged reserved boundary. After exclusions, 544 posts were available for grouped four-fold development and 142 for the reserved evaluation (43 negative, 15 neutral, 84 positive). The development runner chooses the text candidate by mean fold macro-F1 with embedded hashtags removed. The separate hashtag column, geography, platform and interaction counts are outside the model feature set.

| Candidate | Development macro-F1 without hashtags | Across-fold SD | Development macro-F1 with original text |
|---|---:|---:|---:|
| Majority baseline | 0.2540 | 0.0187 | 0.2540 |
| TF-IDF logistic regression | 0.3830 | 0.0610 | 0.3865 |
| TF-IDF linear SVM | 0.6431 | 0.0747 | 0.6397 |

The pipeline was [frozen](configuration_freeze.md) before the single reserved evaluation. The fitted SVM scored **0.6524 macro-F1** and **78.2% accuracy**, versus **0.2478 macro-F1** and **59.2% accuracy** for the majority baseline. The macro-F1 improvement is **0.4046**. The SVM correctly assigned 27 of 43 negative posts, 4 of 15 neutral posts and 80 of 84 positive posts. Of the 27 misclassified negative or neutral posts, 25 were predicted positive. The neutral F1 was 0.381, with limited support. For example, the model predicted positive for “Just published a new blog post. Check it out!” (record 12, target neutral) and “Fuming with anger after a heated argument.” (record 78, target negative). These errors were inspected after the run and were not used for tuning.

- [Development summary](development_summary.csv), [paired hashtag sensitivity](hashtag_sensitivity.csv) and [per-fold class metrics](development_class_metrics.csv)
- [Final test class metrics](final_test_results.csv), [SVM confusion matrix](test_confusion_linear_svc.csv) and [baseline confusion matrix](test_confusion_majority.csv)
- [Data, pipeline and split hashes](evaluation_manifest.json), [split membership](split_manifest.csv) and [development fold membership](development_fold_manifest.csv)

Macro-F1 weights the classes equally. The result estimates agreement with the canonical targets inside this synthetic corpus. AI-assisted labeling, unverified individual review, template overlap and a small neutral reserve limit interpretation. The evaluation is grouped by exact normalized text and does not establish transfer across time, platforms, countries or human-labeled corpora.

## Reproduce

The published manifest records scikit-learn 1.4.1.post1 (with Python 3.12, pandas 2.2.1, SciPy 1.12.0). The repository's requirements specify a different scikit-learn version. Use the recorded versions for score reproduction.

```sh
python scripts/validate_label_review.py --reviewed data/reviewed/adjudicated.csv
python scripts/evaluate_sentiment.py --reviewed data/reviewed/adjudicated.csv \
  --split-manifest initial_modeling/results/split_manifest.csv --out generated/final/model
```

This produces development results and fold membership. The reserved-test outputs are already archived here. To independently reproduce the fixed historical test, use the frozen configuration and pass `--finalize` once in the same reproduction output directory. Future tuning requires a new independent holdout.

## Reusable frozen-configuration reconstruction

`final_polarity_pipeline.joblib` is fitted on the same 544 development posts under the current pinned runtime, with explicit hashtag removal. It is a reconstruction, not the original historical tested binary; `artifact_manifest.json` records this distinction, its hash and zero new reserved predictions. Use `python scripts/predict_polarity.py --text "A wonderful afternoon."` for a new-text demonstration. Outputs are class labels, not calibrated probabilities. `top_model_terms.csv` records the 15 strongest positive coefficients per class; these conditional token associations are not causal explanations of sentiment.

## Modeling workflow and public showcase

The [detailed modeling workflow](modeling_workflow.md) shows the two targets, reused reserved boundary, training-only TF-IDF, development selection, configuration freeze, recorded evaluation and later artifact reconstruction. Explore the [public site](https://the-sentiment-signal-research.yyz1011.chatgpt.site) or its [workflow page](https://the-sentiment-signal-research.yyz1011.chatgpt.site/workflow.html). The site uses archived evidence; no model inference was repeated for publication.
