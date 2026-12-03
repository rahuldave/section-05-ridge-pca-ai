# T1: checking bootstrap simulation precision

The [corrected TA reference](../outputs/section05_t1_conditioning_source_reference_03.ipynb) adds the completed learner's check of percentile endpoints at 1,000 and 3,000 draws. It reuses the reference's existing matched bootstrap arrays. The original 66 cells, their calculations, and their displayed outputs remain in the same order.

The largest observed endpoint movement is 2.142 progression points per S1 development SD. The full S1 interval still crosses zero, the reduced S1 interval stays positive, and the paired difference stays positive. The prediction decision remains full OLS under the lowest observed mean validation RMSE rule. Its mean is 54.905, compared with 55.586 for reduced OLS.

## Why add the check?

The learner first fitted 1,000 matched resamples, then continued the same random generator for another 2,000. The comparison made simulation precision a question students could check. The added reference cells repeat that comparison without fitting more models.

The two estimates share the first 1,000 draws. Their differences describe sensitivity along one saved generator stream. They give neither a bound on simulation error nor evidence of interval coverage. Patient resampling also requires assumptions about the patients' independence and the relevant population. More draws leave those assumptions and the scientific choice of controls unchanged.

## Public evidence

- [Completed learner notebook](../notebooks/section05_t1_conditioning_source_ai_01.ipynb): the full live record with native prompt and reply IDs, executed attempts, and conclusions.
- [Authored reference 02](../notebooks/section05_t1_conditioning_source_reference_02.ipynb) and its [executed output](../outputs/section05_t1_conditioning_source_reference_02.ipynb) preserve the comparison baseline.
- [Change plan](t1-source-correction-01.plan.json): exact insertion, teaching reason, learner evidence cells, and input hashes.
- [Correction receipt](t1-source-correction-01.json): active source and output hashes, figure IDs, and preservation checks.
- [Correction runner](../scripts/correct_source_reference.py): assembly, nbconvert execution, and comparison code.

## Reproduce the correction

From the Section 5 repository, run:

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t1-source-correction-01.plan.json \
  --work-dir work/t1-source-correction-reproduction
```

Choose a fresh work directory for each run. The command stages a new notebook and executes it through nbconvert. It leaves published files in place. The report in that work directory checks the shared prefix, every retained passage, and the displayed outputs of the authored cells.

Execution timestamps and counters can differ between runs, so the complete output file can have a different hash. The runner records the new hash and compares displayed text and image data while allowing execution metadata to differ.
