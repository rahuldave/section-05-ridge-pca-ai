# Section 5 common core and team investigations

Public repository: [rahuldave/section-05-ridge-pca-ai](https://github.com/rahuldave/section-05-ridge-pca-ai).

Start with the [executed common core](outputs/section05_common_core_02.ipynb) or its [HTML reading copy](outputs/section05_common_core_02.html).
It explains the shared concepts and runs the OLS baseline that every team will use.
The [six proposed topics](FOLLOW_ON_TOPICS.md) describe balanced follow-on investigations and the section-day format.
Topic selection comes before creating the six team notebooks or writing their nbinlineai questions.

## Run the common core

Use Python 3.13.3 and uv from this folder:

```sh
make setup
make core
make lab
```

`make setup` runs `uv sync --locked`.
The lock includes the scientific Python packages, JupyterLab, nbconvert, nbformat, and nbinlineai 0.1.19.
`make core` executes the notebook through nbconvert, exports HTML, and independently checks the numerical results.
`make lab` starts JupyterLab with the same environment and its installed nbinlineai extension.

Edit [notebooks/section05_common_core_02.ipynb](notebooks/section05_common_core_02.ipynb), then rebuild.
The executed notebook, HTML, and hash receipt are in `outputs/`.
Use `make check` to verify an existing build without executing it again.
The runner creates a project kernel specification bound to its actual uv interpreter.
The build makes no AI request and needs no AI sign-in.

For later AI work, open **Configure AI** in JupyterLab and choose a connection.
The [official nbinlineai setup guide](https://rahuldave.com/nbinlineai/manual/setup.html) explains account connection and notebook defaults.
No account or provider selection has been saved into the common core.

## What the core shares

The core contains 20 cells, including seven code cells.
It covers conditional coefficients, standardization, collinearity, principal directions, ridge and lasso, validation, and uncertainty definitions.
The PCA recap follows a PCA class and uses all ten existing diabetes predictors.
Its three views compare PC1/PC2, PC9/PC10, and PC1/PC10 on identical scales.
Revision 01 remains preserved beside the current revision 02.

It fits OLS and computes five-fold RMSE and R², with the scaler refitted inside every fold.
The reading estimate is 20 to 25 minutes and still needs a student rehearsal.

[data/study-design.json](data/study-design.json) fixes the feature order, development/test membership, five validation folds, and random seeds.
Every later notebook should use that same study design and the exact same core cells.
The 111 test rows are reserved. The core does not use their outcomes for fitting, tuning, or scoring.

The raw data contain 442 patients, ten predictors, and a disease-progression target.
[data/diabetes_raw.csv](data/diabetes_raw.csv) preserves their original values and row order.
The original compressed package files and description remain in `data/scikit-learn/`.
[data/manifest.json](data/manifest.json) records their hashes.
The source CSV keeps sex codes 1/2, and the core converts them to 0/1 in memory.

## Presentation software

The htmpres extension is installed under `presentations/_extensions/htmpres/` for the later team presentations.
[presentations/toolchain-lock.json](presentations/toolchain-lock.json) pins its Git commit and hashes every installed extension file.
The setup used the htmpres installer guidance from the author's repository.
The [htmpres documentation](https://rahuldave.com/htmpres/) describes its presentation workflow.

Quarto is a separate prerequisite, outside Python's uv lock.
This machine has Quarto 1.8.26, including the Deno and Pandoc used by htmpres.
Run `make presentation-check` to check Quarto and the installed htmpres command.
The workspace commands are ready, but no team deck has been created or rendered.

## Preserved source material

The [original outline](OUTLINE.md) describes the source notebooks and all their later-work sections.
All five copied notebooks retain their original bytes and saved outputs.
The old master still has the previously recorded execution and statistical issues.
The new common core is a separate teaching revision.

| Preserved file | Role |
|---|---|
| [cs1090a_sec05.ipynb](cs1090a_sec05.ipynb) | Extended 209-cell master with six main parts and five later topics. |
| [diabetes_collinearity_ridge_lasso_teaching.ipynb](diabetes_collinearity_ridge_lasso_teaching.ipynb) | Compact 48-cell companion with geometry and full/reduced comparisons. |
| [cs1090a_sec05_solutions.ipynb](cs1090a_sec05_solutions.ipynb) | Shorter course solutions version. |
| [cs1090a_sec05_student.ipynb](cs1090a_sec05_student.ipynb) | Corresponding shorter student version. |
| [cs1090a_sec05_revised.ipynb](cs1090a_sec05_revised.ipynb) | Another shorter revision. |

The original project metadata and lock now live unchanged in `reference-environment/`.
[source-manifest.json](source-manifest.json) records the preserved files' original locations and hashes.
[CONTEXT.md](CONTEXT.md) records current status, validation, and the next decisions.
