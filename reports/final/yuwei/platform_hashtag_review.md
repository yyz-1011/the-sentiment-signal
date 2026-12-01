# Platform and hashtag review for Yuwei's reviewer role

Performed by OpenAI Codex assistant on 1 December 2026 against PR #2 commit
`5b0507578b3cb64be5b399f0ef484703bd16928a`. This is computational/methodological review;
it is not a personal sign-off by Yuwei or independent Liwen annotation.

## Arithmetic and support checks

- All 32 country counts reconcile after the single Scotland-to-UK mapping. Canonical
  country, country/platform and country/period polarity counts match Liwen's published tables.
- Positive-share standardization uses one reference from **574 classifiable posts in the
  main five groups**. Every country/platform cell has at least 18 classifiable posts.
  The largest adjustment is 1.1873 percentage points in Canada. This calculation passes.
- The interaction adjustment uses a different reference: **all 710 posts**. Its maximum
  change is 0.178989 interactions. Yuwei's earlier 0.166667 uses **594 main-country posts**.
  Both recompute correctly. Captions should identify the population rather than treating
  these slightly different figures as contradictory calculations.
- All five original interaction date windows reconcile. The supplementary polarity views
  retain their own sample counts and show that all-date country rankings need not persist.

## Historical platform and hashtag displays

The original selected-ten-emotion platform chart uses Facebook **84**, Instagram **79**
and Twitter **72** posts, totaling **235**. Recalculation of all percentages passes.
This is a selected-label distribution, not a distribution over all 710 posts and not
the new three-class polarity target.

The separate hashtag lists contain **1,420 occurrences**, **975 distinct tags**, and exactly
two tags per cleaned post. All 975 post counts and mean interaction values reconcile.
Only **64 post texts** contain an embedded hashtag token. Separate-column hashtags and
embedded text hashtags are different inputs; a presence/absence comparison of the former
has no variation here. A rare tag's high mean remains descriptive.

## Classifier hashtag sensitivity

The archived predictions cover the same **544 development records** once per model and
variant. Their fold IDs match the archived development membership, with exact-text groups
kept together and no reserved records in development predictions. The paired sensitivity
CSV reconciles to fold scores. SVM mean macro-F1 changes by **−0.003439** when embedded
hashtags are retained; logistic regression changes by **+0.003533**. These are development
comparisons, not evidence that all hashtags lack meaning or that test performance is stable.

## Exploratory tests and published model numbers

The original robustness script reran successfully. Its three permutation outputs match
the published files, including sample/block counts, raw p-values and Holm adjustment.
The USA grouping was motivated by prior EDA and the synthetic corpus does not guarantee
within-block exchangeability. Preserve the exploratory qualification and template limitation.

Both saved reserved prediction sets independently reproduce the published per-class and
macro metrics. This is arithmetic on archived predictions; no reserved prediction was rerun.
The 0.6524 SVM macro-F1 describes agreement with the canonical AI-assisted target.

## Reproduction issue found and resolved for historical replay

With the repository's scikit-learn 1.9.1, the default development splitter generates fold
membership different from the PR's scikit-learn 1.4.1.post1 run. Passing only the original
reserved manifest keeps the reserve fixed but does **not** fix development folds.

`scripts/replay_development_folds.py` validates and reuses the committed development
membership. On the declared current runtime, all 24 model/variant/fold macro-F1 values
match the published scores within **5.56e-17**, with zero reserved predictions. Use this
command for historical score reproduction. The frozen evaluator and published results
remain unchanged; future tuning needs separate evidence and evaluation design.
