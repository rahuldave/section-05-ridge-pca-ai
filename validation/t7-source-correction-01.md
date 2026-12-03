# T7. Separate a change of controls from a change of penalty

The original excursion compares two fitted models. One uses ten measurements, and the other drops S4, S5 and S6. Cross-validation also selects different penalties in the two designs. The learner asked what would happen if one ingredient changed while the other stayed fixed. [Authored excursion](../outputs/section05_t7_penalties_controls_source_reference_02.ipynb) and [full learner notebook](../notebooks/section05_t7_penalties_controls_source_ai_01.ipynb)

For ridge, each row of the new table uses one design's weakest principal component. At the full penalty, the full PC10 keeps 12.1% of its OLS slope and the reduced PC7 keeps 49.6%. At the reduced penalty those fractions rise to 65.1% and 93.0%. Choosing a different penalty and changing the spread of the weakest direction can each account for part of the difference between the tuned fits. [Corrected reference](../outputs/section05_t7_penalties_controls_source_reference_03.ipynb)

For lasso, the original full design sets S2 to zero at its selected penalty. Switching only the penalty brings the S2 slope to +4.806. Dropping the controls while keeping the full penalty gives −29.877. Each slope uses progression points per development standard deviation of S2. The reference now shows these calculations and removes an unsupported ranking of the two changes. [TA comparison](t7-source-comparison-01.md)

The audience can read across either table for the effect of changing the penalty in the same design. Read down a ridge column to compare two different weakest directions at the same penalty. Read down a lasso column to compare S2 coefficients after changing which other predictors the model holds fixed. The matched held-out errors in the worked excursion supply the evidence for prediction.

## Reproduce the checks

Run these commands from the Section 5 directory, with a fresh directory for the replay.

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t7-source-correction-01.plan.json \
  --work-dir work/t7-source-correction-reproduction
```

The runner preserves the shared core and checks the displayed values and figures in the original cells. [Change plan](t7-source-correction-01.plan.json) and [execution receipt](t7-source-correction-01.json)
