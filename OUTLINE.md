# Outline of the Section 5 material

The best match is `cs1090a_sec05.ipynb`, the extended Section 5 master.
It connects uncertainty in regression coefficients to collinearity, variance inflation, rotated directions, ridge, and lasso.
Its main lesson has six parts, followed by five topics marked for later work.

The original is in `/Users/rahul/Harvard/2026-CS1090A-private/hw/hw3-materials/sec05-regularization-bootstrap/`.
The separate notebook in `/Users/rahul/Harvard/sec5-rahul/` is a companion to this material.
Both are copied here.

Cell references below count every cell from 1, including Markdown cells.
They refer to the preserved copies.

## Main lesson in the extended master

| Part | Cells | Topics and activities |
|---|---|---|
| Opening | 1 to 6 | Objectives, the 442-patient diabetes study, and predictions about coefficient stability and the effect of a penalty on unseen-data performance. |
| 1. The ten-predictor model | 7 to 37 | Load raw predictors, recode sex, keep full and reduced feature lists, split development/test rows, standardize, fit ordinary least squares (OLS), and read conditional coefficients. Contrast total cholesterol's positive marginal association with its negative fitted partial slope. |
| 2. The bootstrap | 38 to 55 | Resample patients and refit preprocessing and OLS. Compare coefficient distributions, 95% percentile intervals, effect size, precision, and evidence against a zero coefficient. Contrast BMI and blood pressure with unstable serum coefficients. |
| 3. Collinearity and variance inflation | 56 to 64 | Inspect predictor and serum correlation matrices. Regress each predictor on the others. Define the variance inflation factor, or VIF, as `1 / (1 - R_j^2)`. Relate leftover predictor variation to uncertainty in its conditional slope. |
| 4. Geometry of collinearity | 65 to 88 | Rotate standardized S1/S2 into sum and difference directions. Compare their variances, then use singular value decomposition (SVD) to rotate all ten predictors. Inspect strong and weak directions and the serum loadings. Plot bootstrap S1/S2 coefficient pairs and compare uncertainty in their sum and difference. |
| 5. Ridge regression | 89 to 109 | Define the squared-error objective with an L2 penalty and an unpenalized intercept. Derive shrinkage separately along each rotated direction. Choose alpha by cross-validation, compare test R², plot directional shrinkage and coefficient paths, and discuss why an original coefficient can change sign. |
| 6. Lasso regression | 110 to 142 | Fit fixed penalties and a cross-validated penalty. Inspect exact zeros, test R², coefficient paths, the order of zeroing, and the cross-validation error curve. Compare lasso selection with bootstrap intervals and explain why a lasso zero does not establish a zero population coefficient. |
| Concept recap | 143 | Connect conditional slopes, bootstrap uncertainty, collinearity, thin predictor directions, ridge shrinkage, and lasso sparsity. |

The directions in Part 4 are the principal-component directions of the standardized predictor matrix.
The notebook computes them with `np.linalg.svd`, rather than a `PCA` estimator.
It uses all directions to explain the geometry. It does not fit a separate principal-component regression model.

The connection to ridge is the multiplier

```text
d_j² / (d_j² + alpha)
```

Here `d_j²` is the total squared spread along rotated direction `j`.
Directions with little observed spread receive more shrinkage.
The notebook distinguishes low variance in predictor space from high sampling variance in estimated coefficients.

The opening includes a prediction prompt. Later cells include coding exercises, discussion checkpoints, worked answers, and conceptual summaries.
The copied master includes instructor answers and source tags.

## Every topic marked for later work

Cell 144 lists five later topics and says they are outside the expected or assessed section work.
The outline below follows that list's order.
The final three headings reuse A1 to A3, so the source has inconsistent appendix numbering.

