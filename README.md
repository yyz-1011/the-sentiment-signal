# The Sentiment Signal

**NYU Data Science Bootcamp · Final Presentation · December 3, 2026**
**Yizhou Yan · Yuwei Zhang · Liwen Xu**

We ask how observed polarity and recorded interactions differ across country groups in a synthetic social-media sample, whether those comparisons depend on platform/time composition, and whether post text predicts three-class polarity better than a majority baseline.

## Start here

- **[Public project site](https://the-sentiment-signal-research.yyz1011.chatgpt.site):** interactive findings and linked evidence. **[Detailed modeling workflow](https://the-sentiment-signal-research.yyz1011.chatgpt.site/workflow.html)** includes downloadable SVG/PNG and editable source.

- **Final presentation:** [PowerPoint slides](presentation/final/Final%20Presentation.pptx) · [Speech script and Q&A PDF](presentation/final/Speech%20Script%20-%20Final.pdf) · [Slide guide and evidence](presentation/final/README.md). Nine slides; Yuwei presents 1–5 and Yizhou 6–9.
- **[Final readiness audit](reports/final/integration/final_readiness_report.md):** contribution merges, official Week 5–9 assessment, completed checks and remaining presentation actions.
- **[World map of post counts](presentation/final/figures/07_world_post_counts.png):** geographic distribution of all 710 cleaned posts, with [exact country counts](presentation/final/data/world_post_counts.csv).
- **[Country findings](reports/final/yuwei/country_findings.md)** and **[exploratory statistical results](reports/final/liwen/findings.md)**.
- **[Final model evaluation](reports/final/model/README.md):** frozen configuration, development comparisons, reserved results, confusion matrix, errors and reconstructed usable pipeline.

## Main results and scope

| Result | Evidence |
|---|---|
| 710 cleaned posts; five largest country groups contain 83.7% | [Data provenance](data/README.md), [country analysis](reports/final/country/label_independent/findings.md) |
| Positive share: USA 65.0%, India 50.8%; shared platform weights move any main-country share by at most 1.19 percentage points | [Country interpretation](reports/final/yuwei/country_findings.md) |
| Period/platform polarity tests yield limited evidence; the exploratory USA interaction contrast has Holm p=0.0018 | [Statistical methods](reports/final/integration/statistical_methods.md) |
| Frozen three-class SVM: reserved macro-F1 0.652, accuracy 78.2%; majority macro-F1 0.248 | [Model evaluation](reports/final/model/README.md) |
| Neutral recall is 4/15; labels, templates and small support limit generalization | [Final confusion matrix](presentation/final/figures/05_final_confusion_matrix.png) |

The publisher describes the corpus as synthetic. [Canonical polarity labels](data/reviewed/README.md) retain their AI-assisted origin and the project owner's review-completion assumption; no independent blind annotation or individual signatures are claimed. Country labels do not measure culture. Likes + retweets are counts without an impressions denominator. The 22 alternate labels in Yuwei's review remain sensitivity proposals and do not replace the frozen canonical target.

Liwen's and Yuwei's final contributions were merged in the earlier integration audit. The team-supplied final NYU-formatted slides and final script were added on December 2, 2026. Earlier presentation drafts are superseded and preserved in Git history. Actual rehearsal, submission and December 3 delivery remain team actions; uploading these files does not verify those events.

## Reproduce

Use Python 3.12 from a checkout with the pinned requirements:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/reproduce.py
python scripts/final_robustness.py
python scripts/audit_yuwei_handoff.py
python scripts/replay_development_folds.py
```

These commands reproduce cleaning, five notebooks, country/statistical checks and historical development folds without new reserved predictions. The original final evaluation used scikit-learn 1.4.1.post1; current pinned 1.9.1 reproduces its archived development folds. **Use archived fold membership**, since regenerating shuffled folds across versions can change assignments. The reserved test is already evaluated; do not tune or repeat model selection against it. See [reproduction guidance](docs/reproducibility.md).

To regenerate the final graph set and reconstructed frozen pipeline, run `python scripts/prepare_final_presentation.py`. It writes presentation outputs and model interpretation/artifact files; it does not alter canonical data or rerun reserved inference.

## Repository guide

| Directory | Purpose |
|---|---|
| [presentation/final](presentation/final/) | Final PowerPoint, speech and Q&A PDF, graph assets and source tables |
| [data](data/) | Canonical raw/cleaned snapshots, reviewed target and annotation provenance |
| [reports/final](reports/final/) | Country, robustness, model and integration evidence |
| [website](website/) | Portable source for the public findings site and detailed modeling workflow |
| [notebooks](notebooks/) | Five executable analytical notebooks |
| [scripts](scripts/) | Supported reproduction, checks, modeling and graph preparation |
| [initial_modeling](initial_modeling/) | Completed Week 5 experiment predicting supplied emotion labels, a different target |
| [reports/cleaning](reports/cleaning/), [reports/feature_exploration](reports/feature_exploration/), [reports/eda](reports/eda/) | Earlier work supporting the final analysis |
| [archive](archive/) | Immutable history link for superseded copies removed from the active tree |

**Dataset:** [Kashish Parmar, Social Media Sentiments Analysis](https://www.kaggle.com/datasets/kashishparmar02/social-media-sentiments-analysis-dataset/data). Cached publisher metadata lists CC0-1.0 for the dataset. [Reuse notes](LICENSE_NOTES.md) distinguish source data and team-authored work.
