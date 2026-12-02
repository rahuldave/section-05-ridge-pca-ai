# Proposed team investigations after the common core

The proposed design gives six teams a shared core and six distinct investigations.
Each team studies one question, supports its explanation with computed evidence, and presents a bounded conclusion.
The topics below are proposals for selection. Their notebooks, AI questions, solutions, and presentations have not been written.

## What every student reads first

The common core is `notebooks/section05_common_core_02.ipynb`.
It explains the data, conditional coefficients, scaling, collinearity, regularization, validation, and different sources of uncertainty.
It fits one OLS baseline and checks preprocessing within every validation fold.
The common PCA recap uses the actual full ten-predictor diabetes matrix and assumes the earlier PCA class.
T2 develops the method comparison beyond that recap.
It leaves the longer experiments to the teams.

The executed copy and HTML reading copy are in `outputs/`.
All later team notebooks should begin with the same core cells, in the same order.
The core source hash in its build receipt will identify that shared version.
The future notebook-wiki builder can use that identity to retain the core once and combine the team contributions after it.

## Give the teams comparable work

Allow the same preparation window for every team.
A starting planning estimate is about two hours of team work after reading the core, with AI assistance.
Rehearsal with students should determine the actual workload.

Each investigation has one central question, two planned comparisons, and one check that could weaken its conclusion.
Keep the main report to two figures, one compact results table, and about 500 to 700 words of explanation.
Put supporting calculations in an appendix when needed.
The same presentation allowance applies to every topic.

For a team of three, rotate responsibility for coding, explaining, and checking.
A fourth member can coordinate the presentation and reproduction record.
Every student should be able to explain the central result and at least one limitation.
AI-generated code and prose become evidence only after students check them against executed outputs.

## The six proposed directions

| ID | Central question | Two comparisons | Check that could weaken the conclusion |
|---|---|---|---|
| T1. Changing the conditioning set | Why can a cholesterol coefficient change sign when other serum variables are removed? | Full versus S4/S5/S6-reduced OLS on identical development patients; their bootstrap coefficient spreads and VIFs. | Compare prediction error as well as coefficients. A sign change does not establish a biological reversal or a better predictive model. |
| T2. Directions, PCA, and ridge | Should we keep the directions with the greatest predictor variance, or shrink all directions? | Principal-component regression versus ridge on the diabetes predictors; the same approaches on a small simulated example whose outcome depends on a thin direction. | High predictor variance may carry little outcome information. Scaling and PCA must be fitted inside each training fold. |
| T3. Sparse selection and elastic net | Does selecting a variable mean the model consistently needs that particular variable? | Lasso versus elastic net on the serum block; selection frequencies and joint predictions across matched bootstrap resamples. | Add a near-duplicate predictor as a small controlled check. Individual selection may change while the shared predictive information remains similar. |
| T4. More features and regularization | When do squares and interactions help prediction, and when do they fit noise? | Ten original columns versus the 65-column degree-two expansion; OLS versus ridge and lasso on that shared expansion. | Compare training and validation performance, with a small noise-feature control. A better training fit is insufficient evidence of improvement. |
| T5. Uncertainty and conditional hypotheses | What does evidence about one conditional coefficient mean? | An S1 bootstrap interval versus a global target-shuffle reference; global shuffling versus an explicitly conditional test in one fixed simulated example with nonzero effects for other predictors. | Use a known-zero conditional coefficient and state the noise and model assumptions. Repeated rejection-rate calibration is optional. |
| T6. Intervals for means and individuals | Why can the expected outcome be estimated more precisely than one patient's actual outcome? | Bootstrap intervals for a fitted mean versus intervals that also include residual variation; their coverage in a known simulated model with constant noise. | Check coverage as well as interval width. An input-dependent-noise extension is optional. |

## Keep the topics distinct and bounded

### T1. Changing the conditioning set

Use the full model and the reduced serum block already present in the source material.
Keep S1/S2/S3 and remove S4/S5/S6, with the remaining predictors unchanged.
Use identical patients, bootstrap indices, and scaling conventions in the paired fits.
The main explanation concerns the meaning of a partial slope and how its uncertainty changes.
Leave the principal-component and sparse-selection experiments to T2 and T3.

The two figures can show paired coefficient intervals and VIF changes.
The table should include matched validation prediction error so that coefficient interpretation and prediction remain separate.
The source basis is the reduced-serum appendix and the companion's full/reduced comparison.

### T2. Directions, PCA, and ridge

