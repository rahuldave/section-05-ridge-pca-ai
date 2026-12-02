# T1 student rehearsal and worked references

The student-role notebook and the original worked reference agree on all 200 paired bootstrap draws, the S1/S2/S3 slope estimates and interval endpoints, the VIFs, and both models' RMSE and R² on all five folds. The corrected reference reproduces those results and adds two checks from the dialogue. The [numerical receipt](t1-comparison-02.json) records the values and file hashes.

| Comparison | Full | Reduced |
|---|---:|---:|
| S1 slope, points per original development SD | −32.68 | 46.60 |
| S1 bootstrap percentile interval | [−72.25, 8.35] | [29.43, 65.80] |
| S1 VIF | 61.58 | 8.47 |
| Mean validation RMSE | 54.905 | 55.586 |

The original figures show the coefficient intervals, VIFs, and model scores by fold. The rehearsal and corrected reference plot the paired RMSE differences instead of placing each model's fold scores in separate groups. Two folds favor the reduced fit. They also report a 95% bootstrap percentile interval of 41.30 to 115.65 for the difference in S1 slopes, calculated within each shared draw.

## What the prompts did

- Asking why the signs differ led to a concrete calculation on the existing patients. The first code request named just one operation, isolating the part of S1 left after fitting the other predictors. Its output supplied the next question.
- Trying one bootstrap draw exposed the change in scaler units. Quoting the two observed standard deviations made the next prompt precise. The code then checked that a reusable function reproduced the hand-calculated slopes before repeating the fit.
- The question about "three columns of bootstrap slopes" was ambiguous. The tutor used the table with two S1 slopes and their difference. A better question would name `boot_full`, `boot_reduced`, and the three predictor columns.
- The plot hint used an invalid pandas selection for the table. The learner used `xs` for the model rows and plotted the interval endpoints directly. Keeping the proposal and correction shows how to check a plausible snippet.
- The tutor suggested comparing the paired S1 differences and contrasting the models fold by fold. The learner added the dependence question about overlapping training sets. The corrected reference carries both paired comparisons forward and treats the fold differences descriptively.

The HTML copy labels learner questions and actual tutor replies. The notebook retains the original cell sources and reply metadata. A clean nbconvert pass reran the Python cells and produced all five figures in each notebook.
