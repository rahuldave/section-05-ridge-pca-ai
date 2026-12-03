# Teaching Section 5 with an AI tutor

Give every student the same diabetes study and let each team pursue a different question. One team changes the controls in a regression. Another asks how wide an interval to give a patient. The common data let the teams question one another's conclusions on section day.

Teachers can read the rendered notebooks, including their AI cells, in a browser. To run the exercise, download the [Section 5 repository](https://github.com/rahuldave/section-05-ridge-pca-ai). Its README explains how to start JupyterLab with the locked environment and the same diabetes data.

## What to give students

Start with the [common core](https://rahuldave.com/section-05-ridge-pca-ai/core.html). Students fit the model and work through the original question about total cholesterol. Its correlation with progression is positive, yet its slope in the ten-predictor model is negative. Before opening a team notebook, ask students what each number compares.

Give each team [one excursion](FOLLOW_ON_TOPICS.md) and the [student workflow](prompts/STUDENT_WORKFLOW.md). Share the starter notebook when one is listed for that excursion. It shows the opening questions, replies, and early attempts. Students take responsibility for the rest of the investigation.

## What to keep open as the teacher

| Material | How to use it |
|---|---|
| Instructor's worked excursion | Read the original exercises and check the intended scope, fitting procedure, and evidence. |
| Full AI-assisted rehearsal | Follow a student-role exploration from its first question through code, revision, and interpretation. These are demonstrations made during course preparation. |
| Student starter | Give students a few genuine opening exchanges and the small attempts between them. The rest of the exploration is theirs. |
| TA comparison and corrected reference | Inspect differences after a rehearsal. A student's approach can improve the worked example. Keep both versions when that happens. |
| Presentation | Use the team's checked notebook to tell the story. Open with the question and finish with a decision and the concepts that support it. |

The [notebook collection](https://rahuldave.com/section-05-ridge-pca-ai/) labels each stage. The seven worked excursions form the current instructor set. Links labeled *earlier* lead to a previous edition. Read those dialogues for the questioning process. For a numerical comparison, use the matching edition, patients, units, folds, and tuning rule.

To adapt a course you already teach, follow one exercise back to its source. The [outline of the original notebook](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/OUTLINE.md) lists its sections, appendices, and ideas for later work by cell number. The [shared-core source map](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/validation/core-05-source-map.md) shows which passages everyone reads and why others moved to a team. Both paths start from the same [original notebook](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/cs1090a_sec05.ipynb).

## Watch what the student does between replies

Consider the first excursion. After dropping three serum controls, a student might ask which patients the new cholesterol slope compares. Once they can say what stays fixed, they can ask how to fit the reduced model. Ask them to run it and write a sentence that accounts for the sign they see.

At that point the student has a choice. They could ask how much independent cholesterol variation remains, test how far the slope moves across patient samples, or check prediction on held-out patients. Each calculation answers a different question. A short Markdown cell explaining that choice lets the audience follow the student's reasoning.

Ask students to keep useful early attempts. A student who has fitted an auxiliary regression twice has a reason to write a function. Have them show that the function reproduces their first calculation. A student who already understands the statistics may ask the tutor mainly for implementation help and write the explanations themselves.

In the [completed T1 rehearsal](https://rahuldave.com/section-05-ridge-pca-ai/topics/t1/student-ai.html), look for the point where the learner extends a bootstrap from 1,000 patient draws to 3,000. An interval endpoint moves by about two progression points. The [corrected T1 reference](https://rahuldave.com/section-05-ridge-pca-ai/topics/t1/corrected-reference.html) keeps that check so a TA can discuss how many decimal places to report.

The [completed T2 rehearsal](https://rahuldave.com/section-05-ridge-pca-ai/topics/t2/student-ai.html) shows another kind of student judgment. The tutor suggested root mean squared error for tuning. The learner checked the course recipe, kept its mean fold R² tuning rule, and used held-out prediction errors to compare the three fitted procedures.

For a five-minute TA demonstration, open the [full T4 rehearsal](https://rahuldave.com/section-05-ridge-pca-ai/topics/t4/student-ai.html). Start where the learner discovers that squaring a binary measurement repeats the same column. Ask the room what would happen if the two fitted slopes were combined. Then show the learner's check on held-out patients and the [corrected worked excursion](https://rahuldave.com/section-05-ridge-pca-ai/topics/t4/corrected-reference.html). Students can see the question, their own possible answer, and a way to test it.

For an example in which the student writes the statistical explanations, open the [T6 interval rehearsal](https://rahuldave.com/section-05-ridge-pca-ai/topics/t6/student-ai.html). The learner asks for help selecting one patient and building the prediction array. They explain why the mean interval can miss an individual's outcome, then test the much wider individual intervals on 67 held-out patients. The [TA comparison](https://rahuldave.com/section-05-ridge-pca-ai/topics/t6/comparison.html) traces a one-patient difference between the two simulations.

## Compare a rehearsal with the worked excursion

Start by asking whether the two notebooks estimated the same quantity. For example, a standardized slope can use a different standard deviation in every bootstrap sample or the same development-sample standard deviation throughout. Even identical patient draws then give different numbers.

When results differ, identify the earliest calculation where they diverge. Reproduce that step with matched inputs, record what accounts for the difference, and keep useful alternative approaches in the full notebook. If the learner found a better check, add it to a corrected instructor reference and preserve the first version.

## Run section day

A section with six teams can choose six of the seven excursions. For a 60-minute section, allow eight minutes for the shared opening, seven minutes per team, and ten minutes for discussion. Each team gets five minutes to present and two for questions. The TA can use part of the shared opening for the [five-minute T4 prompting demonstration](https://rahuldave.com/section-05-ridge-pca-ai/presentations/student-01/ta-demo/index.html). Its presenter notes give the timing and say when to pause for a prediction.

To adapt a presentation for another class, start with its [editable slide Markdown](https://github.com/rahuldave/section-05-ridge-pca-ai/tree/main/presentations/student-source). The team files identify their figures by name. Each presentation's sources link on the collection page gives the corresponding notebook cell IDs.

Ask the presenter which result changed the team's answer. Ask a second team member to point to the cell behind that result. A third can explain what the analysis leaves uncertain. For example, detecting a change in a cholesterol slope and choosing a model for prediction require different evidence.

Use the worked excursion to judge the evidence the team produced. The number of prompts depends on the student and the investigation. Teachers who want the exact questions and answers can download the [saved prompt records](https://github.com/rahuldave/section-05-ridge-pca-ai/tree/main/sol). Each record identifies the corresponding cells in the full notebook. A team should be able to explain its question, reproduce its main comparison, defend its conclusion, and name a limitation. Keep the checked notebooks for the TA's later notebook wiki.
