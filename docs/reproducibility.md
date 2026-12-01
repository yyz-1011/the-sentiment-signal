# Reproduction details

The supported entry point is `python scripts/reproduce.py` from the repository root after installing requirements.txt in Python 3.12. The version pins record the environment used to verify this handoff. A different Python or library version has not been tested. For interactive editing, install JupyterLab separately with `python -m pip install jupyterlab` and run `jupyter lab`; open the notebooks in order. The automated runner does not require JupyterLab.

The label-independent country extension is `python scripts/country_comparisons.py`, followed by `python scripts/check_country_comparisons.py`. The reproduction runner automatically includes `04_country_comparisons.ipynb`. Its source hash and denominator checks, runtime versions and published review-copy outputs are documented in [Yuwei's handoff](yuwei_handoff.md). CSV automatic line-ending conversion is disabled by `.gitattributes` so that Windows checkouts preserve the canonical input byte hashes.

The runner uses the current Python executable as the notebook kernel. It writes new outputs to generated/ and executed notebook copies to generated/executed_notebooks/. Pass `--refresh-notebooks` to replace the main notebooks’ saved output cells with the successful fresh run. This flag is used when preparing this package; ordinary reproduction leaves committed snapshots alone.

The runner checks the source SHA-256, raw and cleaned shapes, shared source hash, cleaning output equality, duplicate reconciliation, notebook execution, original label counts, annual counts and tabulated interaction medians. It recomputes current source tables but does not regenerate fixed Word reports or PowerPoint styling. Those are saved handoff artifacts.

The six original figures are author-supplied PNGs. Regenerated charts may differ in fonts, layout or tie order while preserving the explicit numerical selection in the repository edition. See docs/adaptations.md for the fixed ten-label subset and observed-range boxplot convention.

Historical archive scripts are accessible through the immutable commit link in archive/README.md; they are not supported reproduction entry points. They may assume their original directory structure. Raw and processed data are never rewritten by the standard runner. Expected data checksums are in provenance/file_checksums.csv. generated/ is excluded from version control; a summarized validated run is retained in provenance/validation_report.json.

## Yizhou preparation verification

A fresh virtual environment installed the declared requirements and ran the three original notebooks, cleaning reconciliation and country-table regeneration on 27 November. The receipt and installed versions are in `reports/final/yizhou/`. Run `python -m unittest discover -s tests -v` for the review and evaluation guards. Model tests use invented engineering fixtures; their metrics are not project performance. The workflow remains runnable after labels arrive, but actual development/error/final-test reports are pending independent adjudication. See `docs/yizhou_work_report.md`.

## Current final verification

Run the commands in the root README. Replay the archived development folds with `scripts/replay_development_folds.py`, rather than regenerating shuffled memberships across scikit-learn versions. Current requirements use 1.9.1; the historical final evaluation used 1.4.1.post1. Preserve published test predictions and evaluate no new test-driven refinements against the same reserve. `scripts/prepare_final_presentation.py` regenerates scientific graphs, chart tables, token coefficients and a frozen-configuration pipeline reconstructed on development data only. The current integration inventory and execution receipts are in `reports/final/integration/`. Earlier provenance inventories describe their dated source snapshots, including now-historical archive paths.
