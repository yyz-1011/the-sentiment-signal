# Final presentation

**December 3, 2026 · nine slides · five-minute presentation**

**The Sentiment Signal · Yizhou Yan · Yuwei Zhang · Liwen Xu**

## Presentation files

- **[Final slides — PowerPoint](Final%20Presentation.pptx)** — the team's final NYU-formatted nine-slide deck. Download to open in PowerPoint.
- **[Final speech script — PDF](Speech%20Script%20-%20Final.pdf)** — the team's supplied final script, concept explanations and 15 short Q&A answers. The PDF has five pages; only the slide-by-slide speech is the presentation, with the remaining material for preparation and discussion.

Both files were supplied by the project owner and uploaded without changing their contents. They supersede the earlier generated contents, Word draft, speech, timing estimates and HTML preview. **Yuwei presents slides 1–5; Yizhou presents slides 6–9.** “We” refers to the full team, including Liwen. Actual rehearsal, submission and delivery are team actions.

## Slide guide and supporting evidence

| Slide | Subject | Evidence |
|---|---|---|
| 1 | Introduction and team | [Project overview](../../README.md) |
| 2 | Research questions and exploratory hypotheses | [Statistical methods](../../reports/final/integration/statistical_methods.md) |
| 3 | Sample coverage and exclusions | [Country findings](../../reports/final/yuwei/country_findings.md) |
| 4 | Country differences, platform weighting and time support | [Country findings](../../reports/final/yuwei/country_findings.md) |
| 5 | Exploratory statistical comparisons | [Statistical results](../../reports/final/liwen/findings.md) |
| 6 | Development comparison and reserved model evaluation | [Model report](../../reports/final/model/README.md) |
| 7 | Confusion matrix and weak neutral recall | [Class metrics](../../reports/final/model/final_test_results.csv) |
| 8 | Conclusions, limitations and next priorities | [Country interpretation](../../reports/final/yuwei/country_findings.md), [model limits](../../reports/final/model/README.md) |
| 9 | Dataset and repository links | [Data provenance](../../data/README.md) |

## Explore the results

- [Public research site](https://the-sentiment-signal-research.yyz1011.chatgpt.site) and [detailed modeling workflow](https://the-sentiment-signal-research.yyz1011.chatgpt.site/workflow.html).
- [Figures](figures/) — seven supporting scientific graphs in PNG and SVG. The time-window and world-map graphs are supplementary evidence, not additional slides.
- **[World map of post counts](figures/07_world_post_counts.png)** — all 710 cleaned posts across 32 country groups, with Europe detail, exact counts and [CSV](data/world_post_counts.csv). UK includes Scotland; this counts posts before sentiment exclusions.
- [Plotted source tables](data/) and [figure manifest](figure_manifest.json).
- [Technical Q&A](qa_notes.md) — supplementary methodological detail; the final PDF contains the team's concise presentation Q&A.

The final deck and PDF are the presentation authority. Figures can be regenerated with `python scripts/prepare_final_presentation.py`; that script does not regenerate these two supplied files. It also reconstructs a development-only model artifact, distinct from the original tested binary. Preserve the archived reserved results.

## Scope and provenance

The data are synthetic and geographically uneven. Country labels do not directly measure culture, and likes plus retweets are counts rather than exposure-normalized rates. Canonical polarity labels retain their AI-assisted origin and owner-provided team-acceptance assumption; independent individual review is not established by the repository. The archived reserved evaluation measures agreement with that target version. Exact-text grouping does not eliminate shared-template similarity.

[Release record and file hashes](../../reports/final/integration/presentation_release_20261202.json) identify the supplied files and cleanup. Earlier presentation drafts remain accessible in [Git history](https://github.com/yyz-1011/the-sentiment-signal/tree/76baa500f832d560d644fab4c2eb7c26d487091c/presentation/final); they are superseded, not current submission files.

## Reproduce the world map

Run `python scripts/plot_world_post_counts.py` from the repository root with the pinned requirements. It uses the cleaned snapshot and vendored Natural Earth geometry without a network request. The map uses discrete purple color ranges, a gray category for no posts in this dataset, a Europe inset and an exact-count list. The Maldives marker improves visibility and does not encode size. All 710 posts are counted, including 24 excluded only from sentiment classification. The script checks the totals and each country count against the existing country table. [Geometry provenance](../../data/reference/README.md) and [validation](../../reports/final/integration/world_map_validation.json).
