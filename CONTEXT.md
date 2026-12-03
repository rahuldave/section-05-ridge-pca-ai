# Section 5 continuation note

## Current request and completion

Rahul requested a clean public site with only the latest TA reference for each excursion. The site also shows the current full AI exploration, starter, and presentation. Comparison reports, earlier references, earlier AI rehearsals, and earlier talks stay in the repository. The site builder clears its generated pages before each render to remove retired routes.

Rahul requested a small shared core, a working uv environment including nbinlineai, execution through nbconvert, and roughly six balanced follow-on topics.
He first deferred the team notebooks, then selected the six topics and requested the three notebook sets described below.
The intended workflow has teams create code and explanations in nbinlineai, present with htmpres, and contribute notebooks to a later TA-assembled wiki.

The canonical core is `notebooks/section05_common_core_05.ipynb`. It provides the study design, the cholesterol slope question, a PCA recap, and the OLS validation baseline. The original worked computations move to the teams that use them. The six earlier source-based notebooks retain core04, and the earlier AI rehearsals retain core03.
The executed notebook, HTML reading copy, and build receipt are in `outputs/`.

`FOLLOW_ON_TOPICS.md` describes seven investigations with the same reporting and presentation requirements.
T1 through T6 cover conditioning sets, principal directions and ridge, sparse selection, expanded features, conditional hypotheses, and prediction intervals. T7 follows the second half of Appendix 1 into ridge and lasso after three serum controls are removed.

The seven revised excursions draw from the original master. Each has a checked full student-role AI reproduction, a student starter, a TA comparison, and a corrected instructor edition. The earlier student-role rehearsals and reference-based talks remain in the repository. The new order is shared core, worked excursions, student-role AI reproductions, and presentations made from those reproductions.

## Pulling the common start out of the master

Core 04 made every student read 76 cells. Core 05 keeps 23. T1 owns the full VIF calculation. T2 owns the ridge derivation. The common reading keeps the conditional cholesterol question, a short explanation of patient resampling, the requested PCA recap, and the OLS validation baseline.

The second half of the original reduced-serum appendix is now T7. T1 ends after comparing the two OLS fits. T7 starts again from the core and investigates ridge shrinkage, lasso selection, and held-out prediction after changing the controls. A six-team section can choose six of the seven excursions.

All seven source notebooks executed with their identical core 05 prefix. The topic receipt records each original cell, any changes to its text, and the numerical comparisons against the earlier worked version. The standalone readings use one page title and peer headings for the main sections.

## New student-role reproductions

T1's native Learning-mode exploration has sixteen prompt and reply pairs. It reproduces the paired slope and validation results. Its comparison of the 1,000-draw and 3,000-draw intervals led to a corrected TA reference. The student starter keeps four early exchanges through the learner's first reduced-design overlap calculation. Each comparison in the repository links to the saved questions and numbers.

T2's full student notebook reproduces the ridge and PCR tuning curves and all fifteen held-out fold errors. Its starter keeps two exchanges about PC loadings and their contribution to the fitted predictions. The TA comparison explains why the fraction of predictor variance on a direction can differ from its share of fitted outcome variation.

T3 counts how often S1 and S2 are kept together or separately. Its comparison checks the original 200 matched draws and a 3,000-draw extension. The student starter leaves the resampling loop to the students. The corrected T3 reference shows what the individual selection percentages hid. Across the original 200 patient samples, lasso selected both serum measures 22 times and elastic net selected both 183 times.

T4 reproduces all 30 held-out fold scores for the ten-measurement and expanded designs. Its full dialogue serves as the TA prompting example. After finding two different slopes attached to identical columns, the student combines them and checks the predictions. The corrected reference adds the same check on all 331 development patients.

T5 checks all 3,000 patient resamples and both sets of 1,000 shuffles against the authored reference. The student measured the independent variation in S1 before and after a column shuffle. The corrected reference includes that diagnostic and fixes the bootstrap exercise wording so that every draw uses the same cholesterol unit. The starter ends after one patient resample.

T6 is the code-focused rehearsal. The learner reproduced the reference's fitted-mean intervals and drew a separate training residual for each held-out patient in each replicate. That gave 64 of 67 observed outcomes inside their individual intervals. Sharing one residual across patients within a replicate gave 65 of 67. The comparison identifies the one changed case and explains why both methods have the same marginal residual law.

