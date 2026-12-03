# Team investigations after the common core

The shared core leads to seven investigations. A section with six teams can choose six of them.
Each team studies one question, supports its explanation with computed evidence, and presents a bounded conclusion.
The restored worked notebooks keep cells from the corresponding sections of the original master. New checks have their own labels.
The earlier Learning-mode dialogues remain in the repository for review.

## What every student reads first

Everyone starts with the same 331 development patients, ten predictors, and five validation folds. The core fits ordinary least squares (OLS) and asks how to read its cholesterol slope. Total cholesterol has a positive marginal correlation with progression. Its fitted slope changes sign when we hold the other nine measurements fixed.

That observation gives the teams different questions to pursue. How much independent variation in cholesterol do we have? How much would the slope move in another sample? How well would the model predict progression for another patient? The bootstrap paragraph introduces resampling patients. The short PCA recap uses all ten predictors and the three plots requested after the PCA class.

| What the core supplies | Who uses it and what they do next |
|---|---|
| The diabetes measurements, their units, the split, and a standardized OLS fit | All seven teams use the same patients and model as their starting point. |
| A marginal correlation and a partial slope for total cholesterol (S1) | T1 changes the controls. T2 rotates the predictors. T3 asks which serum slopes survive a penalty. T5 tests one conditional slope. |
| A short explanation of how the other predictors can account for variation in S1 | T1 works through variance inflation factors (VIFs) and compares full and reduced designs. T2 connects predictor overlap to thin directions. T5 compares shuffling outcomes, which keeps predictor overlap fixed, with shuffling S1, which changes that overlap. |
| Patient resampling and refitting | T1 pairs fits on the same resample. T2 examines the coefficient cloud. T3 counts selections. T5 compares sampling uncertainty with a null distribution. T6 saves predictions at a fixed input. |
| PCA scores on all ten development predictors | T2 inspects loadings from the singular value decomposition (SVD), derives ridge shrinkage, and compares principal component regression (PCR) with ridge. The other groups can read the shared diagram without fitting either model. |
| OLS errors on the five saved validation folds | T1 through T4 and T7 compare prediction rules on matched folds. T6 uses the first fold to check individual intervals. T5 uses development patients for inference. |

The full VIF calculation belongs with T1. The ridge derivation and coefficient paths belong with T2, and the lasso path and exact zeros belong with T3. T4 uses both penalties on expanded features. T7 compares the penalties across the original full and reduced designs. The longer bootstrap exercises now sit next to the statistic each team measures.

Run the [shared notebook](outputs/section05_common_core_05.ipynb) before choosing a question below. Every runnable worked notebook begins with the same cells. The reading site shows that shared material once.

## Give the teams comparable work

Allow the same preparation window for every team.
A starting planning estimate is about two hours of team work after reading the core, with AI assistance.
Rehearsal with students should determine the actual workload.

Each investigation has one central question, two planned comparisons, and one check that could weaken its conclusion.
Choose the plots and calculations that answer the question. Show the comparison and explain what would change the conclusion.
Put supporting calculations in an appendix when needed.
The same presentation allowance applies to every topic.

For a team of three, rotate responsibility for coding, explaining, and checking.
A fourth member can coordinate the presentation and reproduction record.
Every student should be able to explain the opening question, the result that changed the analysis, and what they would do with the finding. End the slides with the concepts the team learned.
AI-generated code and prose become evidence only after students check them against executed outputs.

## The seven team questions

