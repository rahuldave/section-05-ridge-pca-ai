# Section 5 common core and team investigations

Public repository: [rahuldave/section-05-ridge-pca-ai](https://github.com/rahuldave/section-05-ridge-pca-ai).

Start with the [executed common core](outputs/section05_common_core_03.ipynb) or its [HTML reading copy](outputs/section05_common_core_03.html).
It explains the shared concepts and runs the OLS baseline that every team will use.

The [notebook site](https://rahuldave.com/section-05-ridge-pca-ai/) links to each latest worked reference and student AI walkthrough. Each notebook opens on its own page, including the shared core.
The [six selected topics](FOLLOW_ON_TOPICS.md) describe the investigations and section-day format.
The six worked references are ready. All six Learning-mode rehearsals are complete.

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

Edit [notebooks/section05_common_core_03.ipynb](notebooks/section05_common_core_03.ipynb), then rebuild.
The executed notebook, HTML, and hash receipt are in `outputs/`.
Use `make check` to verify an existing build without executing it again.
The runner creates a project kernel specification bound to its actual uv interpreter.
The build makes no AI request and needs no AI sign-in.

For later AI work, open **Configure AI** in JupyterLab and choose a connection.
The [official nbinlineai setup guide](https://rahuldave.com/nbinlineai/manual/setup.html) explains account connection and notebook defaults.
No account or provider selection has been saved into the common core.

## Six worked investigations

Run `make topics` to execute all six references through nbconvert and export their HTML copies.
Every reference contains the exact shared core, three additional figures, and a summary table.
The build rejects cell errors, missing figures, and unconverged fits.

| Topic | Worked reference | Reading copy |
|---|---|---|
| T1. Changing the conditioning set | [Notebook](outputs/section05_t1_conditioning_reference_01.ipynb) | [HTML](outputs/section05_t1_conditioning_reference_01.html) |
| T2. Principal directions, truncation, and ridge | [Notebook](outputs/section05_t2_directions_reference_01.ipynb) | [HTML](outputs/section05_t2_directions_reference_01.html) |
| T3. Lasso, elastic net, and selection stability | [Notebook](outputs/section05_t3_selection_reference_01.ipynb) | [HTML](outputs/section05_t3_selection_reference_01.html) |
| T4. Feature expansion and regularization | [Notebook](outputs/section05_t4_expansion_reference_01.ipynb) | [HTML](outputs/section05_t4_expansion_reference_01.html) |
| T5. Bootstrap uncertainty and conditional hypotheses | [Notebook](outputs/section05_t5_hypotheses_reference_01.ipynb) | [HTML](outputs/section05_t5_hypotheses_reference_01.html) |
| T6. Intervals for a mean and an individual outcome | [Notebook](outputs/section05_t6_intervals_reference_01.ipynb) | [HTML](outputs/section05_t6_intervals_reference_01.html) |

The [execution receipt](validation/references-01.json) and [independent review](validation/references-01-review.md) record the checks.
All investigations use the existing diabetes patients and leave the reserved test outcomes untouched.
Comparable scope means three figures and one main table; equal preparation time still needs a student rehearsal.

## How teams work with the tutor

Ask one small question at a time. Start with a point you want to understand, then ask how to implement the next step. Run the suggested code and use its output to decide what to ask next. When a result changes your understanding, pause and write a short Markdown note. Point to the calculation, table, or figure behind your claim. Connect it to what you already knew and use it to decide what to try next.

Keep early attempts. When you see the same calculation twice, consider writing a reusable function and checking it against the first result. Explain why the refactor helps your investigation.

You can also use the tutor mainly for code. The T6 interval walkthrough demonstrates that approach. The learner explains the statistical idea and interprets the results in their own Markdown, while asking the tutor for small implementation or debugging hints.

The current T1 through T4 walkthroughs include learner synthesis added after the live rehearsal. Their recorded questions, replies, code, and outputs stay in the original order.

The student copies will show a short opening sequence to demonstrate the size of a question and a useful follow-up. The number of later exchanges depends on what the team investigates. The T4 feature-expansion rehearsal keeps the full dialogue. The TA can use it for a five-minute walkthrough alongside the six student teams.

The worked references are primarily for TAs judging whether a team has explored enough and supported its claims. Students may reach the goal by different routes. Compare each completed rehearsal with its worked reference. When a tutor suggestion or student follow-up improves the evidence, carry the verified change into a corrected revision and retain the original for comparison.

- [Student workflow](prompts/STUDENT_WORKFLOW.md)
- [T1 full student-role rehearsal](outputs/section05_t1_conditioning_ai_03.ipynb) and [HTML](outputs/section05_t1_conditioning_ai_03.html)
- [T1 corrected worked reference](outputs/section05_t1_conditioning_reference_02.ipynb) and [HTML](outputs/section05_t1_conditioning_reference_02.html)
- [T1 reference comparison and prompting notes](validation/t1-comparison-02.md)
- [T2 PCA and ridge rehearsal](outputs/section05_t2_directions_ai_03.ipynb) and [comparison notes](validation/t2-comparison-02.md)
- [T3 lasso and elastic net rehearsal](outputs/section05_t3_selection_ai_03.ipynb) and [comparison notes](validation/t3-comparison-02.md)
- [T4 full TA demonstration](outputs/section05_t4_expansion_ai_03.ipynb) and [HTML](outputs/section05_t4_expansion_ai_03.html)
- [T4 corrected worked reference](outputs/section05_t4_expansion_reference_02.ipynb) and [HTML](outputs/section05_t4_expansion_reference_02.html)
- [T4 reference comparison and prompting notes](validation/t4-comparison-02.md)
- [T5 bootstrap uncertainty and conditional hypotheses](outputs/section05_t5_hypotheses_ai_02.ipynb) and [comparison notes](validation/t5-comparison-02.md)
- [T6 mean and individual prediction intervals](outputs/section05_t6_intervals_ai_02.ipynb) and [comparison notes](validation/t6-comparison-02.md)

The rehearsal uses GPT-6-Sol through the ChatGPT subscription in nbinlineai Learning mode. To use the same ten-line hint limit, open **Configure AI → Defaults → Edit style instructions → Learning** and paste the [saved Learning instructions](prompts/learning-style-10-lines.txt). JupyterLab saves this text in your user settings.

## Build the Section 5 site

Run `make site` to build the SmallDocs site with Atelier in `site/_site/`.
The build uses the completed entries in the topic manifest and checks the saved artifact hashes.
It puts the common core on its own page and labels each saved AI exchange in the walkthroughs.
Each team entry links to its worked reference, full student walkthrough, audience deck, and presenter notes.
Open `site/_site/index.html` to read it locally.

After checking the build, publish it with `uvx --quiet --python 3.13.3 smalldocs@0.5.13 publish gh-pages site --no-render`.
The [Section 5 home page](https://rahuldave.com/section-05-ridge-pca-ai/) serves the published build.

## What the core shares

The core contains 20 cells, including seven code cells.
It covers conditional coefficients, standardization, collinearity, principal directions, ridge and lasso, validation, and uncertainty definitions.
The PCA recap follows a PCA class and uses all ten existing diabetes predictors.
Its three views compare PC1/PC2, PC9/PC10, and PC1/PC10 on identical scales.
Revisions 01 and 02 remain preserved beside the current revision 03.
Revision 03 corrects future-work wording; its calculations are unchanged from revision 02.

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

## Build the group presentations

The six decks open with the same four core slides. Use that opening once when the teams present in sequence.
Each team then has seven or eight slides that follow its notebook from the first question through the checks that changed its interpretation to a final conclusion.
The audience slides carry that story. Presenter notes give extra detail for speaking.
Use the slide list to jump to slide 5. Use Right or Space to step through code and equations, and click a figure to zoom.

Edit the [shared opening](presentations/source/core.md) or the team Markdown in `presentations/source/`.
Run `make presentations` to assemble the Quarto Markdown and render the Atelier audience and presenter views in `presentations/decks/`.
The build copies chart images from the hash-checked executed notebooks. The diagrams live in `presentations/source/diagrams/`.
`make site` also builds the decks and copies their HTML, fonts, math assets, and figures into the site.

The htmpres extension lives under `presentations/_extensions/htmpres/`.
[presentations/toolchain-lock.json](presentations/toolchain-lock.json) pins its Git commit and hashes every installed extension file.
The [htmpres documentation](https://rahuldave.com/htmpres/) describes its presentation workflow.

Quarto is a separate prerequisite, outside Python's uv lock.
This machine has Quarto 1.8.26, including the Deno and Pandoc used by htmpres.
Run `make presentation-check` to check Quarto and the installed htmpres command.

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
