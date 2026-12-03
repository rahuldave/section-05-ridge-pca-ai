# T4. Why 13 selected columns give 12 distinct terms

The expanded lasso assigns nonzero coefficients to 13 columns on the 331 development patients. Two columns contain exactly the same values. Squaring the binary sex measurement returns its original value for every patient. Scaling these columns also gives identical values. [Authored reference](../outputs/section05_t4_expansion_source_reference_02.ipynb)

The corrected reference shows both ways to read that fit. In the original list, the standardized sex and sex-squared coefficients round to −5.6 and −13.2. The added table sums their unrounded values, giving one slope of −18.80 progression points per standard deviation and 12 distinct terms.

That slope describes the contribution of the two duplicate columns. Other selected terms also involve sex. Reconstructing all 331 fitted values from the new list changes them by at most 5.68 × 10⁻¹⁴ progression points. [Corrected reference](../outputs/section05_t4_expansion_source_reference_03.ipynb)

## What the learner checked

On the first outer training fold, the learner found two nonzero slopes for the same binary measurement. Putting their sum on one column changed the predictions on the held-out patients by at most 1.42 × 10⁻¹⁴ progression points. This check explains why the same fitted values can have different coefficient lists. [Full learner notebook](../notebooks/section05_t4_expansion_source_ai_01.ipynb)

The learner then pooled the two columns in the full-development fit. The corrected reference applies the prediction check to that same fit, next to the original coefficient list. The held-out evidence for choosing a prediction model still comes from the five outer folds. [Comparison with the learner](t4-source-comparison-01.md)

## Reproduce the check

Run these commands from the Section 5 directory. Choose a fresh work directory for each replay.

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t4-source-correction-01.plan.json \
  --work-dir work/t4-source-correction-reproduction
```

The plan identifies the learner cells behind the check. The runner replays revision 03 and compares all 59 authored cells with revision 02, including their displayed text, tables and figures. Execution timestamps can differ between replays. [Change plan](t4-source-correction-01.plan.json) and [correction receipt](t4-source-correction-01.json)
