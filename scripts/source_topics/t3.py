"""Build the lasso and elastic-net topic from the original Section 5 cells."""

from typing import Any


def build(
    excerpt: Any,  # Source-preserving notebook excerpt builder.
) -> None:
    """Retain the original exercises and disclose the validation repairs."""
    excerpt.add(
        "markdown",
        """# T3. The original lasso investigation and elastic-net appendix

The cells below retain the original Part 6 and elastic-net questions. The additions
replace reserved-test scores with saved development-fold validation and put scaling
inside every penalty-search fold. The original bootstrap calculation supplies the
comparison with exact lasso zeros. A final, marked extension checks the original
question about selection on resampled patients.
""",
    )
    excerpt.add(
        "code",
        """from sklearn.base import clone
from sklearn.linear_model import ElasticNet, ElasticNetCV, Lasso, LassoCV, Ridge, RidgeCV
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score, cross_validate
from sklearn.pipeline import make_pipeline
from IPython.display import Markdown

predictors = list(FULL)
kfold = KFold(n_splits=5, shuffle=True, random_state=0)
for (saved_train, saved_valid), (actual_train, actual_valid) in zip(
        CV_SPLITS, kfold.split(X_dev), strict=True):
    np.testing.assert_array_equal(saved_train, actual_train)
    np.testing.assert_array_equal(saved_valid, actual_valid)
ols_coefs_full = coefficients(standardized_ols().fit(X_dev, y_dev), FULL)
ols_validation_r2 = cross_val_score(
    standardized_ols(), X_dev, y_dev, cv=CV_SPLITS, scoring="r2").mean()
""",
    )
    excerpt.add(
        "markdown",
        """## Prerequisites retained from the original bootstrap and ridge cells

The OLS bootstrap refits the complete pipeline on each of 3,000 resamples, as in
the original. A disclosed conversion expresses each resampled coefficient per
original development standard deviation, so the interval uses fixed units.
The shared core's fitted ridge coefficients are reused in the original three-method
table. GridSearchCV wraps the whole
pipeline, because a scaler outside an estimator's internal cross-validation would
reuse information from that internal validation fold.
""",
    )
    excerpt.take(
        42,
        replacements={
            "boot[b] = coefficients(model, features)":
                "boot[b] = (coefficients(model, features)\n"
                "                   / X.iloc[idx][features].std(ddof=0)\n"
                "                   * X[features].std(ddof=0))",
        },
    )
    excerpt.take(43)
    excerpt.add(
        "code",
        """# Added reuse of the common core's full-development ridge fit.
assert ridge_search.scoring == "r2"
# Recompute inner fold positions relative to each outer training split.
ridge_search = clone(ridge_search).set_params(cv=kfold)
""",
    )
    excerpt.take(110)
    excerpt.take(
        111,
        replacements={
            "$$\\sum_{i=1}^{n}\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; ":
                "$$\\frac{1}{2n}\\sum_{i=1}^{n}"
                "\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; ",
        },
    )
    excerpt.add(
        "markdown",
        """**Repair to the displayed objective.** The factor `1 / (2n)` makes the
lasso alpha convention agree with scikit-learn. The original ridge convention uses
an unnormalized sum of squared errors, so equal numerical alphas across the two
methods do not represent equal penalty strength.
""",
    )
    for cell_number in (112, 113, 114, 115):
        excerpt.take(cell_number)
    excerpt.take(
        116,
        replacements={
            "and the test \\(R^2\\)": "and the mean validation \\(R^2\\)",
            "fit <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">LassoCV</code> the way you fitted <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">RidgeCV</code>, with the scaler first.":
                "fit <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">GridSearchCV</code> around the scaler-first lasso pipeline, as for ridge.",
            "Cross-validation chooses \\(\\alpha\\) from the training rows only. The test column in the\nfirst table shows what each fixed \\(\\alpha\\) would have cost; it is not used to choose.":
                "Cross-validation chooses \\(\\alpha\\) from the training rows only. The validation column in the\nfirst table compares the fixed penalties. Nested validation below evaluates the complete penalty-selection procedure.",
        },
    )
    excerpt.take(
        117,
        replacements={
            "lasso = make_pipeline(Lasso(alpha=alpha, max_iter=50_000)).fit(X_dev, y_dev)":
                "lasso = make_model(Lasso(alpha=alpha, max_iter=50_000)).fit(X_dev, y_dev)",
            '"test_r2": r2_score(y_test, lasso.predict(X_test)),':
                '"validation_r2": cross_val_score(lasso, X_dev, y_dev, '
                'cv=CV_SPLITS, scoring="r2").mean(),',
            '#     "test_r2": ...,                          # scored on the test rows':
                '#     "validation_r2": ...,                    # saved development folds',
        },
    )
    for cell_number in (118, 119):
        excerpt.take(cell_number)
    excerpt.take(
        120,
        replacements={
            "lasso_cv = make_model(LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(X_dev, y_dev)":
                "lasso_search = GridSearchCV(make_model(Lasso(max_iter=50_000)), "
                "{\"model__alpha\": lasso_alphas}, cv=kfold, "
                "scoring=\"neg_mean_squared_error\").fit(X_dev, y_dev)\n"
                "lasso_cv = lasso_search.best_estimator_",
            "lasso_alpha_full = lasso_cv[-1].alpha_":
                "lasso_alpha_full = lasso_cv[-1].alpha",
            "# lasso_cv = make_pipeline(..., LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(..., ...)":
                "# lasso_search = GridSearchCV(make_model(Lasso(...)), ..., cv=kfold).fit(..., ...)",
        },
    )
    excerpt.take(
        121,
        replacements={
            "lasso_cv_coefs_full.index[lasso_cv_coefs == 0]":
                "lasso_cv_coefs_full.index[lasso_cv_coefs_full == 0]",
        },
    )
    excerpt.take(122)
    excerpt.add(
        "markdown",
        """**Added validation check.** The saved outer folds assess the whole
search. Each outer training split makes its own five inner folds and learns scaling
inside those folds. The full-development coefficients are descriptive refits;
their training predictions are not used as held-out scores.
""",
    )
    excerpt.add(
        "code",
        """t3_fold_scores = {}
for name, estimator in {"OLS": standardized_ols(), "ridge": ridge_search,
                        "lasso": lasso_search}.items():
    result = cross_validate(estimator, X_dev, y_dev, cv=CV_SPLITS,
        scoring={"r2": "r2", "rmse": "neg_root_mean_squared_error"})
    t3_fold_scores[name] = pd.DataFrame({
        "R2": result["test_r2"], "RMSE": -result["test_rmse"]},
        index=np.arange(1, len(CV_SPLITS) + 1))
ridge_validation_r2 = t3_fold_scores["ridge"].R2.mean()
""",
    )
    excerpt.take(
        123,
        replacements={
            "lasso_test_r2 = r2_score(y_test, lasso_cv.predict(X_test))":
                'lasso_validation_r2 = t3_fold_scores["lasso"].R2.mean()',
            '"OLS": ols_test_r2, "ridge": ridge_test_r2, "lasso": lasso_test_r2':
                '"OLS": ols_validation_r2, "ridge": ridge_validation_r2, '
                '"lasso": lasso_validation_r2',
        },
    )
    for cell_number in (124, 125, 126, 127):
        excerpt.take(cell_number)
    for cell_number in (128, 129):
        excerpt.take(
            cell_number,
            replacements={
                'lasso_cv[-1].alphas_, lasso_cv[-1].mse_path_.mean(axis=1)':
                    'lasso_alphas, -lasso_search.cv_results_["mean_test_score"]',
            },
        )
    for cell_number in (130, 131, 132, 133):
        excerpt.take(cell_number)
    excerpt.take(
        134,
        replacements={
            "is_zero.idxmax().sort_values().round(2)":
                "is_zero.idxmax().where(is_zero.any()).sort_values().round(2)",
        },
    )
    excerpt.add(
        "markdown",
        """**Repair to the zero-order table.** A missing value means the coefficient
never reached zero on this finite grid. The first grid value must not be reported
as a crossing when every entry for a column is false.
The table records the first zero on this grid. With correlated predictors, a
coefficient can leave and re-enter the selected set along a lasso path.
""",
    )
    for cell_number in range(135, 143):
        excerpt.take(cell_number)
    excerpt.take(205)
    excerpt.take(
        206,
        replacements={
            r"\(\alpha \bigl( \rho \sum \lvert\beta_j\rvert + (1-\rho) \sum \beta_j^2 \bigr)\)":
                r"\(\alpha \bigl( \rho \sum \lvert\beta_j\rvert + \frac{1-\rho}{2} \sum \beta_j^2 \bigr)\)",
        },
    )
    excerpt.add(
        "markdown",
        """**Elastic-net repair.** The displayed squared penalty includes the factor
one half used by scikit-learn. The residual term uses the same `1 / (2n)` convention
as lasso. The search again wraps the whole pipeline so each fold refits scaling.
""",
    )
    excerpt.take(
        207,
        replacements={
            "elastic_cv = make_pipeline(\n    StandardScaler(),\n    ElasticNetCV(l1_ratio=0.5, alphas=np.logspace(-2, 2, 100), cv=kfold, max_iter=50_000),\n).fit(X_dev, y_dev)":
                "elastic_search = GridSearchCV(make_pipeline(\n"
                "    StandardScaler(), ElasticNet(l1_ratio=0.5, max_iter=50_000)),\n"
                "    {\"elasticnet__alpha\": np.logspace(-2, 2, 100)},\n"
                "    cv=kfold, scoring=\"neg_mean_squared_error\").fit(X_dev, y_dev)\n"
                "elastic_cv = elastic_search.best_estimator_",
            "elastic_cv[-1].alpha_": "elastic_cv[-1].alpha",
        },
    )
    excerpt.take(
        208,
        replacements={
            '"OLS": ols_coefs,': '"OLS": ols_coefs_full,',
            "coefficients(ridge_cv)": "coefficients(ridge_cv, FULL)",
            '"lasso (CV alpha)": lasso_cv_coefs,':
                '"lasso (CV alpha)": lasso_cv_coefs_full,',
            "coefficients(elastic_cv)": "coefficients(elastic_cv, FULL)",
        },
    )
    excerpt.take(
        209,
        replacements={
            "# Coefficients set to exactly zero, and the test R^2":
                "# Coefficients set to exactly zero, and nested validation R^2",
            "elastic_coefs = coefficients(elastic_cv)":
                "elastic_coefs = coefficients(elastic_cv, FULL)\n"
                "elastic_result = cross_validate(elastic_search, X_dev, y_dev, "
                "cv=CV_SPLITS, scoring={\"r2\": \"r2\", "
                "\"rmse\": \"neg_root_mean_squared_error\"})",
            "r2_score(y_test, elastic_cv.predict(X_test))":
                'elastic_result["test_r2"].mean()',
        },
    )
    excerpt.add(
        "markdown",
        """## Added check of the original resampling question

The original discussion asked which columns would survive if the selected penalty
were held fixed and the patients were resampled. The following 200 paired resamples
check that question for lasso and elastic net. These frequencies are conditional
on the full-development penalty choices; they are not probabilities of true effects.
""",
    )
    excerpt.add(
        "code",
        """selection_rng = np.random.default_rng(SEEDS["bootstrap"])
selection_indices = selection_rng.integers(0, len(X_dev), size=(200, len(X_dev)))
selection_records = []
for name, fitted in {"lasso": lasso_cv, "elastic net": elastic_cv}.items():
    selected = []
    for positions in selection_indices:
        refit = clone(fitted).fit(X_dev.iloc[positions], y_dev.iloc[positions])
        selected.append(coefficients(refit, FULL).ne(0).to_numpy())
    selection_records.append(pd.Series(np.mean(selected, axis=0), index=FULL, name=name))
selection_frequency = pd.concat(selection_records, axis=1)
display(selection_frequency.round(3))
t3_fold_scores["elastic net"] = pd.DataFrame({
    "R2": elastic_result["test_r2"], "RMSE": -elastic_result["test_rmse"]},
    index=np.arange(1, len(CV_SPLITS) + 1))
t3_validation_summary = pd.DataFrame({name: values.mean()
    for name, values in t3_fold_scores.items()}).T
display(t3_validation_summary.round(3))
paired_sparse_rmse = t3_fold_scores["elastic net"].RMSE - t3_fold_scores["lasso"].RMSE
display(paired_sparse_rmse.rename("Elastic net minus lasso validation RMSE").to_frame().round(3))
""",
    )
    excerpt.add(
        "code",
        """best_prediction_method = t3_validation_summary.RMSE.idxmin()
best_prediction_rmse = t3_validation_summary.loc[best_prediction_method, "RMSE"]
lasso_zero_count = int(lasso_cv_coefs_full.eq(0).sum())
elastic_zero_count = int(elastic_coefs.eq(0).sum())
display(Markdown(f'''## Decision from these development calculations

For prediction, I would carry **{best_prediction_method}** forward under this
recorded search. It has the smallest mean outer-fold RMSE,
**{best_prediction_rmse:.3f}** points. Lasso gives
**{t3_validation_summary.loc["lasso", "RMSE"]:.3f}** and elastic net
**{t3_validation_summary.loc["elastic net", "RMSE"]:.3f}**. The paired fold table
shows whether their small average difference is consistent. This is a development
choice, not a final test-set result or proof of superiority in another population.

For a smaller representation, the full-development lasso sets **{lasso_zero_count}**
of ten coefficients to zero, while elastic net sets **{elastic_zero_count}** to zero.
Those counts and the validation scores describe a sparsity/prediction tradeoff.
They do not identify which serum variables have zero population effects.

1. A bootstrap interval describes coefficient uncertainty; an exact lasso zero
   describes one penalized predictive representation. Neither establishes no effect.
2. The penalty and original feature axes affect the selected representation.
   The resampling table checks stability while keeping the chosen penalties fixed.
3. Choose and compare predictive procedures using training-only preprocessing and
   held-out development predictions. Do not decide which serum measurement is
   scientifically important from a zero or a retained coefficient alone.
'''))
""",
    )
