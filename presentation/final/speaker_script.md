# Five minute final presentation script

**Presenters:** Yuwei (slides 1–5) and Yizhou (slides 6–8). “We” refers to the full team, including Liwen. Speaker assignments do not change contribution credit.

**Planned duration:** 4 minutes 45 seconds, including one handoff and slide changes. 540 spoken words; rehearse aloud because this is estimated pacing.

| Presenter | Slides | Planned window | Focus |
|---|---|---|---|
| Yuwei | 1–5 | 0:00–2:38 | Introduction, questions/hypotheses, data, country comparisons and exploratory tests |
| Yizhou | 6–8 | 2:38–4:45 | Modeling, limitations, conclusions and repository |

## Slide 1 · The Sentiment Signal · Yuwei · 0:00–0:15

We are The Sentiment Signal. We investigate how to compare country samples responsibly and whether a simple text model can classify polarity in this synthetic dataset.

## Slide 2 · Research questions and hypotheses · Yuwei · 0:15–0:45

We ask whether country differences remain after composition checks. Our exploratory hypothesis is that country interaction differences persist within comparable platform and period groups. We also ask whether text predicts polarity better than the majority baseline, expecting higher macro-F1. These expectations were refined after exploration, rather than registered before seeing the data.

## Slide 3 · A small and uneven sample · Yuwei · 0:45–1:15

We retained 710 of 732 source records. Five country groups contain almost 84 percent, so we focus there while retaining all groups in our tables. One Scotland post is grouped with the UK. AI-assisted labels leave 686 classifiable posts and 24 exclusions. Team acceptance is recorded under the owner's review assumption; independent blind annotation is not established. The source is synthetic.

## Slide 4 · Country differences depend on the comparison · Yuwei · 1:15–1:58

Among classifiable posts, the positive share is 65 percent in the USA and about 51 percent in India. Giving every country the same platform mix changes each share by at most 1.19 percentage points. Platform composition alone explains little of this sample gap. But Australia leads in observed 2023, based on only 14 classifiable posts. Alternative AI labels also affect shares. These checks support sample descriptions, not claims about culture or population sentiment.

## Slide 5 · Exploration includes inconclusive results · Yuwei · 1:58–2:38

Our exploratory blocked tests find limited evidence of positive-share differences by period or platform; this does not prove equality. USA recorded interactions average about 6.45 more likes plus retweets than the other four main groups. The Holm-adjusted p-value is 0.0018 under platform-and-period blocking. That supports the interaction hypothesis within this reference, subject to exchangeability assumptions. These counts are not exposure-normalized engagement rates or causal effects. Yizhou will now explain the classifier results.

## Slide 6 · Linear SVM beats the majority baseline · Yizhou · 2:38–3:35

Thank you, Yuwei. Our initial experiment predicted the publisher's many emotion labels. The final model instead predicts positive, negative or neutral, so those scores are not directly comparable. After exclusions, we kept the original boundary: 544 development posts and 142 reserved posts. We compared a majority baseline, logistic regression and linear SVM using four grouped development folds. SVM led at 0.643 mean macro-F1. We removed explicit hashtags, fitted vocabulary within training folds and froze the selected configuration. In the archived reserved evaluation, SVM achieved 0.652 macro-F1 and 78.2 percent accuracy. The baseline achieved 0.248 macro-F1. Macro-F1 gives each class equal weight, which matters with this positive majority.

## Slide 7 · Neutral sentiment remains the main weakness · Yizhou · 3:35–4:15

The confusion matrix shows where the model fails. It correctly identifies 80 of 84 positive posts and 27 of 43 negative posts, but only four of fifteen neutral posts. Many mistakes become positive predictions. A factual blog-post announcement is one example. We also found difficulties with negation and mixed emotion during development. Feature coefficients highlight recognizable emotion words, but shared synthetic wording may encourage shortcuts. We have not changed the model after inspecting the reserved results.

## Slide 8 · Useful sample evidence with clear limits · Yizhou · 4:15–4:45

We answered both project questions within this sample. Country patterns persist under platform weighting but vary with calendar support and label interpretation. The classifier beats the majority baseline, while neutral recall remains weak. Our next priority is documented independent annotation and a genuinely new evaluation sample, with stronger checks for shared templates. Our repository links every main claim to its data and reproducible analysis. Thank you.

## Delivery notes

- Yuwei finishes slide 5 with the handoff. Yizhou begins slide 6 with “Thank you, Yuwei.”
- At 2:38, begin slide 6. At 4:15, begin slide 8. Aim to finish by 4:45.
- If behind, omit the alternative-label sentence on slide 4 and the feature-coefficient sentence on slide 7. Retain the research questions and essential qualifications.
- Yuwei leads country/time/statistics questions; Yizhou leads data/label/model questions. Liwen remains credited and may add clarification.
