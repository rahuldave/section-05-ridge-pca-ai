## What are we trying to predict for these patients? {#shared-study}

For 442 people with diabetes, we know ten baseline measurements and a score for disease progression one year later.

A fitted model can give a doctor an expected score for a patient. A researcher might read the same model and ask how the score varies with total cholesterol when the other measurements stay fixed. Those questions need different checks.

::: notes
Teams presenting in sequence can share these four opening slides once and move directly from their question to their own evidence. We report progression points on the study's outcome scale.
:::

## Cholesterol gives us a reason to look closer {#shared-slope}

| On the 331 development patients | What the fit shows |
|---|---|
| Baseline total cholesterol (S1) and one-year progression, without adjustment | Correlation **+0.251** |
| One development SD higher S1, holding nine measurements fixed | Fitted change **−32.68 progression points** |

The serum measurements overlap. Two patients who differ in cholesterol and match on the other nine measurements can be hard to find.

::: notes
The correlation is unitless. The slope is in progression points per development standard deviation of total cholesterol. Its magnitude and the magnitude of the correlation cannot be compared directly. Ask which features would stay fixed in the second comparison.
:::

## Which patients get to judge our predictions? {#shared-patients}

![Of 442 patients, 331 supply the development data. Our five validation folds take turns being held out. The other 111 patients stay reserved.](assets/custom/split.svg){.ds-fit .zoomable}

Ordinary least squares (OLS) on the ten measurements gives mean fold RMSE **54.905 progression points**. We compare prediction methods on the same held-out patients.

::: notes
RMSE is the square root of the mean squared error on a validation fold. The baseline is the arithmetic mean of the five fold RMSEs. Fit preprocessing on training rows. Teams studying uncertainty can reuse the same patient split to check a different quantity.
:::

## The same data look different along different directions {#shared-pcs}

![Each panel uses the same axis scale for these 331 patients. PC2 has less spread than PC1. PC10 is much narrower than either one.](assets/notebook/core-pca.png){.ds-fit .zoomable}

Principal component analysis (PCA) uses the ten predictors to choose the directions. We still need the outcomes to see whether a direction helps predict progression.

::: notes
Read the horizontal and vertical labels before comparing the shapes. The middle panel shows PC9 against PC10. The right panel puts PC1 and PC10 together. Axes use the scores from PCA of standardized measurements.
:::
