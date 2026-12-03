# T4. Do squares and products improve prediction?

Both notebooks choose ordinary least squares (OLS) on the ten original diabetes measurements. Its mean held-out root mean squared error (RMSE) was 54.905 progression points. Ridge was the best expanded model, at 55.004. Both analyses used the 331 development patients and the same five outer folds. The 111 reserved patients took no part in the comparison.

| Method | Mean validation R², ten terms | Mean validation R², 65 terms | Mean change in RMSE with expansion |
|---|---:|---:|---:|
| OLS | 0.4905 | 0.3044 | +9.227 |
| Ridge | 0.4905 | 0.4895 | +0.038 |
| Lasso | 0.4874 | 0.4884 | −0.054 |

Expanded OLS improved training R² on all five folds and lost validation R² on all five. The learner kept the first-fold attempt in cell `9c34425a-0d26-45e4-9566-f9fc4ed8a8ea`. The five-fold calculation checked that first result and reproduced the core's degree-one OLS scores. The learner's plot in cell `24da7463-2cab-436d-9fb8-41659f678c52` shows that the changes for ridge and lasso vary in sign.

The reference gives apparent RMSE after refitting on all 331 development patients. The learner gives mean training R² across the five outer training sets. Both give held-out scores from the same patients. Each search compared 12 penalty values on five shuffled inner folds with seed 0. Each inner fit standardized the expanded columns using its own training rows. Ridge selected the highest mean R² and lasso selected the lowest mean squared error.

An independent calculation reproduced all 30 learner fold R² values to the four displayed decimals and all 15 reference fold RMSE changes to three decimals. It also reproduced the learner's three unrounded mean changes in R² within 0.00000000001. The reference's score table and decision are in cells `source-branch-31` and `source-branch-32`.

## What the two sex coefficients mean

The reference reports 13 nonzero columns out of 65 in the development lasso at α = 0.6533. Two columns record the same quantity. The binary sex predictor equals its square for all 331 patients, leaving 64 independent directions after centering. The two standardized columns therefore have the same value for each patient. Their slopes can be summed to describe their joint contribution.

The learner put both fold 1 slopes on one copy and recomputed every held-out prediction in cell `305e36be-4dd1-44fb-b10b-e701b1643108`. The largest change was 1.42 × 10⁻¹⁴ progression points.

In the full-development fit the pooled slope was −18.80 and 12 distinct terms remained. The largest standardized slope belonged to BMI × blood pressure, at 31.26. Lasso also retained that product in all five outer training fits. Its selection describes the fitted model. The observed outcomes do not establish a causal interaction.

In a new reference revision, retain the original 13-column list beside a second display that combines the two sex coefficients. Include the held-out prediction check and label the resulting 12 terms. The two displays let students see why prediction can stay fixed while the coefficient labels change.

## The starter and the five-minute TA example

Keep the first two native question and reply pairs in the starter. The learner builds a five-column example from BMI and blood pressure, counts the ten-variable expansion, and checks its rank. The two code cells are `4caa3577-8650-4589-ab8d-2782740f7415` and `884fc2be-a2e4-46b8-b581-a15ef41e2736`. End after the learner's interpretation in cell `fc056a36-fdb2-4476-a1e4-07431fd147eb`. This leaves the predictive comparison for students to design.

Keep all six exchanges in the TA notebook. Start with patient 188, whose BMI times blood pressure gives 2,844.9. Show how the rank check led to the first fold, then show the paired validation plot. Finish by moving one sex slope onto the other and asking the class to predict the change in the fitted values. The learner's decision and its limits are in cell `c3290ea3-7aa0-47d9-8b64-73744c036a87`.

The [numerical comparison](t4-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t4-source-dialogue-01.json) preserves the full exchange.
