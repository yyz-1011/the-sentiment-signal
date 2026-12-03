# Likely judge questions

**What problem does the project solve?** We demonstrate a workflow for comparing country samples with explicit denominators and composition checks, and assess whether a simple text classifier predicts the project's polarity targets better than a majority baseline. This is analytical feasibility, not a deployed monitoring or recommendation system.

**Did you consider countries and culture?** Yes. We retained 32 geography groups, focused the main comparisons on five with more support, checked shared platform weights and restricted dates, and showed exclusions. The country field is supplied geography, not direct cultural measurement. The synthetic sample cannot establish population or cultural effects.

**Are the labels independently human annotated?** They began as AI semantic suggestions. The repository records their acceptance and adjudication under the owner's instruction assuming completed team review. Individual blind-review evidence and signatures were not supplied. We disclose that limitation rather than call agreement between AI-filled copies inter-human reliability.

**Why not adopt Yuwei's 22 revised labels?** They are retained as an alternate AI-derived sensitivity analysis. Changing frozen labels after the reserved model results are known would create a new evaluation target. The main result retains the canonical version; the alternative describes label uncertainty without retuning the tested model.

**Why macro-F1 rather than accuracy alone?** Every class contributes equally. The majority baseline already obtains 59.2% accuracy by predicting positive, but its macro-F1 is only 0.248. SVM has 78.2% accuracy and 0.652 macro-F1; neutral recall of 26.7% remains a weakness.

**How did you limit leakage?** Normalized identical-text groups stay together across development folds and the fixed reserved boundary. Vocabulary is learned within training folds. The model uses text only, and explicit hashtags are removed in the primary version. Country, platform, engagement, IDs and the separate hashtags column are not predictors. Near-duplicate templates, shared users and source construction remain concerns; no temporal or country-held-out transfer was established.

**Why are the initial and final F1 scores so different?** They predict different targets: 170 supplied emotion labels within the initial development sample versus three canonical polarity categories in the final experiment. They are not a before/after score improvement on a fixed task.

**What do the p-values mean?** They compare a within-block centered/scaled statistic against 4,999 within-block outcome shuffles, with Holm correction across three exploratory comparisons. Eligibility requires supported comparison levels. The plotted means are raw summaries of the eligible records. Results rely on exchangeability, which synthetic construction and templates may undermine. Failure to reject is not proof of equality, and a small p-value is not evidence of causation.

**Can we use this classifier on real social media?** Not on the strength of this evaluation. The next study needs a new external sample, independently documented human targets, checks for templates and evaluation of neutral/mixed language. No real-world deployment performance is claimed.

**Was the test rerun during this final integration?** No new reserved predictions were made. We recalculated arithmetic from archived predictions, replayed development folds and reconstructed the frozen pipeline on development data only. The new binary is explicitly identified as a current-runtime reconstruction rather than the original historical tested object.

**Is there an interactive demonstration?** The [public research site](https://the-sentiment-signal-research.yyz1011.chatgpt.site) provides country comparisons, archived model results and a detailed workflow. It does not run live classifier inference. The graph/source tables, notebooks and prediction helper support further inspection.

**Were the hypotheses set before seeing any data?** No preregistration is claimed. The final presentation places the research questions and expectations before the results for clarity, while stating that they were refined after EDA. The interaction comparison uses the stated exploratory blocked null; the model comparison reports an observed macro-F1 advantage without a significance claim.
