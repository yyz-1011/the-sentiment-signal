# Exploratory statistical questions and hypotheses

The questions were developed after EDA. They remain exploratory and are not a preregistered confirmatory study. All three tests use exact normalized-text representatives (lowest source ID), 4,999 within-block permutations, seed 6074 and Holm adjustment across this family of three.

## Project research questions and expectations

**RQ1:** Do country differences in observed polarity and recorded interactions persist when comparing supported platform and time groups? The country polarity shares and calendar windows are descriptive checks. **H1**, the formal interaction expectation, is that the USA-versus-other-four interaction contrast remains associated with the outcome within platform–period blocks. Its null and exploratory permutation reference are given below; no formal country-polarity hypothesis test is claimed.

**RQ2:** Can text predict positive, negative and neutral labels better than a majority baseline? **H2** is that a development-selected text model achieves higher macro-F1 on the fixed reserved sample. This is an empirical performance comparison; no statistical significance test of the model-score difference was performed.

These statements are now shown before the analysis in the presentation. They were refined after EDA and should not be represented as preregistered or unaffected by prior observation.

| Question | Null comparison | Blocks | Eligible records | Holm p |
|---|---|---|---:|---:|
| Does positive polarity differ between observed 2023 and earlier dates? | No association between period and positive indicator under within-block exchangeability | Country × platform | 570 | 0.8064 |
| Does positive polarity differ by platform? | No association between platform and positive indicator under within-block exchangeability | Country × period | 570 | 0.8064 |
| Do recorded interactions differ between USA and the other four main groups? | No association between this country contrast and interactions under within-block exchangeability | Platform × period | 590 | 0.0018 |

Only the five largest country groups are used. Positive-share tests exclude the 24 unclassifiable records and require at least two comparison levels within each block. The interaction test retains classifiable and excluded posts because its outcome does not use polarity. “Period” means 2023 versus earlier in the observed data, not equal-duration or balanced-calendar samples.

The statistic sums squared group projections after centering the group indicators within blocks and scaling each indicator by its norm. Permutations shuffle outcomes within eligible blocks, preserving group sizes. The Monte Carlo p-value is (exceedances + 1)/(4,999 + 1). The plotted group averages are unadjusted summaries of the eligible records; the p-values refer to the blocked statistic, not a test of the raw marginal difference alone.

The alternate hypothesis in each case is some association under the stated comparison, without a prespecified directional claim. Non-rejection for period/platform is limited evidence, not proof of equality. The USA interaction grouping was motivated by prior exploration. Unknown sampling design, templates, small subsets and synthetic construction limit exchangeability and generalization. No causal, population-level or cultural inference follows. For implementation and complete numeric outputs see `scripts/final_robustness.py` and `reports/final/liwen/tables/exploratory_tests.csv`.