| ID | Central question | Two comparisons | Check that could weaken the conclusion |
|---|---|---|---|
| T1. Changing the conditioning set | Why can a cholesterol coefficient change sign when other serum variables are removed? | Full versus S4/S5/S6-reduced OLS on identical development patients; their bootstrap coefficient spreads and VIFs. | Compare prediction error as well as coefficients. A sign change does not establish a biological reversal or a better predictive model. |
| T2. Directions, PCA, and ridge | Should we keep the directions with the greatest predictor variance, or shrink all directions? | Principal-component regression versus ridge on the diabetes predictors; their directional keep/drop and shrinkage multipliers on the actual diabetes matrix. | High predictor variance may carry little outcome information. Scaling and PCA must be fitted inside each training fold. |
| T3. Sparse selection and elastic net | Does selecting a variable mean the model consistently needs that particular variable? | Fit lasso and elastic net on all ten predictors. Count how often each keeps S1 and S2 on the same patient resamples. | Check whether keeping a predictor more often improves held-out prediction. |
| T4. More features and regularization | When do squares and interactions help prediction, and when do they fit noise? | Ten original columns versus the 65-column degree-two expansion; OLS versus ridge and lasso on that shared expansion. | Compare training and validation performance and inspect duplicate expanded columns. A better training fit is insufficient evidence of improvement. |
| T5. Uncertainty and conditional hypotheses | What does evidence about one conditional coefficient mean? | An S1 bootstrap interval versus a global target-shuffle reference; the global target-shuffle null versus a conditional OLS t calculation on the same patients. | State the different null hypotheses and the conditional t calculation's linear, Gaussian, common-variance assumptions. |
| T6. Intervals for means and individuals | Why can the expected outcome be estimated more precisely than one patient's actual outcome? | Bootstrap intervals for a fitted mean versus intervals that also include residual variation; their widths and individual-outcome inclusion on one held-out development fold. | Actual outcomes assess prediction-interval coverage, but do not reveal coverage for the unknown mean response. |
| T7. Penalties and the conditioning set | Does removing the same three controls change what ridge shrinks and what lasso selects? | Full versus reduced weakest-direction shrinkage and serum selection; OLS, ridge and lasso on matched validation folds. | The weakest direction can change when the design changes. Compare the directions as well as their shrinkage factors. |

## Keep the topics distinct and bounded

### T1. Changing the conditioning set

Use the full model and the reduced serum block already present in the source material.
Keep S1/S2/S3 and remove S4/S5/S6, with the remaining predictors unchanged.
Use identical patients, bootstrap indices, and scaling conventions in the paired fits.
The main explanation concerns the meaning of a partial slope and how its uncertainty changes.
Leave the principal-component and sparse-selection experiments to T2 and T3.

The figures can show paired coefficient intervals and VIF changes.
The table should include matched validation prediction error so that coefficient interpretation and prediction remain separate.
The source basis is the reduced-serum appendix and the companion's full/reduced comparison.

### T2. Directions, PCA, and ridge

Use the original ten predictors, without polynomial expansion.
Principal-component regression keeps a chosen number of directions, while ridge applies continuous shrinkage to all directions.
Choose settings using development data with preprocessing inside the fitted pipeline.
Use the actual full-matrix PCA spectrum and the development tuning curve to examine how retaining directions affects prediction.

The figures can show the direction geometry and the resulting prediction comparisons.
The table should compare the selected settings and validation error.
The source basis is the S1/S2 rotation, the full SVD discussion, and the ridge shrinkage derivation.
Principal-component regression is the small addition to the existing material.

### T3. Sparse selection and elastic net

Use the original ten predictors and focus interpretation on the correlated serum block.
Choose one penalty for each method using development data, then hold those selected penalties fixed across matched bootstrap resamples.
Label the resulting selection frequencies as conditional on those penalty choices.
Use one fixed elastic-net mixing ratio, such as 0.5, to keep the comparison bounded.

The figures can show selection frequencies and the original lasso coefficient paths.
The table should compare sparsity and prediction performance.
Keep fixed-penalty stability separate from the nested prediction comparison.
The source basis is the lasso discussion and the elastic-net appendix, with repeated selection added.

### T4. More features and regularization

Use degree one and degree two only, with the same patients and folds.
The degree-two expansion contains 65 columns without an intercept column.
Compare the same three estimators on the expansion, with scaling after feature creation.
Keep penalty grids compact and assess tuned estimators using an outer validation loop.

The figures can show training versus validation error and the effect of regularization.
The table should compare the original and expanded designs across the three methods.
The binary sex column duplicates its square in the expansion, so inspect column count and representation limits.
The source basis is the wider-design appendix.

### T5. Uncertainty and conditional hypotheses

