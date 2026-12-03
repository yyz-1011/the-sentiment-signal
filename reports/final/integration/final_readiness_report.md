# Final integration and readiness report

**30 November 2026 — The Sentiment Signal**

**Supersession notice — 2 December 2026:** this report records the earlier computational audit and draft preparation. The [final presentation release](../../../presentation/final/README.md) now contains the team-supplied nine-slide NYU PowerPoint and final speech/Q&A PDF. Formatting and draft-transfer tasks below are historical. See the [current status](../../../docs/project_status.md) for remaining delivery actions.

The computational requirements of Weeks 5–8 are evidenced in main. Final presentation contents and figures are prepared for the requested five-minute slot. Delivery on December 3 and actual rehearsal remain team actions.

## Contribution integration

Audited starting main: `27e8c0d`, including Liwen's final contribution through PR #2 and Yuwei's final review through PR #3. All fetched member branches, including the earlier country-analysis branch, are ancestors of main. No outstanding branch commits required merging. `branch_audit.json` records exact branch tips and ancestry results. The user-supplied assumption that members completed their work is separate from the computational evidence.

Some upstream documents carry December 1 dates. They are retained as historical source labels. This audit is dated November 30 using the client's calendar; it does not infer actual execution timestamps from those labels.

## Work checked and completed in this integration

1. Read both member handoffs, frozen targets, permutation outputs, model freeze, split and predictions. Keep canonical labels unchanged; retain the 22 alternate AI decisions only as descriptive sensitivity.
2. Execute all five notebooks and reconcile cleaning with the 710-row snapshot. All 28 code cells completed without notebook errors. `notebook_reproduction.json` records the input hashes and runtime.
3. Run all 11 engineering tests. Recompute country/time/platform tables and 4,999-permutation tests. Replay archived four-fold development membership; the largest macro-F1 difference is approximately 5.6e-17, a floating-point rounding difference. No new reserve predictions were made.
4. Recalculate published reserve metrics and confusion counts from the archived 142 prediction rows. SVM macro-F1 is 0.652414, accuracy 111/142 = 78.169%; majority macro-F1 is 0.247788. This arithmetic check is not a new model test.
5. Reconstruct the frozen SVM configuration on the same 544 development posts under the current pinned runtime, serialize it and inspect token coefficients. `reports/final/model/artifact_manifest.json` distinguishes this reconstructed binary from the original historical tested binary. Do not attach a new test-performance claim to it without an independent evaluation.
6. Prepare six scientific graphs in PNG/SVG with the underlying CSV tables. Main presentation graphs cover sample concentration, country/platform sensitivity, exploratory tests, model comparison and confusion. The sixth, time sensitivity, is available for discussion without adding a ninth slide.
7. Replace the six-minute script with a eight-slide, two-presenter version (Yuwei slides 1–5; Yizhou slides 6–8): 540 spoken words, planned 4:45 including pauses, with 15 seconds left before five minutes. These are estimates, not a measured rehearsal. Provide editable Word contents, Markdown sources and an offline HTML content preview.
8. Inspect the supplied NYU template's actual structure: 16:9, Arial, primary purple #57068C, title-only and small-title layouts. The team will transfer the concise content into that template. No template license or brand ownership is implied, and the original file is not redistributed in the repository.
9. Remove superseded archival duplicates from the active tree and update the front-door documentation. All current data, label provenance, initial modeling, member final outputs and frozen evidence remain. `cleanup_manifest.json` lists removed files and their immutable historical retrieval commit. Git history is not rewritten.

## Official timeline assessment

| Requirement | Assessment |
|---|---|
| Initial model experimentation, training and evaluation | Evidenced by the original-label experiment; the final three-class target is explicitly distinguished |
| Hypotheses about time, interactions and platforms | Three exploratory null comparisons documented in the statistical-method note, with support and restrictions |
| Hypothesis testing and statistics | Recomputed blocked permutation results with Holm adjustment; retained limited-evidence findings |
| Final training incorporating earlier insights | Frozen text-only SVM uses grouped splits and hashtag sensitivity; exact-text and target-quality limitations remain |
| Interpretation and key insights | Country composition/time checks, alternate-label sensitivity, per-class mistakes and token associations are supplied |
| Final methodology/results presentation | Contents, graphs, five-minute script and Q&A prepared; formatting, rehearsal, submission and live delivery remain |

A completed analysis does not establish real-world model validity. This is a synthetic corpus with AI-assisted targets, assumed rather than independently documented team review, possible shared templates and just 15 neutral reserved posts. Country is supplied geography, not a measurement of culture. Recorded interactions are counts without exposure normalization. Exploratory p-values rely on within-block exchangeability and are not confirmatory causal evidence.

## Remaining human handoff

- **Yizhou:** verify label/method wording and the two distinct modeling targets; confirm repository submission and help answer evaluation questions.
- **Yuwei:** verify country denominators, calendar sensitivity and geography-versus-culture wording in the reformatted slides.
- **Liwen:** transfer the eight slide contents and graphs to the NYU template; retain short caveats and repository link; lead timed rehearsal and display checks.
- **All members:** approve actual slide wording, rehearse on December 1–2, confirm logistics and the official cutoff, submit and attend December 3. No new individual sign-off is manufactured by this report.

## Research question slide update

At the owner's request, a dedicated slide 2 now states the two research questions and their exploratory hypotheses before the data and analytical results. Remaining slides are renumbered to 3–8. The eight-slide, 540-word two-presenter script retains a planned 4:45 duration and one handoff at 2:38. No graph, label, model or statistical result changed. The new page is a presentation-order improvement, not a claim that the exploratory hypotheses were preregistered.
