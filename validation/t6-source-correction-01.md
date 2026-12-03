# T6. How the residual draws change a prediction interval

For patient 330, the worked reference and the learner both estimate mean progression at 172.30. Their 95% bootstrap interval for that mean runs from 150.58 to 193.79. To predict the patient's own progression, both add a sampled training residual to each bootstrap fit. [Authored reference](../outputs/section05_t6_intervals_source_reference_02.ipynb) and [full learner notebook](../notebooks/section05_t6_intervals_source_ai_01.ipynb)

The reference draws one residual per fit and adds it to every patient. The learner draws a separate residual for each patient within each fit. The corrected reference runs both calculations on the same 67 validation patients. It reuses the 1,000 bootstrap fits and the original training residuals. [Corrected reference](../outputs/section05_t6_intervals_source_reference_03.ipynb)

| How each bootstrap fit uses residuals | Patient 330, individual interval | Observed outcomes inside |
|---|---:|---:|
| One residual for all patients | 63.53 to 277.81 | 65 of 67 |
| One residual per patient | 57.46 to 272.35 | 64 of 67 |

## Why do the endpoints differ?

For a single patient, both simulations draw from the same pool of residuals. With seed 0, the order of the draws determines which residuals reach that patient. The two simulations give different estimates of the percentiles after 1,000 draws.

For several patients together, the first simulation gives everyone the same error within a fit. The second draws independent errors conditional on that fit. Predictions still share uncertainty in the fitted mean function. Each reported interval applies to one patient at a time.

The two procedures differ on one observed outcome. Row 363 had a progression of 58. Its outcome falls inside the first interval. The second interval starts at 58.20. Neither overall inclusion count establishes 95% coverage at a particular patient profile. [Comparison with the learner](t6-source-comparison-01.md)

## Reproduce the comparison

Run these commands from the Section 5 directory. Choose a fresh work directory for each replay.

```sh
make setup
uv run --locked python scripts/correct_source_reference.py \
  --plan validation/t6-source-correction-01.plan.json \
  --work-dir work/t6-source-correction-reproduction
```

The change plan identifies the learner cells that prompted the comparison. The runner checks the 23 shared core cells, every authored passage and the original displayed outputs. Execution timestamps may differ between replays. [Change plan](t6-source-correction-01.plan.json) and [correction receipt](t6-source-correction-01.json)
