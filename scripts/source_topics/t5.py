"""Restore the master's two shuffle experiments, then test a conditional slope."""

from __future__ import annotations


def build(excerpt):
    excerpt.take(189)
    excerpt.add("markdown", """**Investigation.** The full OLS fit gives total cholesterol a negative slope. Compare what the two shuffle experiments change, then ask which calculation can test a zero S1 slope with the other nine predictors in the model.""")
    excerpt.take(190, replacements={
        "Which of the two tests keeps the predictors' relationships with each other intact, which is what holding the other columns fixed requires?":
            "Which shuffle keeps the predictors' relationships with each other intact?",
        "so the observed value looks extreme; but that only rejects a model in which total\ncholesterol and LDL are unrelated. The first test is the one that asks about <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">s1</code> with the\nother columns held fixed.":
            "so the observed slope looks extreme against that reference. The second shuffle is a diagnostic: it creates a different design. Keeping the predictors intact in the first shuffle preserves their collinearity, but destroys every association with the outcome. Neither shuffle tests a single zero S1 slope while allowing the other slopes to remain nonzero.",
    }, reason="Repairs the appendix's interpretation of the two shuffle references.")
    excerpt.take(191, replacements={"ols_coefs[": "ols_coefs_full["}, reason="Use the named development coefficients in the restored core.")
    for number in (192, 193):
        replacement = {
            192: ("fit(X_dev, shuffled_y))", "fit(X_dev, shuffled_y), FULL)"),
            193: ("fit(X_dev, rng.permutation(y_dev.to_numpy())))", "fit(X_dev, rng.permutation(y_dev.to_numpy())), FULL)"),
        }[number]
        excerpt.take(number, replacements=dict([replacement]), reason="Pass the original coefficient helper its column names.")
    excerpt.take(194)
    excerpt.take(195, replacements={"fit(X_shuffled, y_dev))": "fit(X_shuffled, y_dev), FULL)"}, reason="Pass the original coefficient helper its column names.")
    excerpt.take(196, replacements={
        '"s1 column shuffled"': '"s1 column shuffled (design diagnostic)"',
        'title=f"null distribution, {label}"': 'title=label',
        'xlabel="coefficient on s1 under the null"': 'xlabel="coefficient on s1 in shuffled fits"',
    }, reason="Label the S1 shuffle as a diagnostic and distinguish the two reference distributions.")

    excerpt.add("markdown", r"""### Extension: test S1 while the other slopes stay free

The target shuffle preserved cholesterol's overlap with LDL. It nevertheless removed the other predictors' outcome associations. The S1 shuffle changed the overlap itself. To answer the conditional question, use the standard OLS test of just one restriction, $H_0:\beta_{S1}=0$.

Under independent, Gaussian errors of common variance around the linear mean, use the fitted S1 slope divided by its standard error. The other nine slopes are free in both the fitted and restricted models.""")
    excerpt.add("code", """from scipy.stats import t as t_distribution

standardized = StandardScaler().fit_transform(X_dev[FULL])
design_matrix = np.column_stack([np.ones(len(standardized)), standardized])
response = y_dev.to_numpy()
beta, _, rank, _ = np.linalg.lstsq(design_matrix, response, rcond=None)
residual = response - design_matrix @ beta
rss = residual @ residual
residual_df = len(response) - rank
s1_position = FULL.index("s1") + 1
covariance = (rss / residual_df) * np.linalg.inv(design_matrix.T @ design_matrix)
s1_se = np.sqrt(covariance[s1_position, s1_position])
np.testing.assert_allclose(beta[s1_position], observed, atol=1e-9)
t_observed = observed / s1_se
conditional_p = 2 * t_distribution.sf(abs(t_observed), residual_df)
critical = t_distribution.ppf(0.975, residual_df)
conditional_limits = (observed - critical * s1_se, observed + critical * s1_se)

restricted_x = np.delete(design_matrix, s1_position, axis=1)
restricted_fit = np.linalg.lstsq(restricted_x, response, rcond=None)[0]
restricted_residual = response - restricted_x @ restricted_fit
partial_f = (restricted_residual @ restricted_residual - rss) / (rss / residual_df)
np.testing.assert_allclose(partial_f, t_observed ** 2, rtol=1e-10)

global_tail = int((np.abs(null_shuffled_target) >= abs(observed)).sum())
global_p = (1 + global_tail) / (1 + n_permutations)
print(f"Conditional S1 slope: {observed:.2f} (SE {s1_se:.2f})")
print(f"t({residual_df}) = {t_observed:.3f}, two-sided p = {conditional_p:.3f}")
print(f"Conditional 95% interval: [{conditional_limits[0]:.2f}, {conditional_limits[1]:.2f}]")
print(f"Target shuffle: {global_tail}/{n_permutations}, plus-one tail fraction {global_p:.3f}")
print(f"Restricted-fit F = {partial_f:.3f}, which agrees with squared t.")""")
    excerpt.add("code", """t_grid = np.linspace(-4, 4, 401)
density = t_distribution.pdf(t_grid, residual_df)
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(t_grid, density, color="#394A57")
ax.fill_between(t_grid, density, where=np.abs(t_grid) >= abs(t_observed), color="#C66B32", alpha=0.45)
ax.axvline(t_observed, linestyle="--", color="#963F19", label=f"Observed t = {t_observed:.2f}")
ax.set(xlabel="t statistic under a zero S1 slope", ylabel="Density", title="The conditional S1 test leaves the other slopes unrestricted")
ax.legend()
plt.show()""")
    excerpt.add("markdown", """### What we would report

Report the negative fitted association and its uncertainty. On these development patients, the conditional estimate is −32.68 points per development standard deviation of S1, with a 95% t interval from −78.87 to +13.51 and a two-sided p-value of 0.165. The data leave zero and both signs plausible under the working model. Use this test for the conditional question. The outcome shuffle's 0.322 tail fraction comes from a different null.

- **Size and precision.** A sizable fitted coefficient can have a wide interval.
- **Scope of a null.** Shuffling outcomes tests exchangeability across the full predictor matrix. Shuffling S1 also changes collinearity. The conditional t test leaves the other slopes free.
- **Check the question before the p-value.** A result about one slope cannot settle full-model prediction or establish that total cholesterol protects patients.""")
