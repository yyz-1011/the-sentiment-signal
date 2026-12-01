# Actual clean-directory execution

Recorded for 1 December 2026 by OpenAI Codex assistant. No teammate's manual run or
Yuwei's personal reproduction is inferred from this receipt.

## Source acquisition and limits

The source is PR #2 commit `5b0507578b3cb64be5b399f0ef484703bd16928a`. Command-line Git
could not connect to GitHub, so the connected GitHub tools supplied the pinned files.
Each available file was verified with its Git blob SHA before any project command ran.
The fresh directory had no prior generated outputs. **331 of 332 tracked files** were
available and verified. The missing historical file, `initial_modeling/initial_model.joblib`,
is 6.6 MB: the connector contents endpoint supplied no large-file body, while its blob
reader only accepts UTF-8. It is not needed by the notebook, polarity, audit or robustness
commands below. Loading the old supplied-emotion artifact was therefore not checked.

This was a clean source-directory run using an existing Python 3.12.14 environment, not
a new network-installed environment or a Git clone. Runtime versions are in the execution
JSON. Core packages match the current requirements: pandas 2.2.3, scikit-learn 1.9.1,
NumPy 2.5.4 and SciPy 1.18.1. The optional VADER assistance package was not installed or
regenerated. No claim of a complete dependency reinstall is made.

## Commands actually completed

The seven original-source checks returned zero: canonical-label validation; country
extension; country arithmetic checker; all four original notebooks (21 code cells);
Liwen's robustness/permutation script; the seven existing engineering tests; and
development evaluation with the original reserved manifest. The canonical source and
label hashes remained unchanged.

The added audit, archived-fold replay, new notebook and new tests are checked in the
follow-up receipts. The report tables and two publication figures are regenerated from
source. Ordinary commands write under `generated/` and preserve published snapshots.

## Historical model replay

The default current-runtime development run yields SVM macro-F1 0.6740, rather than
the published 0.6431. There are 1,652 differing membership rows in the symmetric comparison
of the two role manifests. This is not an improvement claim: the four development folds
changed across scikit-learn versions even though the reserved boundary did not.

Replaying the archived development folds restores all published fold scores to floating
point tolerance (maximum difference 5.56e-17). Both model variants use the same validation
IDs. The historical replay hashes source, labels, frozen pipeline, reserved manifest and
development membership. It predicts no reserved records.

The published reserved metrics were checked from saved predictions and target IDs. The
project's final evaluation was not reopened. Unit-test finalizations use invented fixtures,
not project targets.

## VS Code and portable commands

Use Python 3.12 with the repository's requirements, select that interpreter in VS Code,
then run the notebooks from the project root. `06_country_review_handoff.ipynb` explicitly
locates the project whether VS Code starts its kernel in the root or `notebooks/` directory.

```text
python scripts/reproduce.py
python scripts/final_robustness.py
python scripts/audit_yuwei_handoff.py
python scripts/replay_development_folds.py
python -m unittest discover -s tests -v
```

The locally verified interpreter was
`C:\Users\6\Documents\Codex\2026-10-30\wan\work\sentiment-country-venv\Scripts\python.exe`.
Other machines should select their own project environment. For the new source audit,
retain `reports/final/yuwei/label_review/semantic_review.tsv` with the code.