T7 compares full and reduced designs for OLS, ridge and lasso. All 30 held-out errors were checked. The student crossed the two penalty values with the two designs. The corrected TA reference uses those checks to distinguish the effects on the weakest ridge direction and on the LDL coefficient in lasso. Full OLS had the lowest mean held-out RMSE of the six procedures.

## Current student presentations

The seven team talks use the checked learner notebooks. Each opens with the group's question, includes four shared frames, and ends with a decision and the concepts that explain it. T1 through T5 each use twelve slides. T6 and T7 each use thirteen. The TA demonstration uses seven slides in five minutes and follows the first two real T4 prompts through a learner-designed prediction check.

The public SmallDocs collection links the current talks and presenter notes under their teams. Teachers can download the assembled Quarto source beside each talk or edit the Markdown under `presentations/student-source/`. The browser review is in `validation/student-presentations-01-review.json`. The six earlier talks are kept in the repository.

## Shared design and software

`data/study-design.json` is the authority for feature order, patient membership, fold positions, and random seeds.
It preserves the earlier 331/111 development/test split and fixes five validation folds within development rows.
The core loads scikit-learn's raw measurements, checks them against the frozen CSV, and recodes sex in memory.
Test outcomes are not used for fitting, selection, or scoring in the core.

Python remains 3.13.3.
The active `pyproject.toml` and `uv.lock` now include nbinlineai 0.1.19 and the notebook execution tools as default dependencies.
The unchanged original metadata and lock were preserved in `reference-environment/`, and their source-manifest paths were updated.
Existing copied notebooks, raw data, and data hashes remain unchanged.

The htmpres 0.2.0 extension is vendored under `presentations/_extensions/htmpres/`.
Its exact source commit is `c854f4095e5c3b47d0c457bc823f9bd02123e8a7`.
The presentation toolchain lock records the commit, Git tree, and hashes of all 172 extension files.
Quarto 1.8.26 is installed separately on this machine and is outside Python's uv lock.

`make presentations` renders the six archived Atelier talks and the current release locally. `make student-presentations` renders the seven student talks and the five-minute TA demonstration from their Markdown and checked learner figures. `make student-presentation-release-check` checks the complete set. The handoff from Quarto to SmallDocs uses the site's static presentation resources.

## Commands and validation

Use `make setup`, `make core`, `make check`, and `make lab` from this folder.
`make core` executes through nbconvert in an explicitly bound project kernel, exports HTML, and runs independent numerical checks.
The check compares the sklearn OLS coefficients and all five fold scores with a NumPy least-squares calculation.
It also checks disjoint patient membership, complete fold coverage, source/output parity, original hashes, and training-only scaling.

The current core has one figure with three PCA panels. Its independent numerical check verifies the spectrum, the fitted coefficients, and all five held-out OLS scores. See `validation/core-05-numerical.json`.

### Evidence from the first two core revisions

Those revisions executed successfully with no cell errors.
nbinlineai's Jupyter server and JupyterLab components are enabled and validate successfully.
No AI request or account authentication was used during these checks.
The first phase evidence is under `work/core-r1/`; revision 02 evidence is under `work/core-r2/`.

Independent content review passed after repairing missing figure outputs and reducing the required scope of T5 and T6.
The reviewer confirmed both figures, the numerical replay, software registration, and source preservation.
The rendered HTML was inspected in Safari, including explanations, equations, both figures, validation tables, and study guidance.
Reading and preparation times remain planning estimates that need a student rehearsal.

The first build forced the Agg backend and omitted both figures despite successful numerical execution.
The repaired core selects the inline notebook backend, and the revision 02 checker required exactly two embedded PNG outputs.
The review report and separate visual receipt are in `work/core-r1/`.

## Preserved discovery evidence

The original extended master has 209 cells and the companion has 48.
The main source came from the private course Section 5 directory, while the preserved companion came from `Harvard/sec5-rahul/`.
The student, solutions, and revised copies follow a shorter structure.
The local files do not establish which version was used in class.

The original master still fails at cell 41 with an undefined `bootstrap_coefs`.
Its later stale names, inconsistent samples, unscaled lasso loop, and target-shuffle interpretation remain recorded in `work/verification.json`.
The earlier collection review is `work/independent-review.md`.
The companion copies have identical cell sources and saved outputs, with different metadata.

## PCA recap and version control

