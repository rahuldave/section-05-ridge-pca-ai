# Section 5 continuation note

## Current request and completion

Rahul requested a small shared core, a working uv environment including nbinlineai, execution through nbconvert, and roughly six balanced follow-on topics.
He explicitly deferred the six topic notebooks and their instructor AI prompts until after topic selection.
The intended workflow has teams create code and explanations in nbinlineai, present with htmpres, and contribute notebooks to a later TA-assembled wiki.

The canonical new core is `notebooks/section05_common_core_02.ipynb`.
It has 20 cells, including seven code cells, and a planning estimate of 20 to 25 minutes to read and run.
It provides explanations and a checked OLS baseline without completing a team investigation.
The executed notebook, HTML reading copy, and build receipt are in `outputs/`.

`FOLLOW_ON_TOPICS.md` proposes six bounded investigations with the same reporting and presentation requirements.
They cover conditioning sets, principal directions and ridge, sparse selection, expanded features, conditional hypotheses, and prediction intervals.
The topics remain proposals. No team notebooks, AI prompt cells, instructor solutions, student decks, or wiki builder have been created.

## Shared design and software

`data/study-design.json` is the authority for feature order, patient membership, fold positions, and random seeds.
It preserves the earlier 331/111 development/test split and fixes five validation folds within development rows.
The core uses the hash-checked raw CSV and recodes sex only in memory.
Test outcomes are not used for fitting, selection, or scoring in the core.

Python remains 3.13.3.
The active `pyproject.toml` and `uv.lock` now include nbinlineai 0.1.19 and the notebook execution tools as default dependencies.
The unchanged original metadata and lock were preserved in `reference-environment/`, and their source-manifest paths were updated.
Existing copied notebooks, raw data, and data hashes remain unchanged.

The htmpres 0.2.0 extension is vendored under `presentations/_extensions/htmpres/`.
Its exact source commit is `c854f4095e5c3b47d0c457bc823f9bd02123e8a7`.
The presentation toolchain lock records the commit, Git tree, and hashes of all 172 extension files.
Quarto 1.8.26 is installed separately on this machine and is outside Python's uv lock.
The presentation CLI is checked, but no student deck has been rendered.

## Commands and validation

Use `make setup`, `make core`, `make check`, and `make lab` from this folder.
`make core` executes through nbconvert in an explicitly bound project kernel, exports HTML, and runs independent numerical checks.
The check compares the sklearn OLS coefficients and all five fold scores with a NumPy least-squares calculation.
It also checks disjoint patient membership, complete fold coverage, source/output parity, original hashes, and training-only scaling.

The core executed successfully with no cell errors.
nbinlineai's Jupyter server and JupyterLab components are enabled and validate successfully.
No AI request or account authentication was used during these checks.
The first phase evidence is under `work/core-r1/`; the current revision evidence is under `work/core-r2/`.

Independent content review passed after repairing missing figure outputs and reducing the required scope of T5 and T6.
The reviewer confirmed both figures, the numerical replay, software registration, and source preservation.
The rendered HTML was inspected in Safari, including explanations, equations, both figures, validation tables, and study guidance.
Reading and preparation times remain planning estimates that need a student rehearsal.

The first build forced the Agg backend and omitted both figures despite successful numerical execution.
The repaired core selects the inline notebook backend, and the checker now requires exactly two embedded PNG outputs.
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

## Next decisions

Choose or revise the six proposed topics before creating their notebooks.
Keep the core identical in every later team notebook and preserve a source hash for that common prefix.
Then decide the student/instructor `sol` convention and write nbinlineai prompts that guide code generation, explanation, and verification.
The notebook-wiki assembly code remains a later task.
