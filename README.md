# The Sentiment Signal

**Final project: cross-country sentiment exploration and text classification**

## Yuwei final review — 1 December

The [country handoff and assistant review](reports/final/yuwei/README.md) supplies three final
evidence records, platform/hashtag checks, actual execution receipts, and an [executable
review notebook](notebooks/06_country_review_handoff.ipynb). All 710 texts have assistant
review rationales; 22 proposed differences are retained separately from the frozen canonical
labels. This does not create personal human confirmations or team approval.

For historical development-score reproduction, run `python scripts/replay_development_folds.py`.
It validates and reuses the archived development folds, matching the published scores under
the current declared runtime without predicting reserved records. The older evaluator command
with only `--split-manifest` fixes the reserve but regenerates version-sensitive development folds.

**Planned Final Presentation: Thursday, December 3, 2026.** Review the [dated team schedule](docs/task_division.md#dated-schedule-through-3-december): labels by November 23, configuration freeze November 28, final evidence November 29, deck/script November 30, and verification/rehearsals December 1–2. Session time, duration and the official submission cutoff remain to be confirmed.

How do sentiment and recorded interactions differ across country groups in our synthetic social media sample? How much do those comparisons depend on platform mix, time coverage, and label quality? We also plan to evaluate whether post text can predict reviewed sentiment categories better than a majority-class baseline.

Start with the [country findings](reports/final/country/findings.md), the [final project plan](docs/final_project_plan.md), the [task division and team handoffs](docs/task_division.md), and the [label review and model evaluation guide](docs/label_review.md). [Data provenance](data/README.md) explains how 732 source records became 710 cleaned posts. The [country robustness report](reports/final/liwen/findings.md), [three-class polarity evaluation](reports/final/model/README.md), [offline slides](presentation/final/slides.html), and [speaker script](presentation/final/speaker_script.md) are available. Team sign-off and presentation logistics remain pending.

## Polarity review recorded complete — 30 November

The [canonical reviewed labels and approval record](data/reviewed/README.md) mark all 710 posts as reviewed and adjudicated under the user's instruction, which assumes that all members reviewed the additions. There are 420 positive, 190 negative, 76 neutral and 24 excluded posts. Structural validation passed. AI-assisted origin is retained; no individual signatures or independent blind-review agreement are claimed. The [original AI draft package](data/machine_assistance/post_text_review_v1/README.md) remains preserved as provenance.

## Initial modeling completed — 30 November

The [separate initial modeling package](initial_modeling/README.md) contains trained majority, TF-IDF logistic-regression and linear-SVM models, grouped development evaluation, predictions, error diagnostics, a chart and the reusable selected model. SVM reaches **38.58% development accuracy and 0.1941 macro-F1** against 170 supplied emotion labels. These are development scores for the supplied emotion targets. The subsequent polarity evaluation uses the same reserved boundary and reports scores for the 142 retained reserve posts. See the package for exact splits, limitations and member-specific next steps.

## Yizhou preparation handoff — 27 November

Start with the [step-by-step work report](docs/yizhou_work_report.md) and [member-specific downstream actions](docs/downstream_handoff.md). A fresh-environment reproduction passed, the complete [blank review package](data/label_review/v1/) covers all 710 posts, and the evaluation workflow has engineering tests and richer development exports. The optional [machine suggestions](data/machine_assistance/v1/) are a review aid, **not human-reviewed labels or ground truth**.

Independent review was outstanding at that historical handoff. At that time, no supervised project scores had been produced. Initial supplied-label scores and subsequent three-class reserved-test results are available. The November 23 label target was missed; the November 28 configuration milestone also preceded the current review status. Use the approved label version for subsequent development work. Keep the December 1–2 verification and rehearsal buffer.

## Evidence so far

- The five largest groups account for about 84% of posts after recording Scotland under UK for analysis. The source labels remain unchanged.
- Overall, 287 of 710 posts are dated 2023. Check time coverage before interpreting a geographic comparison.
- There are 191 supplied sentiment labels, 81 of them singletons. The country tables expose the original labels, while approved broad polarity categories are now available in `data/reviewed/adjudicated.csv`.
- The [earlier EDA](reports/eda/findings.md) covers sentiment, platforms, hashtags and recorded interactions. Its results are descriptive.

The publisher describes this data as synthetic. Country labels do not directly measure culture, and likes plus retweets are recorded counts rather than exposure-normalized rates.

Yuwei's [label-independent country handoff](docs/yuwei_handoff.md) adds five common date views, within-platform interaction distributions, explicit sparse-cell support and an arithmetic review of existing platform/hashtag tables. See the [executed country notebook](notebooks/04_country_comparisons.ipynb) and [standalone country report](reports/final/country/label_independent/report.html). The [country robustness report](reports/final/liwen/findings.md) adds an independent computational check and polarity comparisons. Independent team sign-off remains pending.

## Final results

- [Country and platform robustness](reports/final/liwen/findings.md) verifies geography, counts and common date windows, reports polarity coverage and platform mix sensitivity, and documents three exploratory hypothesis tests.
- [Final model](reports/final/model/README.md) reports development and reserved-test metrics. The fixed linear SVM reached 0.6524 macro-F1 on 142 reserved posts, versus 0.2478 for the majority baseline. Neutral recall was 4/15.
- [Presentation](presentation/final/slides.html) opens as an offline slide deck in a browser. Use the arrow keys to advance. The [English speaker script](presentation/final/speaker_script.md) uses a provisional six-minute slot. Final session duration, team approval and rehearsal remain open.

## Run locally

Use Python 3.12. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/reproduce.py
python scripts/country_explore.py
python scripts/country_comparisons.py
python scripts/check_country_comparisons.py
python scripts/final_robustness.py
python scripts/prepare_label_review.py
python -m unittest discover -s tests -v
```

The first runner checks cleaning and reruns the existing notebooks. The country and review scripts write to `generated/`. For subsequent modeling, use the canonical approved label version and follow the [evaluation guide](docs/label_review.md). [Reproduction details](docs/reproducibility.md) cover the historical notebook outputs and dependencies.

| Location | What to find |
|---|---|
| [initial_modeling](initial_modeling/) | Initial classifier training, evaluation, saved model and detailed handoff |
| [reports/final](reports/final/) | Country analysis and the final presentation outline |
| [notebooks](notebooks/) | Feature exploration, sentiment and time, platforms and hashtags |
| [data](data/) | Raw and cleaned snapshots and dictionary |
| [scripts](scripts/) | Reproduction, country analysis, blinded review worksheets and grouped evaluation |
| [archive](archive/) | Historical handoffs, including unreviewed draft mappings |
| [provenance](provenance/) | Historical source and validation records |

**Team:** Yizhou Yan (cleaning and feature exploration), Yuwei Zhang (sentiment, interactions and time), and Liwen Xu (platforms and hashtags).

**Source:** [Kashish Parmar’s Kaggle dataset](https://www.kaggle.com/datasets/kashishparmar02/social-media-sentiments-analysis-dataset/data). The cached publisher metadata lists CC0-1.0 for the dataset. See [reuse notes](LICENSE_NOTES.md) for scope.
