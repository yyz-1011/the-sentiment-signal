# The Sentiment Signal

Draft timing is six minutes. Confirm the official slot before rehearsal. Suggested speakers follow the teams’ analysis roles.

## 1 · Research questions — Yizhou, 30 seconds

We asked how polarity and recorded interactions vary across geographic groups in our synthetic social-media sample, and whether a text model can beat a majority prediction. We compared the same groups across platforms and time windows, then reserved a fixed set of text groups for the model evaluation.

## 2 · Coverage and labels — Yuwei, 55 seconds

Cleaning retained 710 of 732 supplied records. We counted the single Scotland post under UK for analysis. The five largest groups account for 594 posts, or 83.7 percent. We retained the other 27 groups in the tables. Our polarity targets came from an AI-assisted labeling process. The canonical repository file records team acceptance under a review assumption. It contains 420 positive, 190 negative, 76 neutral and 24 excluded posts. Independent blind review and individual adjudication were not verified.

## 3 · Polarity and platform mix — Liwen, 55 seconds

The figure uses the classifiable posts in each country as its denominator. The United States has 117 positive labels out of 180, or 65 percent. India has 33 out of 65, or about 51 percent. We then applied the same platform weights to every country. That changed the positive shares by at most 1.19 percentage points, so platform proportions alone explain little of this observed gap. Time coverage could still matter. The 2023 Australia estimate, for example, is based on just 14 posts.

## 4 · Exploratory tests — Yuwei, 55 seconds

We ran three block-permutation tests, after removing duplicate exact texts for these tests. The overall positive shares are similar across the two time periods and across platforms under the blocked tests. The United States averages 66.80 likes plus retweets, compared with 60.34 in the other four large groups pooled. This difference is unusual under the platform-and-period blocked reference. The comparison came from earlier exploration and uses synthetic data. Recorded interactions are counts without impressions, and the country field represents geography. We can describe this sample without inferring population behavior or culture.

## 5 · Model development and test — Yizhou, 70 seconds

Our initial experiment predicted the publisher’s emotion labels. Its top development macro-F1 was 0.194 across 170 observed development categories. The final experiment uses a different three-class target. We kept the original reserved boundary and trained with grouped cross-validation on 544 posts. Linear SVM led at 0.643 mean development macro-F1, compared with 0.383 for logistic regression and 0.254 for the majority baseline. The SVM changed by only 0.0034 when embedded hashtags were retained in the same folds. We froze the hashtag-stripped model, trained on the full development set and evaluated it once on 142 reserved posts. Its macro-F1 was 0.652, and the baseline was 0.248.

## 6 · Where the model struggles — Liwen, 55 seconds

Rows are assigned labels and columns are predictions. The model correctly labeled 80 of 84 positive posts and 27 of 43 negative posts. It correctly labeled just four of the fifteen neutral posts. One neutral status update about publishing a blog post was predicted positive. Finer cues such as negation and mixed emotion were also difficult in development. The corpus contains repeated wording even after removing exact duplicates, which could make the learned patterns less transferable.

## 7 · Takeaways — Liwen, 40 seconds

With common platform weights, the largest country groups still differ in their observed polarity. The text classifier beats the majority baseline for these assigned targets, with neutral performance as the clearest weakness. A next evaluation should use documented independent annotation, a genuinely new sample and stronger checks for template overlap. Our repository has the evidence tables, fixed split and reproduction commands.

## Q&A

- **Why macro-F1?** Each class contributes equally, so the positive majority cannot dominate the summary by frequency.
- **What do the adjusted p-values mean?** They compare the observed statistic with a within-block shuffle under the corresponding null, with Holm adjustment across the three exploratory tests.
- **Can the classifier generalize to real users?** We measured agreement with AI-assisted targets inside one synthetic corpus. An external human-labeled sample is needed to answer that.
- **Why remove hashtags?** Embedded hashtags can name an emotion directly. The paired check used identical folds with both text variants. The separate hashtag column was outside the model.
