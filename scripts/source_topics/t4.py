"""Build the wider-design topic from the original Section 5 appendix."""

from typing import Any


def build(
    excerpt: Any,  # Source-preserving notebook excerpt builder.
) -> None:
    """Preserve the appendix and add matched, training-only validation controls."""
    excerpt.add(
        "markdown",
        """# T4. The original wider-design appendix

The original Appendix 2 supplies the questions, expansion code, and worked
comparisons below. The marked repairs put the entire expansion and scaler inside
each penalty-search fold. A marked final addition compares degree one and degree
two for the same fitting method before deciding whether extra terms help.
""",
    )
    excerpt.add(
        "code",
        """from sklearn.base import clone
from sklearn.linear_model import Lasso, LassoCV, Ridge, RidgeCV
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from IPython.display import Markdown

predictors = list(FULL)
kfold = KFold(n_splits=5, shuffle=True, random_state=0)
for (saved_train, saved_valid), (actual_train, actual_valid) in zip(
        CV_SPLITS, kfold.split(X_dev), strict=True):
    np.testing.assert_array_equal(saved_train, actual_train)
    np.testing.assert_array_equal(saved_valid, actual_valid)
""",
    )
    excerpt.take(98)
    excerpt.add(
        "code",
        """# Same lasso grid as the original Part 6 prerequisite.
lasso_alphas = np.logspace(-3, 2, 120)
""",
    )
    for cell_number in range(167, 175):
        excerpt.take(cell_number)
    excerpt.take(175, replacements={"cv=kfold": "cv=CV_SPLITS"})
    for cell_number in (176, 177):
        excerpt.take(cell_number)
    excerpt.take(
        178,
        replacements={
            'build ridge and lasso with the same <code style="background:rgba(0,0,0,0.06); color:#1F2937;">RidgeCV</code> and <code style="background:rgba(0,0,0,0.06); color:#1F2937;">LassoCV</code> calls as before.':
                'build ridge and lasso with <code style="background:rgba(0,0,0,0.06); color:#1F2937;">GridSearchCV</code> around each complete pipeline so every inner fold refits its expansion and scaler.',
        },
    )
    excerpt.take(179)
    excerpt.add(
        "markdown",
        """**Added validation repair.** The source's internal RidgeCV and LassoCV
would reuse an expansion/scaler fitted outside their inner folds. Here the search
wraps the complete pipeline. The saved five outer folds score the whole search.

The ridge endpoints are retained, with twelve candidates per method for this
explicitly bounded nested comparison. The original lasso endpoint 0.001 did not
converge in 100,000 iterations on the expanded development fit. The nested lasso
grid therefore uses original candidates at least 0.1; the full source grid remains
above. This bounds the comparison and changes its search recipe explicitly.

The grids and their sizes are printed.
Ridge retains its original mean-R2 selection rule and lasso retains mean squared error.
""",
    )
    excerpt.add(
        "code",
        """nested_ridge_alphas = ridge_alphas[np.linspace(0, len(ridge_alphas) - 1, 12, dtype=int)]
nested_lasso_candidates = lasso_alphas[lasso_alphas >= 0.1]
nested_lasso_alphas = nested_lasso_candidates[
    np.linspace(0, len(nested_lasso_candidates) - 1, 12, dtype=int)]
display(pd.DataFrame({"ridge alpha": nested_ridge_alphas,
                      "lasso alpha": nested_lasso_alphas}))
""",
    )
    excerpt.take(
        180,
        replacements={
            "expanded_ridge = make_pipeline(PolynomialFeatures(2, include_bias=False), StandardScaler(),\n                               RidgeCV(alphas=ridge_alphas, cv=kfold))":
                "expanded_ridge = GridSearchCV(make_pipeline(\n"
                "    PolynomialFeatures(2, include_bias=False), StandardScaler(), Ridge()),\n"
                "    {\"ridge__alpha\": nested_ridge_alphas}, cv=kfold,\n"
                "    scoring=\"r2\")",
            "expanded_lasso = make_pipeline(PolynomialFeatures(2, include_bias=False), StandardScaler(),\n                               LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=100_000))":
                "expanded_lasso = GridSearchCV(make_pipeline(\n"
                "    PolynomialFeatures(2, include_bias=False), StandardScaler(),\n"
                "    Lasso(max_iter=100_000)),\n"
                "    {\"lasso__alpha\": nested_lasso_alphas}, cv=kfold,\n"
                "    scoring=\"neg_mean_squared_error\")",
            "# expanded_ridge = make_pipeline(..., ..., RidgeCV(alphas=ridge_alphas, cv=kfold))":
                "# expanded_ridge = GridSearchCV(..., ..., cv=kfold)",
            "# expanded_lasso = make_pipeline(..., ..., LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000))":
                "# expanded_lasso = GridSearchCV(..., ..., cv=kfold)",
        },
    )
    excerpt.take(181, replacements={"%%capture --no-stderr\n": ""})
    excerpt.add(
        "markdown",
        """**Display repair.** The original capture magic hid the comparison table.
The same score expression is displayed here, so the prediction prompt can be
answered from the executed result rather than a saved prose claim.
""",
    )
    excerpt.take(182)
    excerpt.take(
        183,
        replacements={
            "# Fit once on all the training rows, with alpha chosen by LassoCV":
                "# Fit once on all development rows, with alpha chosen inside the search",
            "expanded_lasso[-1].alpha_":
                "expanded_lasso.best_estimator_[-1].alpha",
        },
    )
    excerpt.take(
        184,
        replacements={
            "coefficients(expanded_lasso, expanded_lasso[0].get_feature_names_out(predictors))":
                "coefficients(expanded_lasso.best_estimator_, "
                "expanded_lasso.best_estimator_[0].get_feature_names_out(predictors))",
        },
    )
    excerpt.take(185)
    excerpt.take(
        186,
        replacements={
            "and both recover the score of the original ten-column model":
                "and can recover much of the score of the original ten-column model",
        },
    )
    for cell_number in (187, 188):
        excerpt.take(cell_number)
    excerpt.add(
        "markdown",
        """## Added check: did the terms help, or did the penalty help?

Compare each degree-two method with the same method on degree one, on identical
outer validation patients. The inner grids, folds, and scoring rule are identical
within each pair. The apparent training error describes the final development
refit and is labelled separately from outer-fold validation.

The binary sex predictor also equals its square. Counting 65 columns therefore
does not establish 65 independent directions or unique coefficient allocations.
""",
    )
    excerpt.add(
        "code",
        """expanded_frame = pd.DataFrame(expand.transform(X_dev), index=X_dev.index,
    columns=expand.get_feature_names_out(predictors))
np.testing.assert_array_equal(expanded_frame["sex"], expanded_frame["sex^2"])
expanded_centered_rank = np.linalg.matrix_rank(
    StandardScaler().fit_transform(expanded_frame))
print("Expanded columns:", expanded_frame.shape[1], "; centered rank:", expanded_centered_rank)

t4_models = {}
for degree in (1, 2):
    for name, estimator in (("OLS", LinearRegression()), ("ridge", Ridge()),
                            ("lasso", Lasso(max_iter=100_000))):
        pipeline = make_pipeline(PolynomialFeatures(degree, include_bias=False),
            StandardScaler(), estimator)
        if name == "OLS":
            t4_models[(degree, name)] = pipeline
        else:
            grid = nested_ridge_alphas if name == "ridge" else nested_lasso_alphas
            search_scoring = "r2" if name == "ridge" else "neg_mean_squared_error"
            t4_models[(degree, name)] = GridSearchCV(pipeline,
                {f"{name}__alpha": grid}, cv=kfold, scoring=search_scoring)

t4_fold_scores, t4_records = {}, []
for (degree, name), estimator in t4_models.items():
    validation = cross_validate(estimator, X_dev, y_dev, cv=CV_SPLITS,
        scoring={"r2": "r2", "rmse": "neg_root_mean_squared_error"})
    t4_fold_scores[(degree, name)] = pd.DataFrame({"R2": validation["test_r2"],
        "RMSE": -validation["test_rmse"]}, index=np.arange(1, len(CV_SPLITS) + 1))
    refit = clone(estimator).fit(X_dev, y_dev)
    training_rmse = np.sqrt(np.mean((y_dev - refit.predict(X_dev)) ** 2))
    t4_records.append({"degree": degree, "method": name,
        "apparent training RMSE": training_rmse,
        "outer validation RMSE": -validation["test_rmse"].mean(),
        "outer validation R2": validation["test_r2"].mean()})
t4_summary = pd.DataFrame(t4_records).set_index(["degree", "method"])
display(t4_summary.round(3))
paired_expansion = pd.DataFrame({name: t4_fold_scores[(2, name)].RMSE
    - t4_fold_scores[(1, name)].RMSE for name in ("OLS", "ridge", "lasso")})
paired_expansion.index.name = "saved outer fold"
display(paired_expansion.round(3))
print("Mean RMSE change from degree one to two:")
display(paired_expansion.mean().round(3))

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
t4_summary[["apparent training RMSE", "outer validation RMSE"]].plot.bar(
    ax=axes[0], rot=25)
axes[0].set(ylabel="Disease-progression points", title="Training fit and held-out prediction")
for offset, name in zip((-0.12, 0, 0.12), ("OLS", "ridge", "lasso"), strict=True):
    axes[1].scatter(paired_expansion.index.to_numpy() + offset,
        paired_expansion[name], label=name)
axes[1].axhline(0, color="black", linewidth=0.8)
axes[1].set(xticks=np.arange(1, 6), xlabel="Saved outer fold",
    ylabel="RMSE change: degree two minus one", title="What did the extra terms buy?")
axes[1].legend()
fig.tight_layout()
plt.show()
""",
    )
    excerpt.add(
        "code",
        """best_degree_one = t4_summary.loc[1, "outer validation RMSE"].idxmin()
best_degree_two = t4_summary.loc[2, "outer validation RMSE"].idxmin()
degree_one_rmse = t4_summary.loc[(1, best_degree_one), "outer validation RMSE"]
degree_two_rmse = t4_summary.loc[(2, best_degree_two), "outer validation RMSE"]
same_method_changes = paired_expansion.mean()
consistent_gain = any((paired_expansion[name] < 0).all() for name in ("ridge", "lasso"))
decision = ("I would investigate the expanded design further, because at least one "
    "regularized method improved in every saved fold." if consistent_gain else
    "I would carry the original ten-column design forward. The regularized extra "
    "terms gave no consistent improvement across these saved folds.")
display(Markdown(f'''## Decision from the original expansion experiment and added controls

{decision} The best degree-one method here is **{best_degree_one}**, at
**{degree_one_rmse:.3f}** mean outer RMSE, compared with **{degree_two_rmse:.3f}**
for the best degree-two method, **{best_degree_two}**. The matched degree-two-minus-one
changes are **{same_method_changes["OLS"]:.3f}** for OLS,
**{same_method_changes["ridge"]:.3f}** for ridge, and
**{same_method_changes["lasso"]:.3f}** for lasso; positive values mean worse prediction.
This decision uses development exploration with bounded grids, not a final test result.

1. More terms can improve apparent fit while worsening held-out prediction.
   Regularization can control that flexibility without making the extra terms useful.
2. A same-method degree-one control isolates the contribution of the extra terms.
   Nested validation keeps penalty selection inside the outer training patients.
3. A retained interaction is a predictive basis term, not a causal finding.
   The sex/sex-squared duplicate also makes coefficient allocation nonunique.
'''))
""",
    )
