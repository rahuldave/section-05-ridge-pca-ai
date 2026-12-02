# Review of the six worked references

The six directly authored reference notebooks pass independent statistical and artifact review after the repairs below.
The reviewed files and their exact hashes are recorded in [references-01.json](references-01.json).
The review covers the worked references, rather than the later AI dialogues or student notebooks.

## Verified content and execution

Each reference starts with the identical 20-cell common core from revision 03.
All topic calculations use the existing diabetes patients and leave the final test set reserved.
The original notebooks, data, and historical core remain preserved.

| Topic | Main checks |
|---|---|
| T1. Conditioning | Identical patients and paired bootstrap samples, slopes expressed in fixed development-SD units, and separate VIF and prediction comparisons. |
| T2. Directions | Scaling and PCA inside nested validation, a correctly labeled tuning diagnostic, and correct PCR and ridge directional multipliers. |
| T3. Selection | Nested penalty selection, fixed-penalty bootstrap frequencies, and coefficient movement distinguished from prediction performance. |
| T4. Expansion | Correct 65-column expansion, explicit binary duplication, nested tuning, and training error separated from omitted-row prediction error. |
| T5. Hypotheses | Global target exchangeability distinguished from the conditional S1 null, correct conditional standard errors, and a plus-one permutation tail fraction. |
| T6. Intervals | Fitting and evaluation patients separated, actual-outcome inclusion distinguished from unknown mean-response coverage, and residual-resampling assumptions stated. |

An independent partial-regression calculation reproduces T5's conditional p-value of 0.164940289.
All six source, executed-notebook, and HTML hashes match the receipt.
The executed code matches its canonical source, every code cell completed, and each notebook contains five figures.
No error outputs or convergence warnings remain.

The revision 03 integration changes two shared Markdown sentences and the revision metadata.
Its seven code cells are identical to revision 02, and all six reference source, output, and HTML hashes were checked again after the prefix update.
The updated core also replaces the obsolete simulated-null promise with the conditional OLS calculation on the existing patients.

## Repairs confirmed

The first T4 run contained substantial Lasso convergence warnings.
It was rerun with a 0.1 to 10 penalty grid, a seeded randomized solver, and a 300,000-iteration limit.
The repaired output has no convergence warnings, and the runner now rejects them.

T1's heading now correctly describes different conditioning sets on identical patients.
The planning page no longer requests synthetic comparisons.
T3's explanation and table now refer to the coefficient movement actually calculated, alongside cross-validated prediction performance.
The planning page and references use the same three-figure investigation scope.

## Scope and limits

The parent separately inspected the six investigation-figure contact sheets.
The statistical and artifact checks here are independent of that visual inspection.
Equal preparation time has not been established, and the interval and testing results retain their stated assumptions.
This review makes no claim about completed AI conversations, student copies, or a published update.
