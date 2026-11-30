# Team-reviewed and adjudicated polarity labels

**Version:** `team_reviewed_v1_20261130`  
**Status:** completed human-reviewed and adjudicated labels, recorded under the user's instruction on 30 November 2026.

## Basis of completion

The user asked to mark the additions complete **supposing all team members had reviewed them**. This package records that user-provided team-review assumption and treats the proposed set as accepted and adjudicated. The assistant did not observe the review, receive individual signatures or receive a separate row-by-row adjudication log. These limitations remain explicit in `approval_record.json` and `review_provenance.csv`.

The labels originated as AI-assisted semantic judgments and were accepted as a set under that instruction. Describe the process as **AI-assisted labels accepted following team review, as reported/assumed by the project owner**. Do not describe it as independently verified blind double annotation, or calculate inter-human agreement from the identical AI-filled worksheets.

## Authoritative file

Use **`adjudicated.csv`**, joined to the cleaned dataset one-to-one using `source_record`.

| Final decision | Posts | Treatment |
|---|---:|---|
| positive | 420 | Included |
| negative | 190 | Included |
| neutral | 76 | Included |
| exclude | 24 | Retained in the review file; excluded from three-class modeling |
| **Total** | **710** | **686 included in polarity modeling** |

All records have a decision and explanation. Identical normalized texts have consistent included labels. There are 418 positive, 189 negative and 75 neutral distinct text groups. These support counts pass the validator's minimum-five-groups check; they do not guarantee that every particular modeling split will be feasible.

**Post 560:** negative is adopted because the post explicitly describes frustration after a failed weightlifting attempt. Its original neutral pilot entry remains in the historical source. This resolution follows the blanket acceptance instruction; no individual adjudicator signature is claimed.

## Files and checks

- `adjudicated.csv`: canonical three-column modeling input, including excluded posts.
- `review_provenance.csv`: AI origin, completion basis, original pilot decisions and assigned reviewer/adjudicator roles. Assigned roles do not attest that a named person signed each record; individual confirmation fields remain unfilled because none were supplied.
- `approval_record.json`: exact user instruction, adopted version, counts, hashes and completion limits.
- `validation/`: passed schema/coverage/group-consistency report, class support and country coverage.

The original pilot and all AI drafts remain unchanged as historical evidence. Do not rewrite them to manufacture individual confirmations. Their pending labels describe their historical creation state; this directory is the authoritative current status.

Recheck from the repository root:

```bash
python scripts/validate_label_review.py --reviewed data/reviewed/adjudicated.csv --out generated/team_reviewed_validation
```

Structural validation verifies the file, not the truth of an assumed team-review event.

## Downstream handoff

**Yizhou:** use this approved version for reviewed-polarity development modeling. Reconcile the existing reviewed-label evaluator's split procedure with `initial_modeling/results/split_manifest.csv` before training; do not assume their reserved IDs coincide. Record labels, exclusions, split and model configuration. No model is trained and no reserved test is opened by this status update.

**Yuwei:** join these labels for country polarity summaries. Include excluded records in a coverage audit and show the denominator of each plot. Continue to distinguish country labels from direct cultural measurement.

**Liwen:** present the actual AI-assisted process and the completion basis accurately. Use independently reproduced model results only once produced; the prior initial-model scores predict publisher emotion labels, not these three-class polarity targets.

The review-completion dependency is now recorded as complete under the user's assumption. Reviewed-polarity training/evaluation, final model selection, one-time final testing and presentation updates remain downstream tasks.