Study S1 only, so the project does not become a multiple-testing exercise.
Explain that a coefficient bootstrap, a global permutation null, and a conditional coefficient null answer different questions.
Target shuffling preserves the predictor matrix but removes all predictor-outcome association under its null.
The second shuffle reassigns S1 across patients. Measure how much of its variation the other predictors explain before and after that shuffle. Decide whether either shuffle tests a zero S1 slope with the other regression slopes free.

For the conditional comparison, use the full-model OLS t statistic on the same development patients.
Derive the standard error and degrees of freedom under the linear, Gaussian, common-variance working model.
Keep this conditional null separate from globally exchangeable outcomes.
No synthetic dataset or additional patient example is introduced.

The figures can show coefficient resampling and the contrasting null behavior.
The table should state each null, its assumptions, and the observed result.
The source basis is the bootstrap and permutation appendix, with the source's null interpretation corrected.

### T6. Intervals for means and individuals

Use one fixed input for the diabetes illustration and keep the fitting recipe fixed across bootstrap resamples.
Add residual variation only when constructing an interval for an individual's outcome.
Develop and check the interval methods on development rows while leaving the reserved test set untouched.
Use the first saved development fold for interval evaluation and its training rows for fitting.

The figures compare bootstrap mean distributions, residual-augmented predictions, and held-out outcome inclusion.
Only prediction-interval inclusion estimates individual-outcome coverage.
The table should distinguish the target of each interval and report coverage as well as width.
Explain that pooled residual resampling does not automatically give valid conditional prediction coverage.
The source basis is the prediction-interval appendix, with held-out development checks added.
Keep optional extensions outside the shared workload and presentation requirement.

### T7. Penalties and the conditioning set

The second half of Appendix 1 asks how ridge and lasso behave after removing three serum controls. Begin with the full and reduced designs supplied by the core. Refit both methods on the same development patients. Identify the weakest direction in each design and calculate the fraction ridge retains there. Inspect which serum slopes lasso sets to zero.

Compare both designs with OLS on the saved folds. Report a recommendation for prediction and explain whether it tells you which serum predictors a scientific comparison should hold fixed. The T7 notebook runs directly after the core, so another team can work on T1 at the same time.

## How section day works

The proposed section has six teams of three or four students, giving 18 to 24 students per TA-led section.
One section day per week lets that set of teams present its investigations.
Replicating the format across five to ten staffed sections covers about 90 to 240 students.
These counts describe capacity under the proposed group sizes, rather than a measured teaching workload.

A 60-minute starting schedule gives eight minutes to the shared opening, seven minutes to each team, and ten minutes to synthesis.
Each team's seven minutes comprise five minutes of presentation and two minutes of questions.
Open with the team's question, then use the four shared slides. Keep the whole talk within 20 slides. Close with what the evidence supports and the concepts behind that decision.

After the presentations, the TA checks the notebooks and gathers them for a notebook wiki.
Retain the shared core once, identify sections by topic and team, and preserve the link between each claim and its code or figure.
The notebook-combination code is a later task.

## How instructors prepare the exercise

1. Extract the shared reading and write one worked excursion for each team question. The TA uses the worked excursion to judge the scope of a team's investigation.
2. Rehearse each investigation as a student in a fresh notebook. Ask small questions in nbinlineai Learning mode, run the code, and write what each result suggests trying next.
3. Compare that completed rehearsal with the worked excursion. Explain differences in the calculations or conclusions. If the learner found a better check, save a corrected TA reference and keep the first edition.
4. Give students a starter containing a few opening exchanges and the small attempts between them. Keep the full rehearsal as a teaching example. The TA can use five minutes to present the full T4 questioning sequence.

## What students do

Open your team's **Student starter** from the [notebook collection](https://rahuldave.com/section-05-ridge-pca-ai/). Run the common core and the example code. Continue below the opening exchanges with your own questions, code, checks, and notes. You can pursue a different line of inquiry if it answers the assigned question.

Build your htmpres presentation from the evidence your team produced. State what you investigated, show which result changed your thinking, and close with the decision and the concepts behind it. The TA collects the notebooks after section day.
