# Final presentation slide contents

Eight slides · December 3, 2026 · five-minute maximum. Slide 2 states the research questions and exploratory hypotheses before the data and analysis slides. Only on-screen items belong in slide text placeholders; the script and evidence belong in notes.

## Slide 1 · The Sentiment Signal

**Presenter:** Yuwei

**On screen**

- Country comparisons and text classification
- Yizhou Yan · Yuwei Zhang · Liwen Xu
- December 3, 2026

**Visible qualification:** Synthetic social-media sample

**Visual:** Text only

**NYU layout suggestion:** Slide 1 title layout

**Evidence:** data/README.md, docs/final_project_plan.md

## Slide 2 · Research questions and hypotheses

**Presenter:** Yuwei

**On screen**

- RQ1  Do country differences survive composition checks?
- H1  Interaction differences persist within platform–period blocks.
- RQ2  Can text predict polarity above a majority baseline?
- H2  A text classifier achieves higher macro-F1.

**Visible qualification:** Exploratory expectations refined after EDA; not preregistered

**Visual:** Text only

**NYU layout suggestion:** Slide 5 title-only layout; two question–hypothesis pairs

**Evidence:** reports/final/integration/statistical_methods.md, reports/final/model/configuration_freeze.md, docs/final_project_plan.md

## Slide 3 · A small and uneven sample

**Presenter:** Yuwei

**On screen**

- 732 → 710 posts
- 686 classifiable · 24 excluded

**Visible qualification:** AI-assisted labels; team acceptance recorded under owner-provided review assumption

**Visual:** figures/01_country_coverage.png (SVG available)

**NYU layout suggestion:** Slide 5 title-only layout with chart

**Evidence:** data/reviewed/approval_record.json, presentation/final/data/country_coverage.csv

## Slide 4 · Country differences depend on the comparison

**Presenter:** Yuwei

**On screen**

- USA 65.0% · India 50.8% positive
- Platform weighting: ≤1.19 percentage points

**Visible qualification:** Classifiable denominators shown; time support and label interpretation remain limitations

**Visual:** figures/02_country_positive_share.png (SVG available)

**NYU layout suggestion:** Slide 5 title-only layout with chart

**Evidence:** reports/final/yuwei/country_findings.md, reports/final/yuwei/tables/positive_platform_sensitivity.csv, reports/final/yuwei/tables/assistant_label_sensitivity.csv

## Slide 5 · Exploration includes inconclusive results

**Presenter:** Yuwei

**On screen**

- Time / platform polarity: limited evidence
- USA interactions: +6.45 per post

**Visible qualification:** Exploratory blocked permutations; Holm adjustment; interactions = likes + retweets

**Visual:** figures/03_exploratory_tests.png (SVG available)

**NYU layout suggestion:** Slide 5 title-only layout; chart occupies main area

**Evidence:** reports/final/liwen/findings.md, reports/final/liwen/tables/exploratory_tests.csv

## Slide 6 · Linear SVM beats the majority baseline

**Presenter:** Yizhou

**On screen**

- 544 development · 142 reserved
- Reserved macro-F1: 0.652 vs 0.248

**Visible qualification:** Three-class targets; grouped text splits; text only; fixed archived evaluation

**Visual:** figures/04_model_comparison.png (SVG available)

**NYU layout suggestion:** Slide 5 title-only layout with comparison chart

**Evidence:** reports/final/model/README.md, reports/final/model/configuration_freeze.md, presentation/final/data/archived_test_metrics_recalculated.csv

## Slide 7 · Neutral sentiment remains the main weakness

**Presenter:** Yizhou

**On screen**

- Neutral recall: 4 / 15
- Positive predictions absorb many mistakes

**Visible qualification:** Rows = assigned labels; columns = predictions; small neutral support

**Visual:** figures/05_final_confusion_matrix.png (SVG available)

**NYU layout suggestion:** Slide 5 title-only layout; enlarge confusion matrix

**Evidence:** reports/final/model/test_confusion_linear_svc.csv, reports/final/model/README.md, reports/final/model/top_model_terms.csv

## Slide 8 · Useful sample evidence with clear limits

**Presenter:** Yizhou

**On screen**

- Compare countries with support and sensitivity checks
- Next: independent labels and new external data
- github.com/yyz-1011/the-sentiment-signal

**Visible qualification:** Code, labels, graphs, splits and results are available in the repository

**Visual:** Text only

**NYU layout suggestion:** Slide 8 small-title or slide 5 title-only layout

**Evidence:** reports/final/yuwei/country_findings.md, reports/final/model/README.md
