# T3: which serum measurements survive together?

The [corrected TA reference](../outputs/section05_t3_selection_source_reference_03.ipynb) adds four joint S1/S2 selection categories to the original 200-draw exercise. The counts distinguish substitution from simultaneous retention. The earlier marginal frequencies gave the survival rate for each measurement separately.

The revision keeps the same draws, fits, fixed penalties, and exact-nonzero selection rule. Two added lines retain each model's masks before the original loop moves to the next model. The new table reads those masks without fitting another model. The original 90 cells remain in order, with their displayed outputs preserved.

## Read the joint counts

| Pattern in 200 matched draws | Lasso | Elastic net |
|---|---:|---:|
| S1 only | 130 | 7 |
| S2 only | 32 | 9 |
| Both | 22 | 183 |
| Neither | 16 | 1 |

Lasso keeps exactly one measurement in 81% of draws. Elastic net keeps both in 91.5%. Each method uses its own fixed development penalty. Those frequencies describe the fitted representations under this resampling recipe. They give no probability of a zero population effect or evidence of biological importance.

The prediction comparison is unchanged. OLS has the lowest observed mean outer RMSE, 54.905, compared with 55.109 for lasso and 55.088 for elastic net. More frequent joint retention did not give elastic net the lowest error in this comparison.

## Keep the solver recipes distinct

The TA reference uses tolerance `1e-4` and counts exact nonzeros. The learner uses tolerance `1e-7` and selects coefficients whose absolute value exceeds `1e-6` progression points per original development SD. The two recipes give the same four category counts for the first 200 draws. Their fitted coefficients and validation errors differ slightly, so each notebook keeps its own numbers.

The learner also extends the experiment to 3,000 draws. Lasso retains both measurements in 236, and elastic net in 2,694. Those counts belong to that larger learner run. Its saved output reports no nonzero coefficient below the stated cutoff. The corrected TA reference keeps its 200-draw scope.

## Public evidence

- [Completed learner notebook](../notebooks/section05_t3_selection_source_ai_01.ipynb) preserves the native questions, replies, 200-draw pilot, larger extension, and final result record.
- [Authored reference 02](../notebooks/section05_t3_selection_source_reference_02.ipynb) and its [executed output](../outputs/section05_t3_selection_source_reference_02.ipynb) preserve the comparison baseline.
- [Change plan](t3-source-correction-01.plan.json) gives the exact mask-retention edits, new cells, evidence IDs, and input hashes.
- [Correction receipt](t3-source-correction-01.json) records active hashes, figures, and output comparisons.
- [Correction runner](../scripts/correct_source_reference.py) assembles, executes, and checks the revision.

## Reproduce the correction

From the Section 5 repository, run:

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t3-source-correction-01.plan.json \
  --work-dir work/t3-source-correction-reproduction
```

Use a fresh work directory for each run. The command stages and executes the correction without replacing published files. The report checks the shared prefix, retained passages, and authored outputs. It records a new output file hash while allowing execution metadata to differ.
