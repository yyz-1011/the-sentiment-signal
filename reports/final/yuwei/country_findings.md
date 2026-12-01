# Three country findings for final interpretation

Computational handoff prepared by Codex for Yuwei, 1 December 2026. Main results use
`team_reviewed_v1_20261130`, whose AI-assisted origin and assumed set-level acceptance are
documented in `data/reviewed/`. The assistant's additional 22 proposals are a separate
sensitivity version, not newly approved labels. Final team wording approval is pending.

## 1. Coverage is concentrated; an equal year is not equal calendar support

**Observed pattern.** USA 184, UK 141, Canada 131, Australia 70 and India 68 contain
594/710 posts (83.7%). Scotland's one record remains mapped to UK. All 32 groups are retained.
The canonical labels leave 686 classifiable posts and 24 exclusions overall; the five
groups contain 574 classifiable posts and 20 exclusions.

**Evidence and denominator.** `tables/country_labels_and_exclusions.csv` supplies all-post,
classifiable and exclusion denominators. `tables/country_window_polarity.csv` contains
all five previously specified windows for all 32 groups, including explicit zero-count
cells. Positive percentages use classifiable posts within that exact country/window.

**Alternative explanation.** Country differences can reflect calendar support and sparse
subsets. In 2023, India ends in May and Australia in June, while USA/UK/Canada extend into
October. Label availability and small cells are additional limitations.

**Sensitivity.** Australia's positive share is 12/14 (85.7%) in observed 2023, compared
with 29/55 (52.7%) before 2023. In the shared January–April 2023 window it is 11/13 (84.6%).
The corresponding USA/India shares are 27/42 (64.3%) and 9/23 (39.1%). A common window
improves calendar comparability without making these samples representative or large.

**Justified conclusion.** Report the date restriction and its support beside each country
comparison. These overlapping descriptive windows do not establish country-specific trends.

## 2. The observed polarity gap persists under platform weighting, with label uncertainty

**Observed pattern.** The canonical positive shares are USA 117/180 (65.0%), UK 84/134
(62.7%), Australia 41/69 (59.4%), Canada 71/126 (56.3%) and India 33/65 (50.8%). The USA–India
gap is 14.23 percentage points among classifiable posts. Exclusions are respectively
4/184, 7/141, 1/70, 5/131 and 3/68; they are not silently discarded from coverage.

**Evidence and denominator.** `tables/country_labels_and_exclusions.csv` and Figure 1 show
the three-class shares, classifiable n, excluded count and exclusions/all-country-posts rate.
`tables/positive_platform_sensitivity.csv` uses a single platform reference pooled from
classifiable posts in the five main groups; every country/platform cell has at least 18 posts.

**Alternative explanation.** Time composition, templates, label interpretation and the
synthetic construction remain plausible explanations. Platform standardization is not
joint time/platform adjustment or causal control.

**Sensitivity.** Common platform weights change any share by at most 1.187 percentage
points. A full assistant reread proposes 22 alternative decisions; under those unapproved
proposals the maximum main-country change is 3.918 points in India. The five-country
all-date ordering remains unchanged, but the USA–India gap becomes 11.42 points. Two
AI-derived judgments do not provide independent human validation.

**Justified conclusion.** The platform mix alone explains little of the canonical sample
gap. State the label version and its provenance; do not describe these as population or
cultural differences, and do not describe the proposed review as accepted adjudication.

## 3. Interaction means and polarity rankings answer different questions

**Observed pattern.** USA has mean recorded interactions 66.80; Canada has the largest
all-date median, 63, compared with USA/UK 60. USA leads interaction means in the five
specified date views and three full-period platforms. This does not imply that USA has
the largest positive-label share in each restricted window: Australia leads observed 2023.

**Evidence and denominator.** Use the original country notebook's interaction summaries
over all posts and the new polarity-window table over classifiable posts. Likes + retweets
are recorded counts, not impressions-normalized engagement rates. IQR bars describe the
middle half of observations, not confidence intervals.

**Alternative explanation.** Upper tails, calendar composition, shared wording and an
unknown sampling design can affect the rankings and the exploratory comparison.

**Sensitivity.** UK/Canada interaction-mean order reverses before 2023. Common platform
weights change means by at most 0.166667 using the main-five pooled mix, or 0.178989 using
all 710 posts. Both reference populations are explicit in `tables/interaction_reference_scope.csv`.
Liwen's exact-text-representative, platform/period-blocked USA-versus-other-four test
reproduces 590 eligible records and Holm-adjusted p=0.0018; it remains exploratory.

**Justified conclusion.** Retain the stable descriptive USA interaction-mean pattern and
the unstable outcome/window rankings. Statistical unusualness under the stated permutation
reference does not establish causation, culture or real-world geographic generalization.
