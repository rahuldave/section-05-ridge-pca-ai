# T1 learner comparison

The completed learner notebook and the authored T1 reference reach the same main result. Full OLS has the lower observed mean held-out RMSE, while reduced OLS has more stable S1 coefficients. The final learner conclusion was saved before opening the worked reference for comparison.

## Numerical result

| Quantity | Full OLS | Reduced OLS |
| --- | ---: | ---: |
| S1 slope per development SD | −32.678 | 46.602 |
| S1 VIF | 61.581 | 8.470 |
| S1 bootstrap SD | 23.348 | 11.016 |
| S1 95% percentile interval | [−74.236, 16.275] | [28.356, 71.576] |
| Mean held-out RMSE | 54.905 | 55.586 |

The paired S1 slope change is 79.280, with interval [36.512, 120.303]. Reduced-minus-full RMSE averages +0.680804 points. Reduced wins two of five folds. Both notebooks provisionally choose full OLS under the lowest-observed-mean-RMSE rule. Neither treats the small gap as a decisive population ranking or the changed slope as a causal reversal.

The six S1/S2/S3 coefficient columns match the reference across all 3,000 paired draws, with maximum absolute difference zero. Independent NumPy fits in raw units, converted to fixed development-SD units, differ by at most 3.15e−12. VIFs and all five RMSE/R² pairs also pass independent checks. The reference's additional full-design geometry, heatmaps, and shared S1/S2 direction are supporting material that this learner did not recreate.

## Genuine workflow and starter

The native notebook has 16 actual Learning-mode exchanges through the ChatGPT subscription and GPT-6-Sol. The largest fenced code hint has six lines. The learner writes synthesis between turning points and retains the first code attempts. Three later helpers reproduce their earlier calculations before reuse. These cover overlap, coefficient-unit conversion, and paired fitting.

Retain the first four request/reply pairs through native cell `4b177c93-f64d-47a8-9937-b6e0c851e51c`. That cell contains the manual reduced S1 auxiliary calculation, at zero-based position 37. The opening demonstrates two small concept-to-code steps and a learner adaptation. It leaves refactoring, bootstrap uncertainty, figures, and held-out prediction for students. Cutting at the next prompt would retain the later overlap helper and table too.

The prompts successfully separated conditioning, precision, units, and prediction. The first paired draw exposed changing SD units before the repeated simulation. No tutor answer needed a mathematical correction. A TA can use the unprompted refactors and interim learner notes to show that asking questions also involves making and checking one's own choices.

## Suggested TA addition

Keep the learner's finite-simulation check as a separate teaching note. Continuing the same generator from 1,000 to 3,000 draws changes the full S1 upper endpoint from 14.491 to 16.275. The paired-change lower endpoint moves from 38.654 to 36.512. The largest endpoint movement shown is about 2.142 points, with no change to the reported sign or precision conclusions.

This checks sensitivity to simulation size. The two prefixes share draws, so they are not independent replications. It does not prove convergence, interval coverage, or freedom from bias. It supports rounding the reported endpoints and qualifies what extra simulations accomplished.

## Verification

The locked Python 3.13.3 replay preserves every core05 cell, native request/reply, learner cell, displayed text result, and all four PNGs. The three investigation figures were inspected. Original source and raw-data hashes remain unchanged. The 111 reserved patients are unused for fitting or scoring. Penalty comparisons remain with T7.


The [numerical comparison](t1-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t1-source-dialogue-01.json) preserves the full exchange.