Rahul requested a short recap after the PCA class, using the existing diabetes data throughout.
The recap fits PCA to all ten standardized development predictors and compares PC1/PC2, PC9/PC10, and PC1/PC10.
All panels use identical limits and equal axis units so their spread can be compared.
It distinguishes lower predictor variance from weaker outcome association.
No separate S1/S2-only or synthetic example was added to the core.

Revision 02 preserves revision 01 and all earlier source notebooks and outputs.
The numerical checker also verifies PCA against a covariance eigendecomposition.
Rahul explicitly authorized a public GitHub repository and an initial commit and push.
The section folder is the repository boundary; environments, scratch work, and credential files are excluded.

The public remote is `https://github.com/rahuldave/section-05-ridge-pca-ai`.
Revision 02 passed independent review and numerical checks, and its new three-panel figure was visually inspected.
The public review summary is in `validation/`.

## Historical record of the first eighteen-notebook design

The six directly authored references are complete and checked through nbconvert.
They use the existing diabetes patients, have identical core03 prefixes, and contain three investigation figures each.
The three-turn AI pilot was rejected by Rahul as pedagogically inadequate and is preserved only under `work/ai-stage/pilot-01/`.
It must not be promoted as a completed student rehearsal.

Rahul requires genuine student-led exploration in each notebook, with no predetermined exchange count.
Ask one small, tightly scoped question at a time. Understand its answer, ask how to implement the next small step, execute that code, and inspect the result.
Let the actual reply and output determine the next question or revision.
Refactor code into functions in later cells when useful, retaining earlier attempts as part of the notebook process.
Do not preload the completed reference code or replace exploration with a model quiz.

Use nbinlineai Learning mode, the ChatGPT subscription, the available GPT-6-Sol model, and the saved ten-line code-hint ceiling.
Global Learning instructions were saved through JupyterLab; the exact text remains in `prompts/learning-style-10-lines.txt`.
T1 is complete. Its recorded dialogue is in `notebooks/section05_t1_conditioning_ai_02.ipynb` and its reading revision is AI03. The notebook retains the full dialogue and executed learner attempts.

Proceed one notebook at a time, adapting one question and code attempt at a time.
JupyterLab remains on local port 8893, with runtime and logs under `work/ai-stage/`.

The final student versions should retain the first two or three actual request/reply pairs and their small intervening code attempts as examples.
They should then leave the remaining investigation to the students.
This latest request supersedes the earlier first-prompt-only, no-answers starter design.
Full dialogues belong in instructor copies. Notebook-wiki assembly remains later work.

## Core wording revision 03

Revision 03 preserves revision 02 and its outputs. It removes an obsolete promise of a simulated null and updates the software introduction for the existing team notebooks.
The revision keeps the same code cells. The six references and the completed student rehearsals use the corrected twenty-cell prefix.

## Prototype and TA walkthrough steering

Finish a complete open-ended student exploration before stripping any notebook. Compare its code, reasoning, figures, and conclusions with the directly authored reference to judge the prompting.
Rahul wants one full-prompt example on a simpler topic, rather than VIF or PCA. The T4 feature-expansion example is `notebooks/section05_t4_expansion_ai_02.ipynb`.

T1 was completed first. A sub-agent completed T4 while the main conversation stayed available. Report each later notebook when its reference comparison is complete.

Keep all prompts and actual replies in the T4 teaching example. The TA can act as a seventh presentation role, explaining the prompting process in five minutes.
Other student excerpts will be selected only after the complete prototype and its prompting have been reviewed. Choose two to four opening request and reply pairs with their small code attempts.

## Completed T1 rehearsal and reference comparison

The completed T1 rehearsal used GPT-6-Sol in JupyterLab and was replayed through nbconvert. The three notebooks agree on the resampling, coefficients, VIFs, and validation results. The corrected worked reference adds the paired change in S1 slope and displays paired validation RMSE differences. Preserve both revisions.

The README records the student workflow, how TAs use the references, and how to carry a verified improvement back into a corrected reference. The comparison and evidence are in `validation/t1-comparison-02.md` and its JSON companion. Complete the other rehearsals before selecting examples for the student copies.

## Completed T4 rehearsal and TA example

T4 preserves the full live dialogue for the TA's five-minute walkthrough. The learner counted the 65 expanded columns, checked their rank, compared validation with apparent training error, and investigated the duplicate sex and sex-squared columns. The corrected reference shows paired fold changes and combines the two duplicate lasso contributions for display.

