# T5. Give every bootstrap slope the same cholesterol unit

The first bootstrap draw gives an adjusted total cholesterol (S1) slope of −58.61 points per draw standard deviation (SD). In the development patients' units the same fit gives −59.57 points. The draw SD is 35.26 mg/dL and the development SD is 35.84 mg/dL. The unit changes because resampling changes which cholesterol values appear and how often. [Full learner notebook](../notebooks/section05_t5_hypotheses_source_ai_01.ipynb)

The original TA exercise asked students to save the slopes from a standardized fit on each resample. Its worked loop converted each slope back to points per development SD. The corrected exercise now explains how to do that conversion. On the same 3,000 draws the two procedures give different 95% percentile intervals.

| Unit for each S1 slope | Lower limit | Upper limit |
|---|---:|---:|
| One SD of S1 in that draw | −74.40 | +16.39 |
| One SD of S1 across the 331 development patients | −74.24 | +16.28 |

Both intervals include zero. Reporting one fixed cholesterol difference makes the progression-point changes comparable across draws. [Authored reference](../outputs/section05_t5_hypotheses_source_reference_02.ipynb) and [corrected reference](../outputs/section05_t5_hypotheses_source_reference_03.ipynb)

## What the shuffles change

The learner measured the relationships that each shuffle disturbed. In the first outcome shuffle, the correlation between BMI and progression moved from 0.588 to −0.013. In the first S1 shuffle, the other nine predictors left 96.65% of S1 variation unexplained. They left 1.62% in the observed design. The new reference puts both calculations next to the shuffle experiments and keeps their random draws in the original order.

None of the 1,000 S1 shuffles produced a slope as large in magnitude as the observed one. Counting the observed arrangement gives a plus-one tail fraction of 1/1,001. The narrow shuffle distribution comes from a design in which cholesterol has much more independent variation. For the adjusted slope, the original conditional test keeps the observed design and gives a two-sided p-value of 0.165. [Comparison with the learner](t5-source-comparison-01.md)

## Reproduce the correction

Run these commands in the Section 5 directory. Choose a fresh directory inside `work/` for each replay.

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t5-source-correction-01.plan.json \
  --work-dir work/t5-source-correction-reproduction
```

The plan identifies the original exercise, the new checks and the learner cells behind them. The runner compares every original code output with its counterpart in the corrected notebook. [Change plan](t5-source-correction-01.plan.json) and [execution receipt](t5-source-correction-01.json)
