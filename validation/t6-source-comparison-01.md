# T6. How much uncertainty belongs to one patient?

For patient 330, both notebooks give a fitted progression of 172.30 and a 95% bootstrap interval from 150.58 to 193.79 for the mean. The patient's observed outcome was 244. To give a range for that outcome, both notebooks add a sampled training residual to each bootstrap prediction.

| Result | Worked reference | Learner |
|---|---:|---:|
| Patient 330, individual interval | 63.53–277.81 | 57.46–272.35 |
| Observed outcomes inside individual intervals | 65 of 67 | 64 of 67 |
| Mean individual interval width | 214.83 | 204.67 |
| Median individual interval width | 214.24 | 203.86 |

Both analyses fit OLS on the 264 training patients in the first saved fold. Both resample those patient rows 1,000 times with seeds 0 through 999. They keep each held-out patient's measurements fixed and draw errors from the residuals of the original training fit. The 111 reserved patients play no part.

## Why the counts differ

The reference draws one training residual per bootstrap fit and adds it to all 67 patients. The learner asks the tutor how to draw one residual per patient per fit. Both start the random generator at seed 0. In either procedure, a single patient's simulated error follows the same empirical distribution. The two procedures assign different draws to each patient, so 1,000 replicates give different percentile estimates.

An independent replay with NumPy least squares recovered both sets of endpoints and both counts. Both procedures missed rows 236 and 387. Only row 363 changed inclusion. Its observed progression was 58. With a separate draw for each patient, the lower endpoint was 58.20.

The learner checked that close miss against the first 500 draws. Row 363's lower endpoint then moved to 63.10. The same three patients fell outside either way. A TA can use this example to show how much a simulated endpoint can move near an observed value.

In a new reference revision, put the two draw procedures beside each other and reuse the existing bootstrap fits. Show the focal endpoints and the one patient whose inclusion changes. The shared perturbation makes the simulated errors move together across patients. Independent future patients require a separate error draw for each simulated outcome under the pooled-error model. These pointwise intervals cannot describe simultaneous coverage of all patients.

## What the observed outcomes can check

Nineteen of 67 outcomes fall within the fitted-mean intervals. There is no observed conditional mean to check at each patient's measurements. The individual intervals have an observable target, and both counts describe one validation fold.

Both notebooks found residual standard deviations of 32.66, 57.38, 59.77 and 59.36 points across four equally sized groups of training patients ordered by fitted progression. This pattern raises a question about applying one residual distribution to everyone. Neither fold count establishes 95% coverage at a particular patient profile.

## Where to stop the starter

Keep two native tutor exchanges. Cell `68d634e0-954a-4607-b098-c80800b95f4d` selects row 330 with its two-dimensional shape intact. Cell `20d41ebe-3607-49c0-9912-78ce45d3780a` fits one bootstrap sample. End after cell `d114a230-99c4-4009-9468-004ea137d6ee`, where the learner explains why the prediction moved to 161.44.

The full notebook keeps five tutor exchanges. The learner first wrote a five-fit loop for the focal patient, then generalized it to all 67 patients. The first column of the new array reproduced all five pilot values. The learner chose the percentile calculation, checked the residual spread and interpreted the observed outcomes. Cell `9a0dcb9f-5d28-4f3f-8f8d-1bfe36f7d41f` gives the final recommendation.

The [numerical comparison](t6-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t6-source-dialogue-01.json) preserves the full exchange.
