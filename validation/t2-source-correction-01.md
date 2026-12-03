# T2: fitted variation and the component-count curve

The [corrected TA reference](../outputs/section05_t2_directions_source_reference_03.ipynb) adds two checks from the completed learner notebook. One compares predictor variance with each direction's contribution to variation in fitted OLS predictions. The other displays the existing principal component regression (PCR) tuning curve before the final prediction decision.

The revision retains all 80 authored cells in order. Two Markdown cells have narrow wording changes that distinguish predictor spread from outcome signal and predictive performance. The other 78 passages and all 36 authored code outputs remain unchanged.

## What the checks show

PC4 accounts for 9.703% of predictor variance and 27.898% of fitted OLS variance. PC10 accounts for 0.083% and 0.521%, despite its absolute OLS slope of 44.507. The calculation uses the existing singular value decomposition and OLS coefficients. Its identity check sums the orthogonal contributions and compares the total with the variance of the fitted predictions.

The predictor variance column uses total variance across the ten standardized predictors. The fitted OLS variance column uses total variance of the fitted OLS predictions. Both columns describe the development fit. They do not identify population signal or measure prediction on new patients. A direction's sign can reverse without changing its contribution.

The existing PCR search supplies mean tuning-fold R² for every component count. The score rises from 0.35121 at three components to 0.48456 at four. Seven gives the highest score, 0.49516. The score also rises from 0.48839 at nine to 0.49051 at ten. A thin direction can help in this comparison, so inspect the curve before judging its effect.

The curve chooses the final development setting. The nested outer comparison repeats tuning inside each outer training set and supports the provisional prediction choice. That comparison remains unchanged, with mean outer RMSE 54.7905 for PCR, 54.9050 for OLS, and 55.1409 for ridge. The small PCR advantage varies across five overlapping folds.

## Public evidence

- [Completed learner notebook](../notebooks/section05_t2_directions_source_ai_01.ipynb) keeps the native questions, replies, executed attempts, and full-precision result record.
- [Authored reference 02](../notebooks/section05_t2_directions_source_reference_02.ipynb) and its [executed output](../outputs/section05_t2_directions_source_reference_02.ipynb) preserve the comparison baseline.
- [Change plan](t2-source-correction-01.plan.json) gives exact cell edits, teaching reasons, learner evidence IDs, and input hashes.
- [Correction receipt](t2-source-correction-01.json) records active hashes, figures, and preservation checks.
- [Correction runner](../scripts/correct_source_reference.py) assembles, executes, and checks the revision.

## Reproduce the correction

From the Section 5 repository, run:

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t2-source-correction-01.plan.json \
  --work-dir work/t2-source-correction-reproduction
```

Use a fresh work directory for each run. The command stages and executes the revision without replacing published files.

The correction reuses the original data and existing fits. The additions need no new search. The report checks the common prefix, retained passages, and authored outputs. Execution metadata can differ. The runner records a new output file hash and compares displayed values and images.
