# T4 learning rehearsal and reference comparison

The completed [feature-expansion dialogue](../notebooks/section05_t4_expansion_ai_02.ipynb) supports the same main conclusion as the worked reference. Adding degree-two terms worsens OLS prediction on the saved folds. Regularization removes most of that increase, while the extra terms give no consistent benefit over the corresponding degree-one fits.

The [HTML reading copy](../outputs/section05_t4_expansion_ai_02.html) labels learner questions and tutor replies. It preserves all 20 actual exchanges, the executed attempts, and later refactors. No student copy has been stripped from this notebook.

## What the learner checked

The learner first built one BMI-by-blood-pressure column, then generated all degree-two terms. The resulting design has 65 columns and centered rank 64. The binary sex column duplicates its square. Removing that duplicate changes OLS coefficient allocation but leaves fitted predictions equal within 2.4e-11 points.

The learner compared OLS on the same saved folds, built a reusable pipeline, tried ridge, and separated inner penalty selection from outer evaluation. A best penalty at the grid boundary led to a wider search using outer-training rows only. Degree-one regularized controls then separated the contribution of extra terms from regularization alone.

The full-development lasso fit retains 13 columns at alpha 1. Combining the two identical sex columns gives 12 plotted contributions and changes predictions by at most 5.7e-14 points. The notebook explains why those weights describe a predictive representation and do not establish causal interactions.

## Results and differences from reference 01

The dialogue and reference use the same patients, row order, outer folds, polynomial basis, and preprocessing order. Their inner folds, penalty grids, and lasso solver settings differ. Both recipes are valid, but their selected penalties and scores need not agree.

| Degree | Model | Dialogue outer RMSE | Reference 01 outer RMSE |
|---|---|---:|---:|
| 1 | OLS | 54.905 | 54.905 |
| 1 | Ridge | 54.916 | 54.758 |
| 1 | Lasso | 55.388 | 54.764 |
| 2 | OLS | 64.132 | 64.132 |
| 2 | Ridge | 54.997 | 55.136 |
| 2 | Lasso | 55.450 | 54.975 |

The dialogue uses three unshuffled inner folds. Its ridge candidates are 0.1, 1, 10, 100, 1,000, and 10,000. Its seven lasso candidates are logarithmically spaced from 0.1 to 100. Lasso uses cyclic coordinate updates with a 100,000-iteration limit.

Reference 01 uses three shuffled inner folds with saved seed 109. Its twelve ridge candidates span 0.01 to 1,000, and its twelve lasso candidates span 0.1 to 10. Lasso uses seeded randomized coordinate updates with a 300,000-iteration limit. Both use the default tolerance of 1e-4.

A controlled replay of the dialogue's pipeline with the reference recipe reproduces every reference fold RMSE and R² within the saved tolerances. The differences above come from the search recipes, rather than an implementation mismatch. The dialogue's paired degree-two-minus-degree-one RMSE changes average +9.227 for OLS, +0.081 for ridge, and +0.062 for lasso.

## What the prompts taught

The small questions led to checks at the point where they were needed. The question about binary sex² exposed the rank issue. The question about passing `search` or `search.best_estimator_` clarified which object repeats selection inside each outer fold. The question about the missing degree-one control prevented attributing all improvement to the new terms.

The plot question also changed the presentation. The tutor suggested dots on one vertical scale and warned that joining folds could imply a time trend. The final plot keeps every paired change visible. A later question led to one combined bar for the duplicate sex columns.

The inner-search prompt specified three folds but did not specify shuffling or a common grid recipe. A class that requires exact numerical replication should state those choices when students build the search. A class that permits exploration should require students to record and justify them. Numerical agreement with the TA's first solution is not a substitute for checking a valid method.

The tutor supplied explanations and bounded implementation hints. The largest fenced hint contained seven code lines, below the saved ten-line ceiling. Two replies contain a stray trailing character; those replies remain as received. Neither character entered the code or statistical conclusions.

## Verified improvements carried into reference 02

The [corrected worked reference](../notebooks/section05_t4_expansion_reference_02.ipynb) retains the original search recipe and numerical results. It adds explicit rank and OLS prediction-invariance checks, shows paired fold changes, and combines duplicate coefficient contributions before plotting them. The original reference notebook and both original outputs remain unchanged.

## Execution and numerical checks

Both new notebooks replayed through nbconvert in the locked Python 3.13.3 environment. Each contains the identical twenty-cell core source prefix and five embedded figures, including three investigation figures. Every code cell executed without an error or stderr output. Captured solver-warning counts were zero, and fitted scalers used only the corresponding outer-training rows.

A separate NumPy construction reproduced the polynomial columns and OLS and ridge predictions. The largest prediction difference was 4.1e-10 points. The lasso checks verified iteration limits and reported dual gaps against the configured stopping bounds for the ten outer fitted models. Those tolerance checks do not establish unique coefficients for duplicate columns.

The [JSON receipt](t4-comparison-02.json) records file hashes, recipes, numerical comparisons, and solver checks. All preserved source and data hashes were checked. The new report figures were visually inspected for labels, scales, pairing, and duplicate handling.

The scores describe development exploration. The reserved 111 test patients remain unused, and the small regularized differences do not establish a general advantage for either degree.
