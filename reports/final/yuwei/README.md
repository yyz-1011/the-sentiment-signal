# Yuwei final country handoff and review

Prepared 1 December 2026 against PR #2 commit `5b0507578b3cb64be5b399f0ef484703bd16928a`.
All calculations, source-text reviews and execution receipts in this directory were performed
by OpenAI Codex assistant for Yuwei's assigned work. They do not create Yuwei's personal
signature, independent human annotation, a teammate reproduction, or joint approval.

## 1. Country findings and interpretation

The [three evidence records](country_findings.md), [readable offline report](report.html),
[tables](tables/) and [figures](figures/) complete the computational country handoff.
The [executable notebook](../../../notebooks/06_country_review_handoff.ipynb) exposes the
denominators, five existing time windows, exclusions and label sensitivity.

## 2. Platform and hashtag review

[Review findings](platform_hashtag_review.md) check Liwen's country/platform tables,
both interaction-weight reference populations, the historical selected-label denominators,
975 hashtag summaries, paired development predictions and archived model-score arithmetic.
The [audit receipt](audit_validation.json) lists every passed check.

## 3. Clean-directory execution

[Reproduction report](reproduction_report.md) records the actual source snapshot and run.
The four original notebooks executed successfully. The added notebook and guarded-fold
replay are checked separately. Source files and canonical labels retain their input hashes.
See [execution evidence](execution/) for command results and receipts.

An observed cross-version development-fold difference is resolved for historical replay by
reading the archived fold membership:

```text
python scripts/final_robustness.py
python scripts/audit_yuwei_handoff.py
python scripts/replay_development_folds.py
python -m unittest discover -s tests -v
```

Ordinary outputs are written to `generated/`. The files here are published review copies.
No command above opens or retunes the project's reserved test.

## 4. Completed assistant label review

All **710** post texts received a direct semantic decision and individual rationale in
[semantic_review.tsv](label_review/semantic_review.tsv). The comparison agrees with **688**
canonical decisions and proposes **22** revisions. This is agreement between an assistant
review and the canonical AI-assisted targets, not inter-human agreement or accuracy.

- [All 710 reviews](label_review/all_710_assistant_reviews.csv).
- [Yuwei B/C scope: 437 records](label_review/yuwei_B_C_437_assistant_reviews.csv), including 12 proposed differences.
- [Pilot/A scope: 273 records](label_review/pilot_A_273_assistant_opinions.csv), including 10 proposed differences.
- [22 proposed revisions for team discussion](label_review/proposed_revisions_for_team.csv).
- [Assistant-only candidate](label_review/assistant_proposed_labels_not_approved.csv) and [summary](label_review/review_summary.json).

The review used post text and its expressed evaluation. Country, publisher emotion labels
and classifier predictions were not decision rules. Earlier project context was known;
this is not blind review. Mixed or genuinely unresolved wording is marked `exclude` in the
proposed version. Human confirmation fields remain blank. The frozen canonical labels,
original review sheets and published test results are preserved. The candidate must not
silently replace the approved modeling input or be used to tune the opened test set.

The [label sensitivity table](tables/assistant_label_sensitivity.csv) describes the consequences
of the proposals without adopting them: the maximum main-country positive-share change is
3.92 percentage points, with the all-date ordering of the five groups unchanged. Human
review, interpretation approval and an actual teammate run remain separate team actions.
