# Completed AI-assisted polarity drafts

Prepared 30 November 2026 for **The Sentiment Signal**: Yizhou Yan, Liwen Xu and Yuwei Zhang.

All 710 posts now have a text-based AI polarity suggestion and a specific explanation. Draft copies of all eight reviewer worksheets and the adjudication template have populated decision and note cells. All **14 existing labels in Yizhou's pilot are preserved** in its draft copy. The original `data/label_review/v1/` files are unchanged.

**These are AI-assisted drafts awaiting human confirmation.** No independent human review, adjudication, reviewer signature, team approval or inter-reviewer reliability statistic has been created by the assistant. The member names in filenames indicate assignments, not authorship of AI additions. Both members' copies receive the same AI suggestions, so their matching entries cannot establish independent agreement.

## What was completed

| Item | Result |
|---|---:|
| Unique posts annotated | 710 |
| Existing pilot label cells preserved | 14 |
| Blank label cells filled across nine copies | 2,116 |
| Blank explanation cells filled across nine copies | 2,130 |
| Positive suggestions | 420 |
| Negative suggestions | 190 |
| Neutral suggestions | 76 |
| Provisional exclude suggestions | 24 |
| Posts prioritized for discussion | 167 |
| Suggestions differing from existing pilot labels | 1 |

The 2,130 rows comprise two assigned review copies per post, plus one draft consolidation row per post. They do not represent 2,130 independent annotations. Counts above describe AI suggestions; they are not human-reviewed dataset distributions.

## How decisions were made

The assistant read all 710 ID/text pairs and authored a polarity decision and short rationale for each. The annotation pass used the post's wording, including context, negation, metaphor, humor and hashtags where present. It did not map the publisher's emotion categories, use country/platform/interaction values, or copy the trained classifier's predictions. The 14 supplied pilot labels were retained as existing user entries and separately compared with the AI judgment.

The rubric follows the repository's positive/negative/neutral/exclude design:

- **Positive:** a favorable evaluation, enjoyment, appreciation, affection, hope, accomplishment, welcome calm or another clear positive feeling. Difficult circumstances do not automatically make a hopeful or appreciative post negative.
- **Negative:** clear distress, fear, disappointment, grief, shame, anger, harmful rejection or another unfavorable appraisal. Humorous wording does not erase an explicitly embarrassing or frustrating event.
- **Neutral:** no clear positive or negative evaluation. Factual activity descriptions, curiosity alone, detached indifference and unspecified nostalgic recollection may qualify. This is not a default for confusing text.
- **Exclude:** a provisional abstention for genuinely conflicting feelings or an interpretation that cannot support one polarity from the text. Examples include explicitly bittersweet memories, balanced defeat/determination, and tears whose emotional direction is unspecified. The team may resolve these after discussion; they have not been removed from the dataset.

Several judgments remain debatable: an enthusiastic activity can convey positive sentiment implicitly, while a plain activity announcement can remain neutral. Curiosity, admiration and hope should be distinguished. The discussion queue deliberately includes borderline positive and neutral cases, as well as all exclude suggestions. It is a triage aid, not an estimated error rate or a substitute for reviewing all rows. No numeric confidence or annotation accuracy is claimed.

## Existing pilot discrepancy

**Source record 560:** the original user label is `neutral`. The post says a failed weightlifting attempt "results in frustration." The AI suggests `negative` because of that explicit adverse emotional outcome. The neutral entry remains in `pilot_yizhou.csv`; its new note identifies the discrepancy rather than inventing a reason on behalf of the user. The separate AI suggestion and draft consolidation use negative. The team must decide and document the final label.

The other 13 existing pilot labels match the AI suggestion. This comparison is not inter-reviewer reliability: the AI had access to the supplied pilot entries and is not a second independent human reviewer.

## Files to open

1. **Your assigned CSV worksheets:** same names and row order as the originals. `reviewed_sentiment` and `review_note` are populated, with explicit origin fields. Existing values are retained; only blank label/note cells were filled. Every generated note is marked AI draft.
2. **`all_posts_suggestions.csv`:** one row per post, the AI label and explanation, any existing pilot label, a discussion flag, and blank fields for an explicitly recorded human decision.
3. **`discussion_queue.csv`:** 167 priority posts with the same columns. Review this first for rubric issues, then inspect the remaining posts too.
4. **`existing_label_comparison.csv`:** all 14 pre-existing entries and their AI comparisons.
5. **`adjudication_template.csv`:** a fully populated AI consolidation draft. Its name matches the source template, but it is **not adjudicated output** and is not approved model input.
6. **`assignment_manifest.csv`, `assignment_coverage.csv`:** unchanged coordination files. Country and platform must not become labeling cues.
7. **`annotation_decisions.txt`:** the assistant's explicit ID/label/rationale decisions. `P`, `N`, `U`, `X` mean positive, negative, neutral and exclude. This records the actual semantic judgments; no rule-based classifier generated them.
8. **`package_manifest.json`, `validation.json`:** provenance, counts, original worksheet hashes and integrity checks.

