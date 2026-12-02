# Modeling workflow

This diagram records both modeling tasks and their different targets. The final pipeline keeps 544 development posts separate from 142 reserved posts, uses training-fold-only vocabulary, freezes selection before evaluation, and preserves the distinction between the historical tested model and the later artifact reconstruction.

![Detailed modeling workflow](../../../website/assets/modeling-workflow.svg)

Download [SVG](../../../website/assets/modeling-workflow.svg), [PNG](../../../website/assets/modeling-workflow.png), or [editable Mermaid source](../../../website/assets/modeling-workflow.mmd). The site also includes a zoomable workflow page and an accessible text description.

## Editable graph

```mermaid
flowchart TD
 A[732 source posts] --> B[Clean: 710 posts and 706 normalized text groups]
 B --> I[Initial target: publisher emotion labels]
 I --> IS[Fixed text-group split: 565 development and 145 reserved]
 IS --> IC[Three grouped folds; training-only vocabulary; three classifiers; two text variants]
 IC --> IR[Initial SVM pooled development macro-F1 0.1941; no reserved evaluation]
 B --> L[AI-assisted target version: 420 positive, 190 negative, 76 neutral, 24 exclude]
 L --> E[686 eligible posts; preserve exclusions in coverage]
 E --> S[Reuse original split IDs: 544 development and 142 reserved]
 IS -. same boundary .-> S
 S --> D[Four archived grouped and stratified development folds]
 S --> H[142 reserved: 43 negative, 15 neutral, 84 positive]
 D --> P[Within each fold: remove explicit hashtags; fit word 1-2 gram TF-IDF on training rows only]
 P --> C[Compare majority, logistic regression and linear SVM]
 C --> M[Mean fold macro-F1; paired original-text sensitivity on same folds]
 M --> W[Select SVM: 0.6431; logistic 0.3830; majority 0.2540]
 W --> F[Freeze target, split, eligibility, preprocessing and model settings]
 F --> R[Refit frozen SVM on all 544 development posts]
 R --> T[Recorded reserved evaluation: SVM and majority only]
 H --> T
 T --> V[SVM macro-F1 0.6524 and accuracy 78.2%; majority macro-F1 0.2478]
 V --> X[Class metrics, confusion and errors: neutral recall 4 of 15]
 X --> N[No retuning on opened reserve; next evaluation needs new independent data]
 R -. later reconstruction .-> AR[Development-only artifact under sklearn 1.9.1; no new reserved predictions]
```

## Interpretation

- The initial experiment predicts supplied emotion labels; its 0.1941 development macro-F1 is not directly comparable with the final three-class score.
- The reserved boundary is reused; 24 exclusions leave 544 development and 142 reserved posts.
- SVM selection uses the mean macro-F1 of four archived development folds, not the reserved results.
- The final model is fit on development data only. Reported reserved performance is archived, with no new predictions made for the site.
- AI-assisted label provenance and synthetic-source limits remain explicit. New refinements require independent labels and a new evaluation sample.
