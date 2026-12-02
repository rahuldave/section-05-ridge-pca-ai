# T2 learning rehearsal and reference comparison

The completed [principal-directions dialogue](../notebooks/section05_t2_directions_ai_02.ipynb) reaches the worked reference's main conclusion. Predictor variance alone does not determine predictive usefulness. PCR removes directions at a cutoff, while ridge gradually shrinks their coefficients. Their small prediction differences on these development folds do not establish a general winner.

The [HTML reading copy](../outputs/section05_t2_directions_ai_02.html) labels learner questions and tutor replies. It retains all 15 actual exchanges, small code attempts, later refactors, and the learner's conclusion. No student copy has been stripped from this notebook.

## What the learner checked

The learner began with the thin PC10 direction in the shared core. Removing it gave mixed fold changes and increased mean RMSE from 54.905 to 55.037. Keeping all ten PCs reproduced OLS predictions within 3.5e-13 outcome points. A full rotation changed the coordinates without removing information.

The first two PCs explain 55.5% of predictor variance, but their mean validation RMSE is 64.334. A development-sample diagnostic showed that PC4 associates more strongly with the outcome than PC2 does. The notebook separates that descriptive association from held-out prediction evidence.

The learner first tried component counts 1, 2, and 4, then refactored the pipeline to examine all ten counts. The curve favored seven components at RMSE 54.679. The next question identified that value as a selection score and led to nested validation. Scaling, PCA, and component selection were repeated within each appropriate training fold.

For a common full-development illustration, the learner checked the singular-value formula and projected fitted coefficients into the same PCA basis. Ridge's multipliers matched its fitted coefficients within 1.4e-13; PCR's hard cutoff matched within 3.1e-14. The final ridge multipliers are about 0.978 for PC1, 0.936 for PC2, 0.447 for PC9, and 0.080 for PC10. These values describe coefficient shrinkage, not the fraction of noise in a direction.

## Results and differences from reference 01

Both notebooks use the same patients, row order, ten predictors, saved outer folds, full-SVD PCA, and preprocessing order. Both use three shuffled inner folds with saved seed 109 and search component counts 1 through 10. They use different ridge grids.

| Model | Dialogue outer RMSE | Reference 01 outer RMSE |
|---|---:|---:|
| OLS | 54.905 | 54.905 |
| PCR | 54.719 | 54.719 |
| Ridge | 54.987 | 54.758 |

The dialogue uses 13 logarithmically spaced ridge candidates from 0.01 to 10,000. Reference 01 uses 12 candidates from 0.01 to 1,000. Those grids have different intermediate values, so they need not choose the same penalty. No outer-fold dialogue choice landed at a grid endpoint.

The full-development dialogue selects six PCs and ridge alpha 31.623. The reference also selects six PCs, but chooses ridge alpha 15.199. The outer dialogue fits select six to eight PCs. A controlled replay using the reference grid reproduces every reference ridge fold RMSE and R² within the saved tolerances. The implementation agrees when the recipe agrees.

The dialogue's paired RMSE changes average -0.186 for PCR minus OLS, +0.082 for ridge minus OLS, and -0.268 for PCR minus ridge. Each comparison has changes of both signs across the folds. The paired plot makes that variation visible and keeps the conclusion limited to this development exploration.

## What the prompts taught

The questions followed the observed outputs. Equal ten-PC and OLS scores prompted a rotation check. Poor performance with two PCs prompted an outcome-association diagnostic. The component-count curve prompted the question about selection bias before the learner built nested validation.

The question about passing the search or its best estimator clarified how to repeat selection within each outer fold. The question about sample PCA variance exposed the required factor of n minus one in the squared singular values. The final question checked whether strong PC10 shrinkage could be interpreted as evidence that PC10 was noise. The tutor correctly rejected that interpretation.

The learner also extended an answer rather than only copying it. After checking ridge in the common PCA basis, the learner used the same idea to verify PCR's hard truncation. The original small attempts remain beside the later reusable pipeline and checks.

The ridge-grid prompt left the candidate values open. The chosen grid was valid for exploration, but it produced different numbers from the first worked solution. A class that requires numerical replication should provide the grid. A class that permits exploration should ask students to record and justify it.

The tutor supplied bounded hints; the largest code hint contains five lines, below the saved ten-line ceiling. One reply ends with a stray character. It remains as received and did not enter code or conclusions. The [dialogue record](../prompts/t2-dialogue-02.json) preserves the actual questions, replies, and learner follow-through.

## Verified improvements carried into reference 02

The [revised worked reference](../notebooks/section05_t2_directions_reference_02.ipynb) retains the original recipe and numerical results. It adds the descriptive PC-outcome table, a full-basis prediction identity check, and direct coefficient checks for ridge and PCR. It also replaces the separate model-score dots with paired fold differences and labels the multiplier axis precisely. The original reference notebook and both original outputs remain unchanged.

## Execution and numerical checks

Both new notebooks replayed through nbconvert in the locked Python 3.13.3 environment. Each has the identical twenty-cell core source prefix and five embedded figures, including three investigation figures. Every code cell executed without an error or stderr output. All 15 tutor replies and their question links survived replay unchanged.

A separate NumPy SVD calculation used the preserved raw data, training-only means and standard deviations, and each selected fold setting. It reproduced all 15 OLS, PCR, and ridge outer-fold predictions within 3.2e-13 outcome points. Each standardized training matrix had rank ten. Fitted scaler and PCA row counts matched the relevant training folds.

The [JSON receipt](t2-comparison-02.json) records file hashes, recipes, numerical comparisons, and preservation checks. The new report figures were visually inspected for labels, scales, pairing, and the distinction between coefficient multipliers and predictor variance.

The folds informed this exploration, and their training sets overlap. These scores are development evidence. The reserved 111 test patients remain unused. Small differences here do not establish that one regularization method is generally better.
