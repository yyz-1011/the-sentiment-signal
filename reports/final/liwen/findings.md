# Country and platform robustness

Codex independently recomputed the calculations from the 710-row cleaned snapshot at GitHub commit `01003f0c185e63cd9c41f94363e657322bd8d614`. This is an independent computational check for Liwen's workstream. Team member sign-off is separate.

## Country handoff check

- The source contains one Scotland post. Counting it under UK yields 32 geography groups. USA 184, UK 141, Canada 131, Australia 70 and India 68 sum to 594 of 710 posts (83.7%). All 32 country counts agree with the published summary.
- The five date windows agree with Yuwei's published counts, means and medians wherever groups have observations. 287 posts are dated 2023. USA leads the five groups on mean recorded interactions in each window. Canada leads on the all-date median (63). UK and Canada switch mean order when excluding 2023.
- Reweighting country means to the pooled platform distribution moves them by at most 0.179 likes-plus-retweets per post. The current calculation uses pooled weights across all 710 posts. The 27 November handoff quotes 0.167, which corresponds to the pooled mix of the five main countries. Both choices yield the same substantive result. See the sensitivity table for observed and adjusted means.
- Interaction denominators are all posts in each cell, and the original figure's IQRs show the middle half of observed values. They do not quantify inferential uncertainty.

## Polarity and composition

The [canonical label version](../../../data/reviewed/README.md) is AI-assisted and records team acceptance under a completion assumption. Counts are joined by source record. 686 posts are classifiable and 24 excluded. Shares in the five main groups range from 50.8% positive in India (33/65) to 65.0% in USA (117/180). Canada's positive share is 56.3% (71/126), UK's 62.7% (84/134) and Australia's 59.4% (41/69). The excluded counts are respectively 3, 4, 5, 7 and 1 for India, USA, Canada, UK and Australia. The [country table](tables/country_polarity.csv) also retains all smaller groups.

Standardizing to the shared platform mix moves each of the five positive shares by at most 1.19 percentage points, with at least 18 classifiable posts per country-platform cell. This is a compositional sensitivity check. It leaves the observed gap largely intact within this synthetic sample. The [period table](tables/country_period_polarity.csv) shows heterogeneous shifts. For instance, Australia's 2023 estimate is 12/14, compared with 29/55 before 2023. India moves in the other direction, from 23/41 to 10/24. These small, uneven calendar subsets do not support strong country-specific trend claims.

## Exploratory hypothesis tests

Three block-permutation tests use one representative per identical normalized text, keeping the lowest source ID. They compare positive share by period within country-platform blocks, positive share by platform within country-period blocks, and mean recorded interactions for USA versus the other four main groups within platform-period blocks. Each test retains blocks where at least two comparison levels occur. The statistic sums squared, within-block-centered and scaled group outcome projections. We used 4,999 permutations with seed 6074 and Holm adjustment for the three tests. The staged hypotheses were formulated after prior EDA. These p-values describe an exploratory exchangeability reference for this synthetic sample.

| Question | Raw sample effect in eligible blocks | n | Holm p |
|---|---|---:|---:|
| 2023 vs earlier positive share | 60.29% vs 60.40%, −0.11 percentage points | 570 | 0.8064 |
| Positive share across platforms | Facebook 58.99%, Instagram 62.50%, Twitter 59.38%, range 3.51 percentage points | 570 | 0.8064 |
| USA vs other four mean recorded interactions | 66.80 vs 60.34, +6.45 per post | 590 | 0.0018 |

The period and platform tests yield limited evidence of overall differences in positive share under these comparisons. The interaction difference is unusual under the stated within-block permutation reference. Earlier EDA motivated the USA grouping. Exact-text deduplication still leaves possible shared templates, year imbalance, and other unmeasured factors. These tests assume within-block exchangeability under each null. That assumption is a modeling choice in a designed synthetic corpus. Country is supplied geography, and the interaction measure is neither exposure-normalized nor causal. Raw p-values, sample counts and block counts are in [exploratory_tests.csv](tables/exploratory_tests.csv).

## Hashtags, wording and templates

Every cleaned record has two separate-column hashtags. Only 64 post texts contain an embedded hashtag token. The classifier uses only post text. On identical four development folds, retaining embedded hashtags changed SVM mean macro-F1 from 0.6431 to 0.6397, a −0.0034 change confined to one fold. Logistic regression moved by +0.0035. These are paired descriptive differences.

The corpus has 706 distinct normalized texts and four exact duplicate pairs. Eight posts contain the phrase “a symphony of,” an example of surviving shared wording. Hashtag removal and exact-text grouping leave that possibility for shortcut learning. The model still calls the mixed rejection-and-determination development post 699 positive against its assigned negative label, and calls positive post 626 negative despite “not just plants but friendships too.” These are development errors in scope and contextual interpretation. The [model report](../model/README.md) gives class-level effects, reserved-set evidence and split details.

## Reproduce

From the repository root, run `python scripts/final_robustness.py`. The script checks the committed country counts and time summaries, then writes new outputs under `generated/final/liwen/tables`. The report tables are published copies. The deck uses the observed country counts, polarity shares, platform-weighting check, model comparison and confusion matrix. Human reviews, final wording approval and independent teammate reproduction are still separate sign-offs.
