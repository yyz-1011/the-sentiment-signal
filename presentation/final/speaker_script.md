# Five minute final presentation script

One presenter; “we” refers to the team. Planned duration: 4 minutes 45 seconds, including pauses and slide changes. Rehearse at a comfortable pace; the estimates below are planning targets, not a measured rehearsal.

## Slide 1 · The Sentiment Signal · 0:00–0:20

We are The Sentiment Signal. Our goal is to make country comparisons more defensible and test a simple sentiment classifier. We ask whether observed differences survive composition checks, and whether post text predicts polarity better than a majority baseline.

## Slide 2 · A small and uneven sample · 0:20–1:00

We cleaned 732 source records into 710 posts. The five largest country groups contain almost 84 percent of the sample, so we focus comparisons there while retaining all groups in our tables. We grouped one Scotland post with the UK. Our polarity labels were AI-assisted, with team acceptance recorded under the project owner's review assumption. We retained 24 exclusions and 686 classifiable posts. That process does not establish independent blind annotation, and the source itself is synthetic.

## Slide 3 · Country differences depend on the comparison · 1:00–1:50

Among classifiable posts, the positive share is 65 percent in the USA and about 51 percent in India. We gave every country the same platform mix, which changed each share by at most 1.19 percentage points. Platform composition alone therefore explains little of this sample gap. But the conclusion depends on the comparison: Australia leads in the observed 2023 subset, based on only 14 classifiable posts. An alternative AI label review also changes some shares. These checks support careful sample descriptions, not claims about national culture or population sentiment.

## Slide 4 · Exploration includes inconclusive results · 1:50–2:35

We tested three questions motivated by exploration, using exact-text representatives and permutations within comparable blocks. We found limited evidence of overall positive-share differences by period or platform; this does not prove the groups are identical. For recorded interactions, the USA averages about 6.45 more likes plus retweets than the other four main groups. Its Holm-adjusted p-value is 0.0018 under our platform-and-period blocked reference. That result depends on exchangeability assumptions. These counts have no impressions denominator, so we do not interpret them as engagement rates or causal country effects.

## Slide 5 · Linear SVM beats the majority baseline · 2:35–3:35

Our initial experiment predicted the publisher's many emotion labels. The final model instead predicts positive, negative or neutral, so those scores are not directly comparable. After exclusions, we kept the original boundary: 544 development posts and 142 reserved posts. We compared a majority baseline, logistic regression and linear SVM using four grouped development folds. SVM led at 0.643 mean macro-F1. We removed explicit hashtags, fitted vocabulary within training folds and froze the selected configuration. In the archived reserved evaluation, SVM achieved 0.652 macro-F1 and 78.2 percent accuracy. The baseline achieved 0.248 macro-F1. Macro-F1 gives each class equal weight, which matters with this positive majority.

## Slide 6 · Neutral sentiment remains the main weakness · 3:35–4:15

The confusion matrix shows where the model fails. It correctly identifies 80 of 84 positive posts and 27 of 43 negative posts, but only four of fifteen neutral posts. Many mistakes become positive predictions. A factual blog-post announcement is one example. We also found difficulties with negation and mixed emotion during development. Feature coefficients highlight recognizable emotion words, but shared synthetic wording may encourage shortcuts. We have not changed the model after inspecting the reserved results.

## Slide 7 · Useful sample evidence with clear limits · 4:15–4:45

We answered both project questions within this sample. Country patterns persist under platform weighting but vary with calendar support and label interpretation. The classifier beats the majority baseline, while neutral recall remains weak. Our next priority is documented independent annotation and a genuinely new evaluation sample, with stronger checks for shared templates. Our repository links every main claim to its data and reproducible analysis. Thank you.
