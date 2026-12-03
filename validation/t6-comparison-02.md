# T6 code-focused rehearsal and reference comparison

The completed [interval notebook](../notebooks/section05_t6_intervals_ai_02.ipynb) demonstrates the requested division of work. The tutor supplies small code and implementation hints. The learner writes the statistical targets, assumptions, synthesis, and conclusion. The fitted-mean and individual-outcome intervals remain separate throughout.

The [HTML reading copy](../outputs/section05_t6_intervals_ai_02.html) labels learner questions, tutor replies, and learner synthesis. It preserves 12 actual exchanges, eight live interim syntheses, the first attempts, and a checked learner-written refactor. The supplied opening scaffold and first code question were retained, with an explicit instruction to keep tutor help focused on implementation. No student excerpt has been stripped.

## What the tutor did and what the learner wrote

The requests concern aligned row selection, fresh fitting, bootstrap positions, stacked arrays, quantile axes, residual arrays, grouping, residual sampling, covariance syntax, inclusion masks, bin edges, and sorting. None asks the tutor to explain a statistical target, interpret a result, or draft the conclusion. The replies give bounded snippets and brief syntax or shape checks.

The learner's Markdown supplies the reasoning before later code requests. The first note defines the two targets and fixes the training boundary. After a first bootstrap moves row 330's prediction from 172.296 to 165.282, the learner explains why the movement describes fitting uncertainty. That observed calculation motivates a reusable helper, whose prediction matches the first attempt with zero difference.

Later syntheses connect the actual mean interval, residual-spread table, variance arithmetic, and held-out outcomes. The learner explains the pooling assumption before requesting residual-sampling code. The learner also states what held-out inclusion can measure before asking for a Boolean mask. Every interim synthesis is present in the raw UI capture before a later actual request; the texts remain unchanged.

## Evidence from the investigation

The first saved development fold supplies 264 training patients and 67 held-out patients. Existing row 330 is fixed before its outcome is inspected. All 500 bootstrap refits resample matched training pairs and refit scaling. The residual pool contains centered training residuals only.

For row 330, the fitted-mean interval is [149.77, 192.08], with width 42.31. Adding sampled residuals gives [63.53, 273.46], with width 209.93. The variance check verifies 122.562 + 3105.852 + 24.829 = 3253.242. The terms are fitted-mean variance, sampled-error variance, twice their finite-simulation covariance, and total individual-draw variance.

The raw training residual SDs across four equal-count fitted-value bins are 32.665, 57.382, 59.774, and 59.358. Each bin contains 66 patients. The learner records that one pooled distribution may describe inputs unevenly. A residual plot does not determine whether the pattern comes from changing noise, mean-model error, or sampling variation.

The prediction intervals include 63 of 67 held-out outcomes, or 94.0%. Median widths across those inputs are 41.11 for mean intervals and 204.57 for prediction intervals. Row 330's actual outcome, 244, lies outside its mean interval but inside its prediction interval. That observation does not assess coverage for its unknown conditional mean.

The training-defined held-out groups have sizes 12, 22, 19, and 14, with one missed prediction in each. Those small groups do not establish conditional calibration. The plotted bands join separate pointwise intervals for readability; they are not a simultaneous coverage statement.

## Agreement and differences from reference 01

Both notebooks use the same first fold, ten predictors, OLS recipe, 500 training bootstraps, and patient order. Every fitted-mean draw vector and every mean-interval endpoint matches the reference within the saved tolerances.

Their residual constructions differ. The learner uses an unscaled centered pool and a separate generator with saved seed 109. Reference 01 multiplies the centered pool by sqrt(264/253), or 1.021508, and draws residuals from the bootstrap generator after the 500 training draws. The reference correction adjusts average fitted-residual variance under the working OLS model. It does not repair mean-model bias or make changing conditional noise constant.

