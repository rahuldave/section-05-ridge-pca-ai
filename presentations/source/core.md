## Can a model predict well when its slopes are unstable? {#shared-question .hero-title}

We use ten baseline measurements from 442 diabetes patients to predict disease progression one year later.

[We will use the same fit to ask two questions. How accurate are its predictions, and how much can we learn from its individual slopes?]{.key}

::: notes
Use these four opening slides once if the teams present in sequence. Start by naming the prediction target. Ask the room what they would look at to judge a prediction, then what they would look at to judge a slope.
:::

## For prediction, we start by leaving patients out of each fit {#shared-split}

![Each round fits on four development folds and checks the fifth. We report root mean squared error, or RMSE, in progression points.](assets/split.svg){.ds-fit .zoomable}

::: notes
We report root mean squared error, or RMSE, in disease-progression points. The same five validation folds let us compare models on the same patients. Each fit learns its centering and scaling from its own training rows. The reserved 111 patients stay out of these investigations.
:::

## For slopes, we ask how much predictor variation is left {#shared-vif data-step-summary="match"}

:::: {.two-col}
::: {.equation-steps data-equation-steps="remaining|inflation" data-step-indices="1|2"}
$$
\htmlClass{inflation}{\mathrm{VIF}_j}
=\frac{1}{\htmlClass{remaining}{1-R_j^2}}
$$
:::
::: {}
[Regress predictor $j$ on the others. The fraction $1-R_j^2$ is the variation left over.]{.fragment data-match="remaining" data-fragment-index="1"}

[The variance inflation factor tells us how many times larger slope variance is because of predictor overlap.]{.fragment data-match="inflation" data-fragment-index="2"}
:::
::::

::: notes
Advance through the two terms. The VIF comparison holds total predictor spread and error variance fixed. In the shared fit, S1 (total cholesterol) has a positive marginal correlation with the outcome, about 0.25, and a negative partial slope, about minus 32.7 points per development standard deviation. The partial slope holds the other predictors fixed. Its sign alone tells us little about its precision.
:::

## The predictor spread depends on the direction we look {#shared-pca}

![On the same scale, PC2 has less spread than PC1 and PC10 is thinner still. Each team asks what this shared data can tell us about a different modeling choice.](assets/core-pca.png){.ds-fit .zoomable}

::: notes
Remind the room that principal component analysis, or PCA, rotates the predictor coordinates. Point to the right panel to make the difference between PC1 and PC10 visible on identical axes. PCA never saw the outcomes. Wide spread does not tell us how strongly that direction predicts progression.
:::
