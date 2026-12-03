# Section 5 common core and team investigations

Public repository: [rahuldave/section-05-ridge-pca-ai](https://github.com/rahuldave/section-05-ridge-pca-ai).

Start with the [restored common core](outputs/section05_common_core_05.ipynb) or its [HTML reading copy](outputs/section05_common_core_05.html).
The core uses the [original diabetes study](cs1090a_sec05.ipynb) to establish the patients, the OLS fit, and the questions its cholesterol coefficient raises. The [guide to the seven excursions](FOLLOW_ON_TOPICS.md) shows which team takes up each question.

The [Section 5 site](https://rahuldave.com/section-05-ridge-pca-ai/) links to the shared core and the current teaching materials for each team. Each excursion has one TA reference, full AI exploration, student starter, and presentation.

Teachers can read the [teaching guide](TEACHING_GUIDE.md), the [follow-on assignments](FOLLOW_ON_TOPICS.md), and the [student workflow and Learning setup](prompts/STUDENT_WORKFLOW.md). The public site renders these documents as pages. The seven instructor worked excursions and the student-role AI reproductions have separate links.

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

The [source map](validation/core-05-source-map.md) identifies the original passages, repairs, and new connecting cells in this revision.
The executed notebook, HTML, and hash receipt are in `outputs/`.
Use `make check` to verify an existing build without executing it again.
The runner creates a project kernel specification bound to its actual uv interpreter.
The build makes no AI request and needs no AI sign-in.

For later AI work, open **Configure AI** in JupyterLab and choose a connection.
The [official nbinlineai setup guide](https://rahuldave.com/nbinlineai/manual/setup.html) explains account connection and notebook defaults.
No account or provider selection has been saved into the common core.

## Seven worked investigations

Run `make source-topics` to assemble and replay the seven notebooks in `work/source-topics-02-final/`. It uses the [preserved master](cs1090a_sec05.ipynb), the topic recipes in `scripts/source_topics/`, and the restored core. The [source map and execution receipt](validation/source-topics-02.json) gives each copied cell's position in the master and records changes and added cells. Each notebook runs on the saved development split and leaves the final test outcomes reserved.

| Topic | Source in the master | Executed notebook |
|---|---|---|
| T1. Changing the conditioning set | Part 3 on VIF and Appendix 1 on dropping serum predictors | [T1 notebook](outputs/section05_t1_conditioning_source_reference_02.ipynb) |
| T2. Principal directions, truncation, and ridge | Parts 4 and 5, with a new principal component regression (PCR) comparison | [T2 notebook](outputs/section05_t2_directions_source_reference_02.ipynb) |
| T3. Lasso, elastic net, and selection stability | Part 6 and appendix A3 on elastic net | [T3 notebook](outputs/section05_t3_selection_source_reference_02.ipynb) |
| T4. Feature expansion and regularization | Appendix 2, ridge and lasso on a wider design | [T4 notebook](outputs/section05_t4_expansion_source_reference_02.ipynb) |
| T5. Bootstrap uncertainty and conditional hypotheses | Part 2 on bootstrap uncertainty and Appendix A1 on the two shuffles, with a conditional test | [T5 notebook](outputs/section05_t5_hypotheses_source_reference_02.ipynb) |
| T6. Intervals for a mean and an individual outcome | Appendix A2, the one-patient exercise | [T6 notebook](outputs/section05_t6_intervals_source_reference_02.ipynb) |
| T7. Conditioning sets and penalties | Appendix 1, ridge shrinkage and lasso selection after removing S4/S5/S6 | [T7 notebook](outputs/section05_t7_penalties_controls_source_reference_02.ipynb) |

Revision 04 and the first source-based excursions are preserved. The earlier AI rehearsals used revision 03. Use `make topics` for the first set of historical references.

## Student-role reproductions of the seven excursions

The [notebook collection](https://rahuldave.com/section-05-ridge-pca-ai/) lists the completed full AI notebooks and short student starters alongside the latest TA references. Comparison reports and earlier editions are kept in this repository. The full notebooks retain the tutor replies and the learner's own code and interpretation. The [T1 correction note](validation/t1-source-correction-01.md) shows how a learner's check became part of a new TA reference. It includes the public change plan and the command to reproduce it.

## How teams work with the tutor

Ask one small question at a time. Start with a point you want to understand, then ask how to implement the next step. Run the suggested code and use its output to decide what to ask next. When a result changes your understanding, pause and write a short Markdown note. Point to the calculation, table, or figure behind your claim. Connect it to what you already knew and use it to decide what to try next.

Keep early attempts. When you see the same calculation twice, consider writing a reusable function and checking it against the first result. Explain why the refactor helps your investigation.

You can also use the tutor mainly for code. The T6 interval walkthrough demonstrates that approach. The learner explains the statistical idea and interprets the results in their own Markdown, while asking the tutor for small implementation or debugging hints.

The student starters show a short opening sequence to demonstrate the size of a question and a useful follow-up. The number of later exchanges depends on what the team investigates. The T4 feature-expansion rehearsal keeps the full dialogue. The TA can use it for a five-minute walkthrough alongside the six student teams.

The worked references are primarily for TAs judging whether a team has explored enough and supported its claims. Students may reach the goal by different routes. Compare each completed rehearsal with its worked reference. When a tutor suggestion or student follow-up improves the evidence, carry the verified change into a corrected revision and retain the original for comparison.

The demonstrations use GPT-6-Sol through the ChatGPT subscription in nbinlineai Learning mode. To use the same ten-line code-hint limit, open **Configure AI → Defaults → Edit style instructions → Learning** and paste the [saved Learning instructions](prompts/learning-style-10-lines.txt). JupyterLab saves this text in your user settings.

## Earlier six-team edition

These notebooks used the earlier core. The T1 through T4 walkthroughs in this edition include learner synthesis added after the live rehearsal. Their recorded questions, replies, code, and outputs stay in the original order.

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

## Build the Section 5 site

Run `make site` to build the SmallDocs site with Atelier in `site/_site/`.
The build uses the completed entries in the topic manifest and checks the saved artifact hashes.
It puts the common core on its own page and labels each saved AI exchange in the walkthroughs.
Each team entry links to its latest TA reference, full AI exploration, student starter, and current presentation. The builder clears generated pages before each render so that retired pages leave the published site.
Open `site/_site/index.html` to read it locally.

After a full build, use `uv run --locked python scripts/build_site.py --reuse-presentations` to refresh the notebook and guide pages with the same presentation files. Run `make site` when a talk changes.

After checking the build, publish it with `uvx --quiet --python 3.13.3 smalldocs@0.5.13 publish gh-pages site --no-render`.
The [Section 5 home page](https://rahuldave.com/section-05-ridge-pca-ai/) serves the published build.

## What the core shares

Students fit the original ten-predictor model and compare the marginal cholesterol correlation with its partial slope. They learn how patient resampling and predictor overlap affect the interpretation. The OLS validation baseline gives the prediction teams a common comparison.

The brief PCA recap follows the earlier PCA class. Its three views compare PC1/PC2, PC9/PC10, and PC1/PC10 on identical scales.

T1 develops the full VIF calculation. T2 derives ridge shrinkage. T3 develops lasso selection. T7 uses the second half of the conditioning-set appendix to see how ridge and lasso respond to removing three controls. Each team runs the longer resampling and fitting work it needs.

[data/study-design.json](data/study-design.json) fixes the feature order, development/test membership, five validation folds, and random seeds.
Every later notebook should use that same study design and the exact same core cells.
The 111 test rows are reserved. The core does not use their outcomes for fitting, tuning, or scoring.

The raw data contain 442 patients, ten predictors, and a disease-progression target.
[data/diabetes_raw.csv](data/diabetes_raw.csv) preserves their original values and row order.
The original compressed package files and description remain in `data/scikit-learn/`.
[data/manifest.json](data/manifest.json) records their hashes.
The source CSV keeps sex codes 1/2, and the core converts them to 0/1 in memory.

## Build the group presentations

Each team opens with its own question. The next four slides share the core, which the teams can recap once when they present in sequence.
The team slides explain the original calculation, the result that led to the next check, and what the team would do with the finding.
The last slide names the concepts students should carry forward. Presenter notes add speaking cues.

If the group has already seen the four common slides, jump from slide 1 to slide 6. Use Right or Space to step through code and equations, and click a figure to zoom.

The current student talks use the [shared opening](presentations/student-source/core.md) and the team Markdown files in `presentations/student-source/`. A [five-minute TA demonstration](presentations/student-source/ta-demo.md) follows two real T4 prompts into a student-designed check. Teams who present in sequence can share the opening once. The [authoring guide](presentations/student-source/README.md) explains how to adapt a talk and reuse figures from specific notebook cells.

Run `make student-presentations` to render the eight current audience decks and their presenter views. Run `make student-presentation-release-check` to verify the complete edition. The [presentation release](presentations/student-release.json) names each student notebook and its figures. The six earlier talks are kept in `presentations/source/` and can be rebuilt with `make presentations`.

SmallDocs publishes the talks as static resources. Quarto and the vendored htmpres extension render the audience and presenter pages. The site's `resources` setting copies the HTML and its assets. The build also copies the assembled Quarto source beside each current talk for teachers who want to adapt it. `make site` runs both steps and puts direct links on the notebook collection page.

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