| Quantity, across the same 67 inputs | Dialogue | Reference 01 |
|---|---:|---:|
| Mean width of mean-response intervals | 41.071 | 41.071 |
| Mean width of prediction intervals | 205.004 | 210.156 |
| Observed outcomes inside prediction intervals | 63/67 | 66/67 |

The comparison table uses mean widths for both recipes. The learner's main report uses median widths, as stated there. The learner had already identified fitted-residual shrinkage as a limitation but did not apply the reference's scale correction. The implementation correctly follows its stated approximate construction.

A controlled replay matches both the reference scale factor and its generator state. It reproduces the entire reference individual-draw matrix, interval endpoints, and inclusion flags. The following check then changes one component at a time while keeping all fitted means fixed.

| Residual draws | Pool scale | Mean prediction-interval width | Outcomes inside |
|---|---|---:|---:|
| Separate seed 109 | Unscaled | 205.004 | 63/67 |
| Separate seed 109 | OLS scale correction | 209.093 | 64/67 |
| Continued bootstrap seed 12345 | Unscaled | 205.986 | 65/67 |
| Continued bootstrap seed 12345 | OLS scale correction | 210.156 | 66/67 |

Both generator arrangements provide independent random residual draws. Using a continued generator does not itself create leakage. The different generator states change the finite Monte Carlo realization. The table separates that variation from the scale correction and does not establish which recipe has better future coverage. The learner's interval recipe stayed fixed during held-out assessment.

## What the code-focused workflow makes visible

The tutor's hints helped implement the learner's choices without supplying the substantive explanations. Shape checks kept patient columns aligned; the quantile-axis question prevented pooling all patients into one interval. The helper parity check retained a concrete link between the first attempt and repeated refits.

Statistical choices still belonged to the learner. In particular, centering a residual array and deciding whether to correct its scale are different tasks. The implementation-only request settled the former. The benchmark comparison exposed the latter. If a class requires exact reproduction, its instructions should state the residual-scale and random-stream recipe explicitly. For exploration, students should record those choices and the limits of the resulting intervals.

## Verified improvements in reference 02

The [revised worked reference](../notebooks/section05_t6_intervals_reference_02.ipynb) retains its original scale correction, random stream, interval matrices, and aggregate summary. It adds the learner's raw-residual diagnostic and training-defined subgroup inclusion check. The width/inclusion bar figure is replaced by the residual diagnostic, keeping three investigation figures.

The two target distributions now use identical bins and scales. Their illustration uses row 330 to match the learner, while the original reference's row-103 illustration remains preserved in reference 01. The held-out plot identifies pointwise intervals and marks missed outcomes. Changing the displayed patient changes no aggregate result.

The reference retains observed-outcome inclusion for mean intervals only as a labelled target-mismatch diagnostic. Neither notebook treats it as coverage of an observed true mean.

## Execution and numerical checks

Both new notebooks replayed through nbconvert in the locked Python 3.13.3 environment. Each has the exact twenty-cell core source prefix and five embedded figures, including three investigation figures. No cell produced an error or stderr output. Every tutor reply, pair identity, and order survived unchanged. The largest code hint contains ten lines, meeting the saved ceiling.

Independent raw-design least squares reproduced all 500 bootstrap prediction vectors within 4.6e-12 points. All fitted scalers matched the corresponding training draws. Predictor rank was ten in every refit; the intercept-augmented training design had rank eleven.

The checks also reproduced the training residual pool, added-error array, quantiles, inclusion flags, grouped counts, and sorted patient identities. The variance-addition identity passed for all 67 input columns. The controlled reference replay reproduced the remaining recipe differences. These checks verify implementation, not the statistical assumptions or future calibration.

The [JSON receipt](t6-comparison-02.json) records hashes, live synthesis positions, prompt topics, the refactor check, controlled comparisons, and independent numerical evidence. All original source and data hashes passed. All six new investigation figures were visually inspected for labels, common scales, target distinctions, and aligned patient displays.

The small held-out fold, finite simulation, possible mean-model error, and pooled-error assumptions limit the evidence. The reserved 111 test patients remain unused.