Use the original ten predictors, without polynomial expansion.
Principal-component regression keeps a chosen number of directions, while ridge applies continuous shrinkage to all directions.
Choose settings using development data with preprocessing inside the fitted pipeline.
Use a small two-predictor simulation to isolate the effect of an informative thin direction.

The two figures can show the direction geometry and the resulting prediction comparisons.
The table should compare the selected settings and validation error.
The source basis is the S1/S2 rotation, the full SVD discussion, and the ridge shrinkage derivation.
Principal-component regression is the small addition to the existing material.

### T3. Sparse selection and elastic net

Use the original ten predictors and focus interpretation on the correlated serum block.
Choose one penalty for each method using development data, then hold those selected penalties fixed across matched bootstrap resamples.
Label the resulting selection frequencies as conditional on those penalty choices.
Use one fixed elastic-net mixing ratio, such as 0.5, to keep the comparison bounded.

The two figures can show selection frequencies and the movement of the S1/S2 coefficient pair.
The table should compare sparsity and prediction performance.
Keep the near-duplicate example small and explain its purpose.
The source basis is the lasso discussion and the elastic-net appendix, with repeated selection added.

### T4. More features and regularization

Use degree one and degree two only, with the same patients and folds.
The degree-two expansion contains 65 columns without an intercept column.
Compare the same three estimators on the expansion, with scaling after feature creation.
Keep penalty grids compact and assess tuned estimators using an outer validation loop.

The two figures can show training versus validation error and the effect of regularization.
The table should compare the original and expanded designs across the three methods.
Use a few noise columns as a controlled check, rather than adding another feature-engineering project.
The source basis is the wider-design appendix.

### T5. Uncertainty and conditional hypotheses

Study S1 only, so the project does not become a multiple-testing exercise.
Explain that a coefficient bootstrap, a global permutation null, and a conditional coefficient null answer different questions.
Target shuffling preserves the predictor matrix but removes all predictor-outcome association under its null.
It must not be described as isolating S1 while preserving the other outcome effects.

For the conditional comparison, use a simulated linear model with Gaussian independent errors and a known-zero S1 coefficient.
Keep the other predictor effects nonzero and use the usual conditional OLS t statistic on one fixed generated dataset.
The required example illustrates the different null questions and cannot establish long-run error control.
Repeated rejection-rate calibration is an optional extension, with simulation uncertainty reported.
Leave more general conditional randomization and residual-permutation methods outside this topic.

The two figures can show coefficient resampling and the contrasting null behavior.
The table should state each null, its assumptions, and the observed result.
The source basis is the bootstrap and permutation appendix, with the source's null interpretation corrected.

### T6. Intervals for means and individuals

Use one fixed input for the diabetes illustration and keep the fitting recipe fixed across bootstrap resamples.
Add residual variation only when constructing an interval for an individual's outcome.
Develop and check the interval methods on development rows and simulated data before any final test-set check.
Use a small linear simulation whose conditional mean and noise are known.

The two figures can compare interval widths and coverage under constant noise.
Input-dependent noise is an optional extension after the required comparison.
The table should distinguish the target of each interval and report coverage as well as width.
Explain that pooled residual resampling does not automatically give valid conditional prediction coverage.
The source basis is the prediction-interval appendix, with a simulation check added.
Keep optional extensions outside the shared workload and presentation requirement.

## How section day works

The proposed section has six teams of three or four students, giving 18 to 24 students per TA-led section.
One section day per week lets that set of teams present its investigations.
Replicating the format across five to ten staffed sections covers about 90 to 240 students.
These counts describe capacity under the proposed group sizes, rather than a measured teaching workload.

A 60-minute starting schedule gives eight minutes to the shared opening, seven minutes to each team, and ten minutes to synthesis.
Each team's seven minutes comprise five minutes of presentation and two minutes of questions.
Use the same htmpres presentation structure for every team, with at most five main slides and an optional appendix.
The five main slides should cover the question, comparison, evidence, interpretation, and limitation.

After the presentations, the TA checks the notebooks and gathers them for a notebook wiki.
Retain the shared core once, identify sections by topic and team, and preserve the link between each claim and its code or figure.
The notebook-combination code is a later task.

## What happens after topic selection

After Rahul chooses the topics, create six team notebooks with the identical core at the beginning.
Then write the instructor prompt material for nbinlineai and decide how the `sol` material is separated from student copies.
The questions should guide students to generate and check code and explanations in the notebook.
They should not replace the team's interpretation or hide a completed exploration in the student file.

The current deliverable contains only the common core, this topic proposal, and the software setup.
It contains no team investigation notebooks, AI prompt cells, instructor solutions, or student presentation decks.