| Order in the list | Source heading and cells | What students investigate |
|---|---|---|
| A1 | Appendix 1. Dropping predictors in the serum block, 145 to 166 | Remove S4/S5/S6 while keeping S1/S2/S3. Compare OLS coefficients and bootstrap intervals, recompute VIFs and weak directions, and examine the shared S1+S2 coefficient. Refit ridge and lasso and compare their chosen penalties and coefficient behavior. Explain how dropping predictors changes both the geometry and the meaning of a conditional slope. |
| A2 | Appendix 2. Ridge and lasso on a wider design, 167 to 188 | Expand ten predictors to 65 linear, squared, and interaction columns. Compare rows per coefficient and cross-validated R² for OLS, ridge, and lasso. Inspect which expanded columns lasso retains and why regularization can help when the number of columns grows. Finish with reflection prompts and an exit ticket. |
| A3 | A1. A permutation test for S1's coefficient, 189 to 196 | Build null distributions by shuffling the target and by shuffling only S1. Compare their spreads and empirical tail fractions. Discuss which predictor relationships each shuffle preserves or breaks. The interpretation of these null hypotheses needs review before reuse. |
| A4 | A2. A confidence interval for a prediction, and a prediction interval, 197 to 204 | Bootstrap a fitted prediction for one test patient. Then add resampled residuals to represent individual outcome variation. Compare the intervals, locate the actual outcome, and distinguish uncertainty in the estimated mean from variation among individual patients. |
| A5 | A3. The elastic net, 205 to 209 | Combine L1 and L2 penalties with `l1_ratio=0.5` and choose alpha by cross-validation. Compare OLS, ridge, lasso, and elastic-net coefficients, especially S1/S2. Count exact zeros and inspect test R². |

The last three topics contain explicit Explore questions and worked answers in the master.
The first two are longer experiments, including plots, comparisons, and conceptual explanations.
The polynomial-design experiment also includes a coding exercise.

## The companion notebook

`diabetes_collinearity_ridge_lasso_teaching.ipynb` has a more compact, continuous derivation.
Its cell sources and saved outputs match the companion found alongside the course notebooks.
The copies have different metadata. This folder preserves the `sec5-rahul` copy.

| Section | Cells | Content |
|---|---|---|
| Opening and 1. Data/preprocessing | 1 to 3 | Raw diabetes predictors, binary sex indicator, scaling in a pipeline, and full/reduced feature lists. |
| 2. Bootstrap OLS | 4 to 9 | Coefficient intervals, strength versus precision, and statistical versus practical significance. |
| 3. Correlation | 10 to 11 | Correlation among serum predictors. |
| 4. VIF | 12 to 15 | Auxiliary regressions, variance inflation, and conditional variation. |
| 5. Two-dimensional geometry | 16 to 18 | S1+S2 and S1-S2 directions and their connection to holding other predictors fixed. |
| 6. Full-space rotation | 19 to 25 | SVD, directional variance, the OLS inverse, and the weakest serum direction. |
| 7. Drop S4/S5/S6 | 26 to 32 | Changed conditional coefficients, bootstrap behavior, VIFs, and reduced-model geometry. |
| 8. Shared S1+S2 coefficient | 33 to 35 | Bootstrap the shared-direction coefficient in the full and reduced models. |
| 9. Ridge | 36 to 40 | L2 objective, directional shrinkage, cross-validated full/reduced fits, and shrinkage plots. |
| 10. Lasso | 41 to 45 | L1 objective, dependence on the original axes, and contrasting full/reduced selection. |
| 11. Return to bootstrap | 46 | Explain why sparse selection and a bootstrap interval answer different questions. |
| Conceptual map | 47 | Connect collinearity, thin directions, uncertainty, ridge, and lasso. |
| Optional instructor note | 48 | Use S1/S2 alone for the picture, but retain S3 in the reduced regression to preserve the lasso comparison. |

The companion uses all 442 patients, 3,000 bootstrap resamples per model, and ten-fold cross-validation.
The extended master starts with a 331/111 development/test split and five-fold cross-validation.
Their numerical examples should therefore remain attached to their own notebooks.
The companion has no separate five-topic later-work appendix. Its optional instructor note is its only explicitly optional section.

## The shorter Section 5 versions

The preserved student and solutions versions have five main parts:

1. The ten-predictor model.
2. The bootstrap.
3. Ridge regression.
4. Lasso regression.
5. Ridge and lasso on a wider polynomial design.

Their later-work appendix contains permutation tests, prediction intervals, and elastic net.
They omit the extended master's VIF section, full rotated-direction development, and reduced-serum appendix.
The revised notebook also follows this shorter structure.
The local files establish these differences, but they do not establish which notebook was actually used in class.

## Issues to resolve before group use

A fresh execution of the extended master stops at cell 41 with an undefined `bootstrap_coefs`.
Later cells also contain stale variable names and calls to `coefficients` without its required argument.
The reduced bootstrap uses all patients, while the full bootstrap uses development rows.
A fixed-penalty lasso loop omits scaling, and the permutation-test interpretation needs correction.
The source issues need attention in a future teaching revision. The preserved copies remain unchanged.
