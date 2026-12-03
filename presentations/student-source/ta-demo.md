## How do you tell which work the student did? {#question .hero-title}

A team asks whether 55 additional terms help predict diabetes progression. Their tutor is available throughout. What would you look for in their notebook?

[Follow one question from T4 through a patient calculation, an unexpected result and a check the student designed.]{.key}

::: notes
Five-minute TA demonstration. Spend about 30 seconds here. Ask the room to look for a moment where the learner makes a decision independently of the reply. The full T4 notebook is available beside the starter.
:::

## Start with two columns the class already knows {#opening-prompt}

> With bmi and bp alone, what columns would a degree-two expansion give me if my regression already fits an intercept?

The tutor named BMI, blood pressure, their squares and their product. The student ran the expansion and checked **one actual row**. For patient 188, BMI 26.1 times blood pressure 109 gave **2,844.9** in the product column.

::: notes
The slide quotes the learner's first prompt. Give the audience a few seconds to name the five columns before showing the reply or reading the arithmetic. The learner's next Markdown cell explains how to read that product.
:::

## A prediction from the student creates the next question {#rank}

The learner counted ten original terms, ten squares and 45 pairwise products. The expansion gives **65 columns**. Would all 65 carry different information?

> What one NumPy calculation can compare the number of expanded columns to their number of independent directions, with the intercept handled separately?

The tutor suggested matrix rank. The learner found **rank 64** and checked why. Squaring the binary sex column reproduced it exactly.

::: notes
About 50 seconds. Ask a student to guess what the repeated column might be. The student starter ends after the rank check. Teams now have a concrete observation on which to base a new question.
:::

## A better training score gave the team a reason to check other patients {#validation}

![Across all five validation folds, expanded OLS lost R². The near-zero changes for ridge and lasso depend on the fold.](assets/notebook/t4-folds.png){.ds-fit .zoomable}

On the first fold, OLS training R² rose from **0.528 to 0.624**, while validation R² fell from **0.496 to 0.484**. The student generalized the first-fold code to check all five.

::: notes
About 45 seconds. Have the class read the sign before discussing the magnitude. One surprising fold gave the learner something to investigate. The team eventually chose OLS on the original ten measurements.
:::

## Could two different coefficient lists make the same predictions? {#student-check .code-walkthrough data-step-summary="match"}

:::: {.two-col}
::: {}
```{.python data-steps="1-2|3-4" data-step-indices="1|2" data-line-matches="1-2:pool|3-4:check"}
pooled_slopes["sex"] += pooled_slopes["sex^2"]
pooled_slopes["sex^2"] = 0
prediction = intercept + z_valid @ pooled_slopes
gap = np.max(np.abs(prediction - original))
```
:::
::: {}
[The learner put the combined slope on one of the duplicate columns. Predict what this will change.]{.fragment data-match="pool" data-fragment-index="1"}

[The largest change on fold one's held-out patients was about $1.4\times10^{-14}$ points.]{.fragment data-match="check" data-fragment-index="2"}
:::
::::

::: notes
About 60 seconds, with a pause before the second step. The tutor had helped match coefficient names. The learner chose this equivalence check, then wrote a function to repeat it. This short excerpt names the existing intercept and original predictions for readability.
:::

## Keep the learner's improvement in the instructor reference {#conclusion}

The full-development fit listed **13 nonzero columns**. Combining the duplicate produced **12 distinct terms** with the same fitted predictions to numerical precision.

The TA can now ask students to explain both counts. The corrected reference adds the check beside the original coefficient list. The student's full notebook keeps the path that led to it.

::: notes
About 40 seconds. The largest change across 331 development predictions in the corrected reference was 5.68 times 10 to the minus 14. The count describes this fit. Several other selected interaction terms also involve sex.
:::

## What to listen for on section day {#concepts}

**Which question did your team ask?** A good opening prompt leaves one next step the student can actually try.

**What did you check?** Ask for the cell, the units and the observed result.

**What changed your mind?** Look for an interpretation, a follow-up calculation and a decision the student can defend.

::: notes
About 35 seconds. Give students the starter and keep the full dialogue as a model for the teaching team. Grade the reasoning in the notebook and presentation. The number of exchanges depends on how the investigation develops.
:::