The live dialogue chose a different inner search recipe from reference 01. An exact recipe replay reproduced the original fold scores. The original and corrected references preserve the original numerical comparison. See `validation/t4-comparison-02.md` and its JSON receipt.

## T2 release and notebook site

T2 completed the authentic PCA and ridge exploration and passed independent review. The corrected reference keeps the original penalty grid and numerical results. A controlled replay reproduces those fold scores after using the original grid. The comparison is recorded in `validation/t2-comparison-02.md` and its JSON receipt.

Build the SmallDocs and Atelier site with `make site`. It reads checked outputs listed in the topic manifest, puts the shared core on its own page, and labels the saved nbinlineai question and reply cells. The index links directly to the worked references and completed walkthroughs. Each opens as its own SmallDocs notebook page. Publish the verified site from `site/_site/` to GitHub Pages.

## Learner synthesis and T3 release

T3 completed its live exploration and passed independent comparison review. The controlled replay matches the original recipe. The student found that a coefficient can survive selection while its magnitude changes substantially, and that the sum and difference of the two serum coefficients vary by different amounts.

AI03 adds first-person learner Markdown between turning points in T1 through T4. The notes link reported numbers to their calculations and connect each finding to the next check. Every prior cell, output, and authentic reply remains exact. The per-topic synthesis receipts bind the current reading copies to the original comparison receipts.

During T5 and T6, write the learner's synthesis as the exploration happens. Cite the code output or table that prompted the observation. When a repeated calculation calls for a refactor, write and test it in the learner's notebook.

## Earlier T6 implementation-focused rehearsal

The first round scheduled T6 after T5. T6 demonstrates a learner who asks nbinlineai primarily for implementation hints, debugging, and small checks. The learner authors the statistical explanations, decides what the code should measure, and interprets actual outputs in Markdown throughout the notebook. Preserve the genuine replies and the learner-authored refactor. Use the existing Learning-mode connection and ten-line hint limit.

## Completed T5 rehearsal

T5 completed its live exploration and reference comparison. The learner wrote eight interim synthesis notes and verified a reusable S1 fit helper against the first calculation. The dialogue preserves the tutor's covariance-factor error and the clarification that corrected it. The reference comparison distinguishes the conditional S1 test from the global shuffle and verifies the common resampling prefix. See `validation/t5-comparison-02.md` and its JSON receipt.

## Completed T6 rehearsal

T6 completed the implementation-focused example with 12 genuine code exchanges and eight learner synthesis notes. The learner explains the two interval targets, the residual pooling assumption, and what the held-out results can measure. The worked reference and dialogue use different residual scales and random-number streams. The controlled replay separates both effects and reproduces the reference results. See `validation/t6-comparison-02.md` and its JSON receipt.

The six full walkthroughs and the current worked references have individual pages on the notebook site. The shared core is separate. Student excerpts remain to be selected from the full walkthroughs.

## Group presentations

The first publication used four shared core slides and five team slides. Rahul found that the team slides read as separate results when viewed without the presenter notes.
The next publication added a visible story, but the initial team questions still came after the common slides and the conclusions did not name practical choices.
The source-based decks open with each team's question, then bring in the four core slides. Each ends with a decision and the concepts the study teaches.
The PCA chart comes from the restored core and the team charts come from the restored worked notebooks.

Edit `presentations/source/`, then run `make presentations` or `make site`.
The SmallDocs build carries the complete htmpres bundles and links both views directly from the home page.
A team can state its question on slide 1 and advance to slide 6 if the section has already seen the common material.
The T4 notebook keeps the full dialogue for the separate TA prompting demonstration.

## Source restoration and notebook review

Rahul asked to keep the text, code, and exercises he wrote and split them into a shared core and team branches. Earlier versions used the same data but replaced much of that material. The source-based release restores the actual cells and marks new investigations and execution repairs.

The rerun of all twelve earlier learner and corrected reference notebooks reproduced all saved figures, displayed results, and text outputs. The review found gaps in the decisions. T2's learner and reference ranked ridge differently against OLS because the penalty grids differed. T3's learner and reference reversed the small penalized-versus-OLS mean RMSE differences. T6 described two interval targets but needed to return to the actual patient and explain the remaining calibration question.

The active work keeps five branches tied to their original later-work exercises. T2 extends the original full-space rotation and ridge work with principal component regression. The new source map records exact and adapted cells. No earlier tutor dialogue has been moved into the restored notebooks.