## Team action: choose the annotation procedure honestly

### If retaining independent blind human review

Use the original worksheets in `data/label_review/v1/`, not the AI-filled copies, for reviewers who have not seen suggestions. Follow the pilot and adjudication procedure in `docs/label_review.md`. Once a reviewer has consulted these AI suggestions, describe their subsequent decisions as AI-assisted, rather than claiming they were blind to machine suggestions. Preserve and report that distinction.

### If adopting these AI-assisted drafts

1. Each member saves a working copy of their assigned draft worksheets. Preserve this initial AI version and the original user pilot.
2. Read each post and its suggested explanation. Accept or change `reviewed_sentiment`, and revise `review_note` to record the actual human reasoning. Resolve whether seemingly factual posts contain an evaluative stance. Do not simply sign the complete file without reading it.
3. Keep `decision_origin`, `note_origin` and `ai_suggested_sentiment` intact as provenance. For each actually checked row, enter your assigned name in `confirmed_by`, the actual date in `confirmed_on`, and exactly `human_confirmed` in `review_status`. Do not confirm on another member's behalf. These fields are blank in the delivered drafts.
4. Have both assigned members perform this checking separately before comparing their revised decisions. Because they share an AI starting point, resulting agreement is AI-assisted agreement, not independent blind agreement.
5. Collect the confirmed worksheets in a new versioned package directory with the assignment manifest. The assembly helper now refuses these draft worksheets while any confirmation is missing; unmodified original worksheets retain their existing workflow.
6. Run `scripts/assemble_adjudication.py` on the confirmed package, using a new output directory. Its status identifies an AI-assisted mode when provenance fields are present. Preserve all filled provenance columns and the generated decision record.
7. The assigned third member adjudicates actual disagreements using a separate resolution CSV, as described in `docs/yizhou_work_report.md`. The AI-filled adjudication template must not substitute for that decision process.
8. Only after all actual decisions and disputes are resolved should Yizhou export the approved `data/reviewed/adjudicated.csv`, retain the AI-assistance disclosure and supporting logs, run `scripts/validate_label_review.py`, and obtain actual team approval. Structural validity alone does not establish annotation quality.

If using the one-row master instead, its `confirmed_sentiment`, `confirmation_note`, `confirmed_by` and `confirmed_on` fields provide an explicit confirmation record. A single confirmed master is not evidence of the planned two-person review. Do not pass the AI suggestion column directly to the reviewed-label evaluator.

## Downstream handoff

- **Yizhou:** check the pilot discrepancy, maintain the rubric/version and provenance, coordinate actual confirmation, assemble and validate only confirmed targets, and reconcile evaluation splits with `initial_modeling/results/split_manifest.csv` before reviewed-polarity training.
- **Liwen:** review assigned pilot/A/B forms, examine humor, mixed sentiment and inconsistent neutral boundaries, adjudicate Batch C after human decisions exist, and explain AI assistance accurately in the presentation.
- **Yuwei:** review assigned B/C forms, adjudicate Pilot/A, and use only the approved label version for reviewed country comparisons. Keep exclusions visible in country coverage.

The source data, initial model, prior evaluation scores and reserved split are unchanged. No model was retrained or evaluated on these new suggestions. Suggestions cover reserved posts too, based on text rather than model errors. Freeze a defensible annotation rubric and avoid using future reserved-set predictions to revise targets or tune the model.

## Reproduce the packaging checks

From the repository root:

```bash
python scripts/build_assisted_review.py
```

This repackages the explicitly recorded annotations; it does not call an AI model or re-create the semantic judgments. It regenerates this initial draft folder from the version-1 originals, so save subsequent human edits in a **different versioned directory** before running it. It checks 710 unique decisions, row and text preservation, existing entries, original-file hashes, allowed labels and consistency within identical text groups. The original reviewer files remain unchanged.
