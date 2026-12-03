# Public research site

Live site: **https://the-sentiment-signal-research.yyz1011.chatgpt.site**
Workflow page: **https://the-sentiment-signal-research.yyz1011.chatgpt.site/workflow.html**

This portable static source mirrors the published Sites version. It uses HTML, CSS and vanilla JavaScript without external libraries, analytics, API keys or runtime connectors. The country explorer uses a pinned repository snapshot; it is not a live feed. The site reports archived evaluation outcomes and does not run new classifier inference.

## Explore and download

- Country comparisons across five date windows, with visible classifiable/exclusion counts.
- Common-platform weighting for the supported all-dates comparison.
- Development and reserved model results kept distinct.
- Selectable confusion-matrix class explanations.
- Detailed modeling workflow in SVG and PNG, plus editable Mermaid source.
- Research questions, exploratory results, limitations and claim-level evidence links.

All evidence links pin commit `d659056949afc7065efc4a6085aba570cc254a0f`. The site preserves the synthetic-source limitation and the AI-assisted target provenance, including the owner-provided review-completion assumption. No independent blind annotation, real-world model validation or cultural generalization is claimed.

## Run locally

From the repository root:

```bash
python3 -m http.server 8000 --directory website
```

Open `http://127.0.0.1:8000/`. A local HTTP server is needed for the JSON data request; opening the HTML directly with a file URL may block it.

Run the dependency-free snapshot and asset checks with:

```bash
python3 website/check_site.py --repository .
```

The checks reconcile country denominators, recompute test macro-F1/accuracy from confusion counts, compare development metrics and verify evidence/asset paths. Browser QA separately checked controls, class explanations, workflow zoom, responsive layouts at 390 and 1280 pixels, and the live published data.

The deployed Site is public to anyone with the link, as requested. GitHub hosts this source mirror; editing this directory does not automatically deploy the live Site. Rebuild the pinned data snapshot and publish through the existing Sites project for an update. Never add hosting credentials to this directory.

## NYU Tandon inspired visual refresh

Updated December 2, 2026: purple masthead, large campus-image hero, bold sans-serif headings, broad editorial sections, accessible contrast and responsive layouts. The student-project identity remains explicit. The campus background is reused unchanged from the team-supplied final PowerPoint; see [asset provenance](assets/README.md). The final presentation links point to current GitHub main; analytical evidence remains pinned to its original snapshot. Date-window controls, platform weighting, model comparison, class-recall selection and workflow zoom retain the same data and behavior.
