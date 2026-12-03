# T3. Do lasso and elastic net keep the same serum measurements?

Elastic net kept both S1 and S2 in 2,694 of 3,000 patient resamples. Lasso kept both in 236. More frequent joint selection did little for prediction. Elastic net reduced mean outer-fold root mean squared error (RMSE) by 0.0211 progression points relative to lasso. Ordinary least squares (OLS) had the lowest mean error in both the learner and instructor notebooks.

| Model | Penalty on all 331 development patients | Nonzero slopes out of ten | Learner mean outer RMSE |
|---|---:|---:|---:|
| OLS | None | 10 | 54.9050 |
| Lasso | 0.79279 | 7 | 55.1093 |
| Elastic net | 0.12328 at mixing ratio 0.5 | 10 | 55.0882 |

Both penalized models improved on OLS in the first three folds. In fold 5, lasso added 2.3924 points of RMSE and elastic net added 1.9830. The learner chose OLS for prediction and lasso for a shorter list of measurements. The small differences across five overlapping training samples limit the prediction ranking. The instructor also compared ridge, which had a mean outer RMSE of 55.141.

## Which measurements survive together?

The instructor reports how often each slope survives in 200 matched resamples. The learner counted the four possible outcomes for S1 and S2 together, then extended the check to 3,000 draws. The counts answer whether the model substitutes one measurement for the other.

| Development resamples and model | S1 only | S2 only | Both | Neither |
|---|---:|---:|---:|---:|
| First 200, lasso | 130 | 32 | 22 | 16 |
| First 200, elastic net | 7 | 9 | 183 | 1 |
| All 3,000, lasso | 2,017 | 523 | 236 | 224 |
| All 3,000, elastic net | 161 | 143 | 2,694 | 2 |

Each refit used a fresh scaler, the same draw for both models, and that model's fixed development penalty. These percentages describe repeated samples at those penalties. They give no probability that a population coefficient is zero. Elastic net retained S2 in the full development fit, but its slope was −2.218. The full OLS fit gave S2 a slope of +20.152.

The patient measurements of S1 and S2 have correlation +0.902. Their OLS slopes have correlation −0.9601 across 3,000 patient resamples. The 95% bootstrap intervals span zero for both slopes, from −74.24 to 16.28 for S1 and from −19.31 to 52.39 for S2. The lasso keeps S1 and drops S2 at the chosen penalty. The instructor's side-by-side table makes the same distinction for all ten measurements.

For a new worked revision, add the four joint counts to the original 200-draw table. Include the larger learner counts as a second comparison if students need to see how the estimate changes with the number of draws. Keep the original OLS interval plot, worked lasso penalties, coefficient paths, ridge comparison and selection table.

## Data, tuning and numerical checks

Both notebooks used the same development patients, five saved outer folds, five shuffled inner folds with seed 0 and mean squared error for tuning lasso and elastic net. Both used the course's 120 lasso and 100 elastic-net candidate penalties and learned each scaler within its training fold. The 111 reserved patients did not contribute to tuning, fitting or scoring.

The learner chose a tighter solver tolerance of `1e-7`. The reference uses the library default of `1e-4`. The learner counted a slope as selected above `1e-6` in absolute value per original development standard deviation. Every nonzero slope cleared that cutoff in the learner's 3,000 draws. The reference counted exact nonzeros.

The numerical check rebuilt OLS with least squares and fitted each penalized candidate from centered and scaled training rows using coordinate descent. It replayed 3,000 learner draws, the instructor's original 200 selection draws, the development tuning curves and the nested comparisons at both solver tolerances. The two tolerances selected the same full-development penalties and gave the same joint counts in the first 200 draws. The largest change in any outer RMSE was 0.00058 progression points. The reference's printed mean RMSEs and all five elastic-net-minus-lasso differences matched the replay at its tolerance.

## Where the student starter stops

Keep the first two exchanges through the single resample in cell `f473a4c6-52f5-476f-b5e2-e60dcc194eeb`. The tutor first suggested counting lasso selections in response to a question about OLS slopes. The learner inspected the original slopes and asked how to compare their units across samples. That exchange shows students how to redirect a broadly relevant answer toward a specific calculation.

The starter stops with S1 at −59.57 and S2 at 38.12 in one resample. Students can turn their first fit into a loop and check that it reproduces the first result. The full notebook retains seven tutor exchanges, the 200-draw pilot and the change in interpretation after the larger run.

The [numerical comparison](t3-source-numerical-01.json) records the checks. The [prompt and reply record](../sol/t3-source-dialogue-01.json) preserves the full exchange.
