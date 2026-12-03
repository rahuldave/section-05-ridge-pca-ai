# T5 learning rehearsal and reference comparison

The completed [conditional-hypotheses notebook](../notebooks/section05_t5_hypotheses_ai_02.ipynb) separates patient-resampling uncertainty, a conditional S1 test, and a global outcome-shuffle reference. The S1 slope is imprecise. The conditional p-value of 0.16494 and global-reference tail probability of 0.32284 answer different questions.

The [HTML reading copy](../outputs/section05_t5_hypotheses_ai_02.html) labels learner questions, tutor replies, and learner synthesis. It preserves 14 actual exchanges, eight live synthesis cells, the first code attempts, and a checked learner-written refactor. No student excerpt has been stripped from the notebook.

## How the learner synthesized the evidence

The learner wrote the synthesis in the live notebook before the next requests. The opening note connects the core's positive marginal S1 correlation with its negative partial slope and identifies the missing uncertainty range. After one bootstrap, another note cites the displayed conversion, -58.605 / 35.264 × 35.845 = -59.570. It explains the remaining slope movement after putting both fits in common units.

That first calculation motivated the learner's `fit_s1` helper. It refits the same ten-predictor pipeline and returns S1 in original development-SD units. A separate check reproduces the manual first result with an absolute difference of zero. The later bootstrap and shuffle loops reuse the helper, retaining the original attempt and the reason for the refactor.

After the bootstrap, the learner connects the wide interval with the point estimate and explains why resampling observed pairs does not impose a zero-slope null. Later notes use the covariance arithmetic, restricted-fit RSS difference, and first-shuffle correlation table to choose the next comparison. The final interim note connects the two tail probabilities with the core's validation R². The notes express the learner's reasoning between requests rather than only summarizing at the end.

The raw UI capture preserves the original notes and exchanges. Three vague demonstratives in the authored notes were clarified afterward. No numbers or reasoning changed. Every interim synthesis retains its cell identity and appears before a later actual request.

## A real tutor error and its correction

The tutor correctly wrote the covariance formula with the residual variance included, but then ambiguously suggested multiplying a diagonal square root by the residual SD. The learner asked whether that would count the variance factor twice. The tutor acknowledged the mistake and corrected it. Both replies remain in the notebook.

The learner's next calculation uses the corrected rule. The S1 covariance diagonal is 551.248, whose square root is 23.479. The design rank is 11, giving 331 minus 11, or 320, residual degrees of freedom. A first-person note points to that arithmetic and explains why agreement with bootstrap SD 23.115 does not establish the error assumptions.

## What the calculations show

The 2,000-draw patient bootstrap gives a 95% percentile interval of [-74.18, 14.69] for the full-model S1 slope. It refits scaling and OLS on matched patient rows and keeps the original ten predictors. The interval is a sampling-uncertainty approximation, not a zero-slope null distribution or a posterior probability statement.

Under the linear conditional mean and independent Gaussian errors of common variance, the conditional calculation gives t=-1.39183, 320 degrees of freedom, and p=0.16494. Its 95% t interval is [-78.87, 13.51]. The null constrains S1 alone while leaving the other nine slopes free.

The learner checks that restriction directly. Removing S1's term increases RSS from 948156.617 to 953896.499. Dividing the increase by the residual variance estimate gives 1.93719, equal to the squared t statistic. The restricted fit still has nonzero BMI, blood-pressure, and S5 slopes.

The first global shuffle changes BMI's outcome correlation from 0.5878 to -0.0135 and S5's from 0.5683 to -0.0554. Code checks preserve the predictor frame, row order, and outcome multiset. The operation changes the other outcome associations too, which contradicts an S1-only interpretation.

Among 2,000 global shuffles, 645 S1 slopes are at least as extreme as observed. The plus-one calculation is 646/2001=0.32284, with approximate Monte Carlo SE 0.01045. It requires outcome exchangeability relative to the fixed predictor matrix under the global null. The operation checks do not establish that assumption.

The statistic remains one partial S1 slope. Its large tail probability is not evidence that every predictor is useless. The core's full-model mean validation R² of 0.4905 can coexist with uncertainty about that slope. The notebook keeps prediction, conditional coefficient inference, and the chosen permutation statistic separate.

## Agreement with reference 01

The original reference uses 200 patient bootstraps and 1,000 outcome permutations. The dialogue uses 2,000 of each, following the tutor's suggestion for the bootstrap and retaining that simulation scale for the shuffle. Both use the same saved seeds and patient data.

| Quantity | Dialogue | Reference 01 |
|---|---:|---:|
| S1 estimate per development SD | -32.6783 | -32.6783 |
| Conditional standard error | 23.4787 | 23.4787 |
| Conditional p-value | 0.16494 | 0.16494 |
| 95% bootstrap percentile interval | [-74.1816, 14.6854] | [-72.2539, 8.3549] |
| Global-reference tail probability | 0.32284 | 0.32168 |

The first 200 dialogue bootstrap slopes reproduce the reference slopes and interval within the saved tolerances. The first 1,000 dialogue shuffle slopes also reproduce the reference values and tail probability. The full-sample-count differences reflect Monte Carlo variation. They do not indicate different inferential targets or an implementation mismatch.

The reference uses a fixed-design least-squares projection for efficient shuffling. The dialogue refits the whole pipeline each time. Their common-prefix agreement verifies the equivalence for this fixed OLS design. The conditional calculations agree independently of the simulation counts.

## Verified improvements in reference 02

The [revised worked reference](../notebooks/section05_t5_hypotheses_reference_02.ipynb) retains the original counts and numerical results. It adds the one-restriction RSS identity and refitted nuisance slopes. Its global-shuffle figure includes the first-shuffle correlation check, and a fitted-pipeline check verifies the projection's first shuffled slope.

The bootstrap figure now marks its percentile endpoints. The conditional t figure shades the observed two-tail area, and the summary reports permutation Monte Carlo SE separately. The text states that an S1-based permutation statistic is not an omnibus detector of all predictive association. The original reference notebook and both original outputs remain unchanged.

## Execution and numerical checks

Both new notebooks replayed through nbconvert in the locked Python 3.13.3 environment. Each has the exact twenty-cell core source prefix and five embedded figures, including three investigation figures. No code cell produced an error or stderr output. All tutor text, order, pair identities, and the real correction survived unchanged. The largest code hint has three lines, below the saved ten-line ceiling.

Independent raw-predictor least-squares fits reproduced all 2,000 bootstrap S1 slopes within 2.7e-12. A separate fixed-design projection reproduced all 2,000 shuffled slopes within 8.9e-13. Scaler means and standard deviations matched the bootstrap patient draws. Every resampled and shuffled predictor fit had rank ten; the intercept-augmented design had rank eleven.

An independent QR calculation reproduced the conditional standard error and interval. Numerical integration of the two t tails reproduced the reported p-value. The restricted-model RSS identity also passed independently. These checks verify implementation and arithmetic; they do not validate the working-model or sampling assumptions.

The [JSON receipt](t5-comparison-02.json) records hashes, counts, synthesis positions, the refactor check, numerical comparisons, and preservation checks. All original source and data hashes passed. All six new investigation figures were visually inspected for labels, units, null definitions, and shaded tail regions.

The calculations use development patients only. Finite simulation, approximate bootstrap coverage, sampling assumptions, and unverified error or exchangeability conditions limit the conclusions. The reserved 111 test patients remain unused, and the results establish no causal effect.
