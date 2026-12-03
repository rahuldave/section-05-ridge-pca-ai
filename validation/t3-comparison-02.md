# T3 learning rehearsal and reference comparison

The completed [selection-stability dialogue](../notebooks/section05_t3_selection_ai_02.ipynb) separates which variables survive, how their coefficients move, and how well the tuned method predicts. Frequent selection does not imply a stable coefficient or establish a nonzero population coefficient. Elastic net gives no consistent improvement across all three measures in this exploration.

The [HTML reading copy](../outputs/section05_t3_selection_ai_02.html) labels learner questions and tutor replies. It preserves all 18 actual exchanges, small attempts, later refactors, and the learner's conclusion. No student excerpt has been stripped from the notebook.

## What the learner checked

The first lasso fit used alpha 1. It retained S1 and zeroed S2, whose predictor correlation with S1 is 0.902. Development tuning then chose a much weaker penalty, alpha 0.0562, and retained all ten variables. The learner kept that result rather than forcing a sparse fit.

The first patient bootstrap exposed a change in scaler units. The learner converted every fitted slope to raw units, then multiplied by the original development standard deviation. The repeated fits still used their own resampled scalers. Both methods used the same 200 patient draws, with their separately selected penalties held fixed.

At those penalties, lasso retained S1 and S2 in 95% and 89% of draws. Elastic net retained them in 100% and 99.5%. The mean counts of retained coefficients were 9.74 and 9.99. These frequencies describe the specified fitting and resampling recipe; they are not probabilities that population coefficients are nonzero.

Lasso's S1 and S2 coefficient SDs were 18.78 and 14.67 points per original development SD. Their correlation was -0.943. The sum had SD 6.96, while the difference had SD 32.98. The sum describes increasing both predictors by one original SD, with the other predictors fixed. Opposite changes require their difference. Neither contrast describes a causal intervention.

Elastic net slightly reduced the individual coefficient spreads, but slightly increased the spread of their sum. Median bootstrap prediction SDs on the same ordered development inputs were almost equal at 8.42 and 8.45 points. The notebook labels these as descriptive sensitivity measures because the bootstrap fits often trained on those patients. Held-out prediction accuracy comes from a separate nested comparison.

## Results and differences from reference 01

Both recipes use the same ten predictors, ordered development patients, saved outer folds, matched bootstrap draws, and elastic-net mixing ratio of 0.5. They differ in their inner validation folds and alpha grids.

| Method | Dialogue outer RMSE | Reference 01 outer RMSE | Dialogue fixed alpha | Reference fixed alpha |
|---|---:|---:|---:|---:|
| OLS | 54.905 | 54.905 | Not applicable | Not applicable |
| Lasso | 55.083 | 54.791 | 0.0562 | 1.5199 |
| Elastic net | 55.113 | 54.870 | 0.00316 | 0.2310 |

The dialogue uses five shuffled inner folds with seed 0, matching the saved fold-generation policy. Its lasso grid has 13 logarithmically spaced values from 0.01 to 10. Its final elastic-net grid has 21 values from 0.0001 to 10. The same splitter applied to all development patients reproduces the saved folds used for the fixed-penalty selection step.

Reference 01 uses three shuffled inner folds with saved simulation seed 109. Both reference grids have 12 logarithmically spaced values from 0.01 to 10. Both recipes use cyclic coordinate updates, tolerance 1e-4, and a 100,000-iteration limit. Their selected penalties need not agree.

The stronger reference penalties produce substantially sparser bootstrap fits. Reference lasso retains S1/S2 in 59%/31.5% of draws; reference elastic net retains them in 91%/94.5%. The reference coefficient-sum SDs are 3.82 and 3.69. The difference from the dialogue is another reason to state which penalties selection frequencies condition on.

A controlled replay using the reference folds and grids reproduces every reference outer RMSE and R², both full-development selected penalties, and all 200 bootstrap coefficient vectors for each method within the saved tolerances. The two zero thresholds, 1e-8 and 1e-10, classify every captured coefficient identically in both recipes. The numerical differences come from the search choices.

The dialogue's paired accuracy differences have mixed signs. Mean lasso-minus-OLS RMSE is +0.178, elastic-net-minus-OLS is +0.208, and elastic-net-minus-lasso is +0.030. These small differences on overlapping development folds do not establish a general winner.

## What the prompts taught

The small questions followed actual outputs. All ten coefficients surviving the selected lasso penalty prompted a check of what a bootstrap could still reveal. The changing scaler prompted the fixed-unit conversion before the repeated fits. The coefficient correlation prompted a precise interpretation of the sum and a comparison with the difference.

The first elastic-net search selected its lower grid endpoint, 0.01. The next question led to a wider grid before the penalty was frozen. The expanded minimum is interior, but the scores at alpha 0.00316 and 0.00562 differ by only about 0.00001 RMSE. The notebook reports that flatness and does not treat the minimum as a uniquely correct penalty.

The accuracy question separated the tuning minima from held-out performance. The question about inner indices prevented reuse of the 331-row saved positions within smaller training subsets. Later questions clarified that a mixing ratio does not specify the fraction of zeros and that selection frequencies are not posterior probabilities.

The original search prompt left the validation recipe open. A class that requires numerical replication should give the inner split policy and alpha grids. A class that permits exploration should ask students to record those choices and explain which conclusions depend on them. The flat minimum also limits how much meaning to attach to a precise selected alpha under the configured solver tolerance.

The tutor gave bounded implementation hints. The largest code hint contains five lines, below the saved ten-line ceiling. The [dialogue record](../prompts/t3-dialogue-02.json) preserves the actual requests, replies, and learner follow-through.

## Verified improvements in reference 02

The [revised worked reference](../notebooks/section05_t3_selection_reference_02.ipynb) retains the original recipe, scores, selected penalties, and bootstrap coefficients. It adds the explicit elastic-net objective and the meaning of the fixed-SD sum and difference. It reports descriptive prediction sensitivity separately from accuracy.

The accuracy plot now shows paired differences and includes the shared OLS baseline. The joint-allocation plot uses separate panels on identical scales and marks each method's mean coefficient sum. The original reference notebook and both original outputs remain unchanged.

## Execution and numerical checks

Both new notebooks replayed through nbconvert in the locked Python 3.13.3 environment. Each has the identical twenty-cell core source prefix and five embedded figures, including three investigation figures. Every code cell executed without an error or stderr output. Captured solver-warning counts were zero. All 18 actual replies and their question links survived unchanged.

Independent calculations reconstructed the outer and bootstrap predictions from raw predictors and fitted parameters. The largest difference was 7.4e-13 outcome points. Conversion to fixed coefficient units agreed within 8.6e-14. Training scaler means, standard deviations, and row counts matched the relevant patient samples.

Independent primal and dual calculations checked 412 penalized fits. The checks covered the two selected full-development fits, ten outer fits, and 400 bootstrap fits. Recomputed dual gaps agreed with the solver's reports within 2.6e-9. Every selected fit met its configured dual-gap stopping bound and stopped before the iteration limit. These checks establish agreement within the configured numerical tolerance, rather than exact mathematical optimization.

The [JSON receipt](t3-comparison-02.json) records file hashes, recipes, controlled comparisons, and numerical checks. All original source and data hashes passed. The six new investigation figures were visually inspected for labels, identical coefficient scales, pairing, and the distinction between selection frequency and population claims.

The folds informed this development exploration. Fixed-penalty bootstraps omit uncertainty from reselecting penalties, and 200 draws give finite Monte Carlo precision. The reserved 111 test patients remain unused.
