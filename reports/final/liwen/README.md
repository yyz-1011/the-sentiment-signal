# Liwen contribution workspace

**30 November 2026 update:** Liwen final computational outcomes are merged and verified. The current presentation package and remaining human actions are in presentation/final/README.md and docs/project_status.md. The earlier workspace guidance below is retained as handoff history.

Reserved on 28 November 2026 when merging Yuwei's label-independent country analysis. This file is a contribution guide, not a completed analysis or approval. Add actual outputs here on a branch based on the updated main. No Liwen review results, new figures, classifier metrics or final presentation are prefilled.

## Inputs available now

- [Yuwei's handoff](../../../docs/yuwei_handoff.md), [findings](../country/label_independent/findings.md) and [figure/speaker notes](../country/label_independent/presentation_notes.md).
- [Country comparison notebook](../../../notebooks/04_country_comparisons.ipynb), underlying tables and PNG/SVG figures in `reports/final/country/label_independent/`.
- [Full review assignments](../../../data/label_review/v1/README.md) and [shared downstream instructions](../../../docs/downstream_handoff.md).
- Yizhou's evaluation tools and [operational report](../../../docs/yizhou_work_report.md). Machine suggestions are not independent labels.

## Suggested outputs to add

| Output | Proposed path | Completion evidence |
|---|---|---|
| Independent country review | `reports/final/liwen/country_review.md` | Mapping, denominators, sparse cells, window restrictions, captions and claim checks; record actual reviewer/date |
| Additional robustness notebook | `notebooks/05_robustness_checks.ipynb` | Executed calculations with inputs and support; original country work remains reproducible |
| Robustness findings and tables | `reports/final/liwen/findings.md` and `tables/` | Alternative explanations, null results and limitations linked to evidence |
| Selected figures | `reports/final/liwen/figures/` | Captions, units, support and distinction between IQRs and confidence intervals |
| Final presentation integration | `presentation/final/` | Verified deck/script, repository URL and optional demo fallback; official duration confirmed |

These are proposed locations; their future contents are not claimed to exist. Reuse the supplied country figures where appropriate; do not overwrite published calculations merely to change presentation styling. Explain any correction to the evidence and rerun affected checks.

## What can proceed now

Independently verify the three findings in Yuwei's handoff, investigate platform/time support, choose presentation-ready figures, and complete assigned human annotation. Distinguish geographic observations from cultural claims. All-date and within-year comparisons may still differ in calendar coverage. Within-platform bars show interquartile ranges, not inferential confidence intervals. Keep the five specified date windows rather than selecting a favorable one after looking at the result.

## What remains conditional

Reviewed country polarity shares and classifier error/hashtag-sensitivity reviews require completed independent labels and adjudication. Do not substitute the VADER suggestions or publisher emotion labels. Review final-test metrics only after the agreed one-time run; do not use test mistakes to tune the same model. A UI is optional and must not delay the December 1–2 rehearsal/verification buffer.

## Verification and handoff checklist

- [ ] Record your actual independent check of Yuwei's arithmetic and claims.
- [ ] Complete Liwen's pilot/A/B worksheets and adjudicate Batch C as assigned.
- [ ] Add original robustness contributions with clear methods and denominators.
- [ ] Identify any figures retained, corrected or replaced and why.
- [ ] Review development metrics after they exist, without claiming pending scores.
- [ ] All three approve final wording and results before the December 3 presentation.

Start from updated main, create a new contribution branch (for example `liwen/final-contribution` if available), and open a pull request when the work is ready. Preserve both Yizhou's review/model workflow and Yuwei's country evidence. See [the dated task division](../../../docs/task_division.md#dated-schedule-through-3-december) for deadlines; planned dates do not imply completed work.
