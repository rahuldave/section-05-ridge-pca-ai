# T7. Which serum controls would we keep for prediction?

Both notebooks carry ordinary least squares (OLS) with all ten measurements forward. Its mean held-out root mean squared error (RMSE) was 54.905 progression points. Lasso on the same ten measurements came second at 55.109. All six procedures used the same five outer folds from the 331 development patients. The final 111 patients remain available for a later assessment.

| Method | Full design mean RMSE | Reduced design mean RMSE |
|---|---:|---:|
| OLS | 54.905 | 55.586 |
| Ridge | 55.141 | 55.602 |
| Lasso | 55.109 | 55.573 |

The learner's fold plot uses full OLS as its baseline. Full lasso improved on OLS in three folds. Its mean advantage on the first four was 0.343 points. In the fifth fold its error was 2.392 points higher. Combining all five leaves lasso 0.204 points behind. Each fold uses overlapping training data, so these results leave uncertainty about a future ranking.

## How the learner separated two changes

The worked excursion compared a full model with a reduced one that drops S4, S5 and S6. Cross-validation selected a different penalty in each design. The learner asked what would happen if only one of those ingredients changed. Each row of the ridge table uses one design's weakest principal component (PC).

| Direction | Fraction of its OLS slope retained at full alpha 20.039 | Fraction retained at reduced alpha 1.478 |
|---|---:|---:|
| Full PC10 | 0.121 | 0.651 |
| Reduced PC7 | 0.496 | 0.930 |

At the same full penalty, changing the design raises the fraction retained from 0.121 to 0.496. The new PC has different loadings and a larger sum of squared scores. Changing only the penalty gives 0.651 on the original PC10. Comparing the two tuned models at once gives the larger change to 0.930. How much of that increase to assign to each ingredient depends on which one is changed first.

The learner then checked the S2 slope in the four corresponding lasso fits. Full lasso at its own penalty set S2 exactly to zero. Lowering only its penalty gave +4.806 progression points per development SD of S2. Keeping the full penalty while dropping the controls gave −29.877. Changing both gave −40.370. These conditional slopes answer different questions about the shared patients.

The original appendix gives both tuned fits. The corrected reference adds these two crossed comparisons, with checks that the diagonal entries reproduce the published fits. Each off-diagonal fit uses a prescribed penalty to explain coefficient behavior. Its value does not establish which prediction procedure to use.

## Numerical and prompting checks

An independent calculation started with the raw patient rows, scaled each inner training fold and fitted ridge by singular value decomposition. It reproduced the learner's 30 held-out RMSE values to three decimals. It also reproduced the reference's six mean RMSE values, six mean R² values and 15 paired full-versus-reduced errors to four decimals. The search grids and fold order agree. The learner used a cap of 20,000 lasso iterations and the reference used 50,000.

The learner used the sample variance of PC scores, which divides by 330. The reference divided the same score sum of squares by 331. Converting each variance back to its own sum of squares gives identical ridge multipliers. The learner's refactored search also reproduces the full ridge validation curve from its first fit.

Keep the first two prompt and reply pairs and the cells through `92e3e03a-3d4c-4457-94f7-1ca8699b1a0a` in the starter. Students see the loadings and a fixed-penalty calculation, then decide how to tune and compare the models. The full rehearsal keeps all seven exchanges. Cell `8e35e077-13e1-46ef-9961-b26d1dfbd3c2` shows the ridge comparison. Cell `8ab13f17-697b-4d66-b904-8a9c4c290e46` shows the learner adapting the idea to lasso.

The [numerical comparison](t7-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t7-source-dialogue-01.json) preserves the full exchange.
