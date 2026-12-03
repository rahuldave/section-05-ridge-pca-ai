# T5. Does progression vary with total cholesterol after adjustment?

The learner and TA fit the same ten predictors on the 331 development patients. The adjusted total cholesterol (S1) slope was −32.68 progression points per development standard deviation (SD) of S1. Its 95% t interval ran from −78.87 to +13.51 points. Under the linear model, the data give insufficient evidence for a nonzero conditional slope at the 5% level.

| Calculation | What varies | Result for S1 |
|---|---|---|
| Patient bootstrap | Draw independent patient rows with replacement, keeping each outcome with its measurements. Refit all ten slopes. | Median −30.73. The 95% percentile interval is [−74.24, +16.28]. |
| Outcome shuffle | Under global exchangeability, reassign the outcomes across the fixed predictor matrix. | 321 of 1,000 slopes reached the observed magnitude. Plus-one tail fraction 0.32168. |
| S1 shuffle | Reassign S1 across patients while the controls and outcomes keep their pairing. This changes the predictor relationships. | 0 of 1,000 slopes reached the observed magnitude. Plus-one tail fraction 0.000999. |
| Conditional OLS test | Hold the observed design fixed. Test a zero S1 slope with the nine other slopes free. | Standard error 23.48. Two-sided t(320) = −1.392, p = 0.16494. |

## Why the narrow shuffle distribution gives a different answer

The learner measured what each shuffle changed. In the outcome demonstration, the correlation between BMI and progression shifted from 0.588 to −0.013. BMI can still predict progression when the conditional S1 slope is zero.

Regressing S1 on the other nine predictors left 1.62% of its variance. That fraction rose to 96.65% in the first S1 shuffle. Across 1,000 S1 shuffles, the slope SD was only 3.01 points. The original design offers far less independent variation in S1. Treating the small shuffle tail as a conditional p-value would answer the wrong question. The learner's histograms use a shared horizontal scale in cell `b5bd05fb-b62d-4f58-af67-d69f7b8b83ac`.

The learner derived the conditional standard error from S1 residuals and the noise estimate in the full outcome model. The TA used the diagonal of the OLS covariance matrix. Both methods assume a linear conditional mean, independent Gaussian errors and common variance for the exact t test. Dropping S1 from the full fit increased the residual sum of squares by 5,739.88. Both notebooks recovered the same squared t statistic, F(1, 320) = 1.937.

## What the paired replay found

All 3,000 patient draws and both sets of 1,000 shuffled slopes agreed between the notebooks within 0.000000000002 points. The reference used a population SD for each simulated collection. The learner used a sample SD. For outcome shuffles these conventions give 33.0707 and 33.0873 points on the same draws. The two reference tails report counts of extreme draws. The learner also showed the plus-one fraction for the S1 shuffle.

One instruction in the TA exercise asked students to save each standardized bootstrap slope straight from its fit. Each draw then uses a different S1 unit. The worked loop divides by the draw SD and multiplies by the development SD. The learner fitted the raw slope first and multiplied by that same development SD. The first draw gives −58.61 points per draw SD and −59.57 points per development SD.

Following the printed exercise on the same draws gives [−74.40, +16.39], compared with [−74.24, +16.28] in fixed units. The largest difference for an individual draw was 9.75 points. Both intervals include zero. The corrected TA reference makes the exercise match its worked calculation and shows what each shuffle changes. The conditional t test and its conclusion carry over.

## Where the starter stops

Keep the first two native exchanges. The learner first checked the units of the original S1 slope. A single paired resample then drew 331 rows from 209 distinct patients and gave a slope of −59.57. End after the learner's interpretation in cell `1086db3a-bd43-4496-b333-2f50344f3c5d`. Students can use that first draw to check a loop of their own.

The full notebook keeps all six exchanges. Cell `920a88c9-fb57-4d94-819b-a4f840cf8ae8` checks a reusable slope function against the two earlier fits before applying it to the remaining draws. The student then used the tutor's hint about residual S1 variation to decide which null makes sense. The partial regression plot in cell `b3e4f93a-953a-4f37-ae68-bbae175a44ed` shows the limited range of independent cholesterol differences among the observed patients.

The [numerical comparison](t5-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t5-source-dialogue-01.json) preserves the full exchange.
