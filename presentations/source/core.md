## What can we learn from one regression? {#shared-question .hero-title}

[The same fit can predict reasonably well and give unstable individual slopes.]{.key}

We use ten baseline measurements from 442 diabetes patients to predict disease progression one year later.

::: notes
Use these four opening slides once if the teams present in sequence. Start by naming the prediction target. Ask the room what they would look at to judge a prediction, then what they would look at to judge a slope.
:::

## We fit and compare models on development patients {#shared-split}

![The 442 patients split into 331 for development and 111 reserved for a final test. Each validation round fits on four development folds and checks the fifth.](assets/split.svg){.ds-fit .zoomable}

::: notes
We report root mean squared error, or RMSE, in disease-progression points. The same five validation folds let us compare models on the same patients. Each fit learns its centering and scaling from its own training rows. The reserved 111 patients stay out of these investigations.
:::

## Overlap among predictors inflates slope variance {#shared-vif data-step-summary="match"}

:::: {.two-col}
::: {.equation-steps data-equation-steps="remaining|inflation" data-step-indices="1|2"}
$$
\htmlClass{inflation}{\mathrm{VIF}_j}
=\frac{1}{\htmlClass{remaining}{1-R_j^2}}
$$
:::
::: {}
[Regress predictor $j$ on the others. The fraction $1-R_j^2$ is the variation left over.]{.fragment data-match="remaining" data-fragment-index="1"}

[The variance inflation factor compares slope variance at the same predictor spread and error variance.]{.fragment data-match="inflation" data-fragment-index="2"}
:::
::::

::: notes
Advance through the two terms. In the shared fit, S1 (total cholesterol) has a positive marginal correlation with the outcome, about 0.25, and a negative partial slope, about minus 32.7 points per development standard deviation. The partial slope holds the other predictors fixed. Its sign alone tells us little about its precision.
:::

## PC2 has less predictor spread than PC1 {#shared-pca}

![Scores from all ten standardized predictors on the same scale. PC9 and PC10 form the compact middle cloud.](assets/core-pca.png){.ds-fit .zoomable}

::: notes
Remind the room that principal component analysis, or PCA, rotates the predictor coordinates. Point to the right panel to make the difference between PC1 and PC10 visible on identical axes. PCA never saw the outcomes. Wide spread does not tell us how strongly that direction predicts progression.
:::
