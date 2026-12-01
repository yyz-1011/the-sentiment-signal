# Five minute final presentation script

**Presenters:** Yuwei (slides 1–4) and Yizhou (slides 5–7). “We” refers to the full team, including Liwen. Speaker assignments do not change contribution credit.

**Planned duration:** 4 minutes 45 seconds, including one handoff and slide changes. The 558 spoken words take about 268 seconds at 125 words per minute before pauses. Rehearse aloud; timing is an estimate, not an observed rehearsal.

| Presenter | Slides | Planned window | Focus |
|---|---|---|---|
| Yuwei | 1–4 | 0:00–2:38 | Introduction, data, country comparisons and exploratory tests |
| Yizhou | 5–7 | 2:38–4:45 | Modeling, limitations, conclusions and repository |

## Slide 1 · The Sentiment Signal · Yuwei · 0:00–0:20

We are The Sentiment Signal. Our goal is to make country comparisons more defensible and test a simple sentiment classifier. We ask whether observed differences survive composition checks, and whether post text predicts polarity better than a majority baseline.

## Slide 2 · A small and uneven sample · Yuwei · 0:20–1:00

We cleaned 732 source records into 710 posts. The five largest country groups contain almost 84 percent of the sample, so we focus comparisons there while retaining all groups in our tables. We grouped one Scotland post with the UK. Our polarity labels were AI-assisted, with team acceptance recorded under the project owner's review assumption. We retained 24 exclusions and 686 classifiable posts. That process does not establish independent blind annotation, and the source itself is synthetic.

## Slide 3 · Country differences depend on the comparison · Yuwei · 1:00–1:48

Among classifiable posts, the positive share is 65 percent in the USA and about 51 percent in India. We gave every country the same platform mix, which changed each share by at most 1.19 percentage points. Platform composition alone therefore explains little of this sample gap. But the conclusion depends on the comparison: Australia leads in the observed 2023 subset, based on only 14 classifiable posts. An alternative AI label review also changes some shares. These checks support careful sample descriptions, not claims about national culture or population sentiment.

## Slide 4 · Exploration includes inconclusive results · Yuwei · 1:48–2:38

We tested three questions motivated by exploration, using exact-text representatives and permutations within comparable blocks. We found limited evidence of overall positive-share differences by period or platform; this does not prove the groups are identical. For recorded interactions, the USA averages about 6.45 more likes plus retweets than the other four main groups. Its Holm-adjusted p-value is 0.0018 under our platform-and-period blocked reference. That result depends on exchangeability assumptions. These counts have no impressions denominator, so we do not interpret them as engagement rates or causal country effects. Yizhou will now explain how we tested the classifier.

## Slide 5 · Linear SVM beats the majority baseline · Yizhou · 2:38–3:35

Thank you, Yuwei. Our initial experiment predicted the publisher's many emotion labels. The final model instead predicts positive, negative or neutral, so those scores are not directly comparable. After exclusions, we kept the original boundary: 544 development posts and 142 reserved posts. We compared a majority baseline, logistic regression and linear SVM using four grouped development folds. SVM led at 0.643 mean macro-F1. We removed explicit hashtags, fitted vocabulary within training folds and froze the selected configuration. In the archived reserved evaluation, SVM achieved 0.652 macro-F1 and 78.2 percent accuracy. The baseline achieved 0.248 macro-F1. Macro-F1 gives each class equal weight, which matters with this positive majority.

## Slide 6 · Neutral sentiment remains the main weakness · Yizhou · 3:35–4:15

The confusion matrix shows where the model fails. It correctly identifies 80 of 84 positive posts and 27 of 43 negative posts, but only four of fifteen neutral posts. Many mistakes become positive predictions. A factual blog-post announcement is one example. We also found difficulties with negation and mixed emotion during development. Feature coefficients highlight recognizable emotion words, but shared synthetic wording may encourage shortcuts. We have not changed the model after inspecting the reserved results.

## Slide 7 · Useful sample evidence with clear limits · Yizhou · 4:15–4:45

We answered both project questions within this sample. Country patterns persist under platform weighting but vary with calendar support and label interpretation. The classifier beats the majority baseline, while neutral recall remains weak. Our next priority is documented independent annotation and a genuinely new evaluation sample, with stronger checks for shared templates. Our repository links every main claim to its data and reproducible analysis. Thank you.

## Delivery notes

- Yuwei finishes slide 4 with the handoff sentence. Yizhou advances to slide 5 and begins with “Thank you, Yuwei.”
- Keep the transition brief. Yuwei can operate the slides during Yizhou’s section; agree the arrangement before rehearsal.
- At 2:38, begin slide 5. At 4:15, begin slide 7. Aim to finish by 4:45.
- If behind, omit “An alternative AI label review also changes some shares” on slide 3 and the feature-coefficient sentence on slide 6. Keep the scientific qualifications and the final repository link.
- For questions, Yuwei leads country/time/statistics answers; Yizhou leads data/labels/model evaluation answers. Liwen remains credited and may add clarification if the team wishes.
