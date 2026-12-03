# T2. Which diabetes directions should we keep?

The learner and the worked reference both choose seven-component principal component regression (PCR) for prediction. PCR reduced mean outer-fold root mean squared error (RMSE) by 0.1145 progression points from ordinary least squares (OLS). It gained 1.5273 points in fold 2 and lost 0.7425 in fold 3. Five overlapping training sets give little evidence for a lasting advantage.

| Model | Choice on all 331 development patients | Mean outer RMSE |
|---|---|---:|
| PCR | First seven components | 54.7905 |
| OLS | All ten directions | 54.9050 |
| Ridge | Penalty 20.0395 | 55.1409 |

Both notebooks used the same patients, five outer folds and five shuffled inner folds with seed 0. They selected settings by mean inner-fold R², with 160 ridge penalties from 0.001 to 1,000 and one to ten PCR components. Each inner fit learned its own scale and, for PCR, its own directions. Both notebooks kept the 111 reserved patients out of model fitting, selection and scoring.

An independent calculation used singular value decomposition to predict each validation outcome. It reproduced all 160 ridge scores and ten PCR scores on the development tuning curves within 0.000000000001. The 15 outer RMSEs matched the learner's full-precision results within 0.0000000001 and the reference table to all four displayed decimals.

## What the learner added

The learner calculated how much each direction contributes to variation in the fitted OLS predictions. For a slope $b_j$ and score $t_j$, the contribution is $b_j^2\operatorname{Var}(t_j)$. The scores are orthogonal, so the contributions sum to the variance of the fitted predictions. The learner checked that identity in the notebook.

PC4 accounts for 9.703% of predictor variance and 27.898% of fitted OLS variance. PC10 has the largest absolute slope, 44.507, yet accounts for 0.521% of fitted OLS variance. These percentages describe fits on development patients.

The learner then tested the effect of adding components in held-out development folds. Mean R² rose from 0.35121 with three components to 0.48456 with four. Adding PC10 after nine components raised mean R² from 0.48839 to 0.49051, although seven components gave the highest score, 0.49516.

The worked reference explains why predictor spread alone cannot determine predictive value. Its tables give the selected component count and outer RMSE. A new reference revision could add the learner's fitted-variance calculation and PCR tuning curve to show students how to investigate this distinction. Keep the restored two-serum rotation, original-coordinate coefficient paths, full-bootstrap scatter and fitted-multiplier checks for the TA. PCR still uses measurements of all ten predictors at prediction time.

The learner also estimated OLS slope uncertainty in the original principal component coordinates. After fitting a new scaler in each bootstrap sample, the learner converted the slopes back to development units and projected onto the fixed directions.

Across 500 draws the slope standard deviations were 1.331 on PC1 and 31.945 on PC10. An independent replay of the reference's 3,000 draws gave 1.305 and 32.225. The first 500 draws reproduced the learner's estimates. The same replay reproduced the reference's S1/S2 coefficient correlation of −0.9601 and its sum and difference intervals.

The learner reports sample score variance with denominator 330. The reference divides the squared singular values by 331. Both recover the same squared singular values and the same ridge multipliers, 0.986 for PC1 and 0.121 for PC10. Reversing the displayed sign of the PC1 loading vector preserves its predictions.

## Where the student starter stops

Keep the first two tutor exchanges, both short code attempts and the learner's note after checking fitted variance. Stop at cell `2dd7e653-6217-479a-9388-790170757e50`. The first exchange turns the thin PC10 cloud into a question about serum measurements. The second asks how that direction enters fitted progression. Students can then derive and test a ridge multiplier, compare the fitted curves, and choose a model from held-out predictions.

The full notebook preserves seven questions and replies. In exchange five the tutor suggested RMSE for tuning. The learner wrote down the course's mean R² rule before executing the search. In the last exchange, the tutor distinguished the final scaler refit from the fits within the inner folds. The learner checked the first refit on its 264 training patients, then reproduced its held-out error with the five-fold helper.

The [numerical comparison](t2-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t2-source-dialogue-01.json) preserves the full exchange.
