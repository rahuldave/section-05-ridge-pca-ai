"""Build T1 from the original reduced-serum appendix and its dependencies."""

from typing import Any


def build(
    excerpt: Any,  # Collector that copies original cells and records every adaptation.
) -> None:
    """Retain Appendix 1 and append a reproducible development-only decision."""
    excerpt.add(
        "markdown",
        "## Added guide to this source-based investigation\n\n"
        "The following cells retain Appendix 1 of the original master. "
        "Supporting cells from its bootstrap, VIF, ridge, and lasso sections are included where needed. "
        "The changes keep both models on the same development patients, express bootstrap slopes in fixed units, "
        "and choose penalties by cross-validating the whole preprocessing pipeline. "
        "The reserved test patients remain unused.\n\n"
        "The original appendix also investigates ridge and lasso after changing the controls. "
        "Ridge and lasso are additional investigations within this same source appendix.",
    )
    excerpt.add(
        "code",
        "# Added dependencies and aliases for the original appendix.\n"
        "from IPython.display import Markdown\n"
        "from sklearn.base import clone\n"
        "from sklearn.linear_model import Lasso, Ridge\n"
        "from sklearn.model_selection import GridSearchCV, KFold\n\n"
        "ols_coefs_full = coefficients(ols, FULL)\n"
        "direction_variance = d**2 / len(Z_dev_full)\n",
    )
    excerpt.take(145)
    excerpt.add(
        "markdown",
        "### Added correction to the original bootstrap\n\n"
        "The original helper refits each scaler. Its raw output therefore uses a different standard deviation in each draw. "
        "The one-line conversion below divides by that draw's standard deviations and multiplies by the original development standard deviations. "
        "Both calls use the same 331 patients, 3,000 draws, and seed, so corresponding rows are paired. "
        "A bootstrap sign fraction describes the refits; it is not a posterior probability.",
    )
    excerpt.take(
        42,
        replacements={
            "boot[b] = coefficients(model, features)": (
                "boot[b] = (coefficients(model, features)\n"
                "                   / X.iloc[idx][features].std(ddof=0)\n"
                "                   * X[features].std(ddof=0))"
            ),
        },
    )
    excerpt.take(
        146,
        replacements={
            "bootstrap_ols(X, y, REDUCED)": "bootstrap_ols(X_dev, y_dev, REDUCED)",
        },
    )
    excerpt.take(147)
    excerpt.take(148)
    excerpt.take(63)
    for number in range(149, 155):
        if number == 151:
            excerpt.take(
                number,
                replacements={
                    "60 \\rightarrow 8": "61.58 \\rightarrow 8.47",
                    "40 \\rightarrow 8": "40.80 \\rightarrow 8.26",
                    "- 0.682S2 - 0.206S3": "- 0.685S2 - 0.200S3",
                },
            )
        else:
            excerpt.take(number)
    excerpt.add(
        "markdown",
        "### Added paired uncertainty check\n\n"
        "The two slopes answer different conditional questions. "
        "Subtracting within a matched patient draw measures their fitted difference under that resampling recipe. "
        "It does not describe changing cholesterol in a patient. "
        "The shared-direction coefficient divides the sum by the square root of two, as defined in the original text.",
    )
    excerpt.add(
        "code",
        "# Added checks and paired full/reduced intervals in original development-SD units.\n"
        "assert len(X_dev) == len(y_dev) == 331\n"
        "assert full_boot.shape[0] == reduced_boot.shape[0] == 3000\n"
        "paired_s1 = reduced_boot[:, REDUCED.index('s1')] - full_boot[:, FULL.index('s1')]\n"
        "paired_s1_interval = np.quantile(paired_s1, [0.025, 0.975])\n"
        "display(pd.Series({'S1 slope change': compare.loc['s1', 'reduced_OLS'] - compare.loc['s1', 'full_OLS'],\n"
        "    'Paired percentile lower': paired_s1_interval[0],\n"
        "    'Paired percentile upper': paired_s1_interval[1]}))\n"
        "fig, ax = plt.subplots(figsize=(8, 4))\n"
        "for offset, (label, summary) in enumerate([('Full', full_boot_summary), ('Reduced', reduced_boot_summary)]):\n"
        "    rows = summary.loc[['s1', 's2', 's3']]\n"
        "    positions = np.arange(len(rows)) + (offset - 0.5) * 0.18\n"
        "    ax.errorbar(rows['estimate'], positions,\n"
        "        xerr=np.vstack([rows['estimate'] - rows['bootstrap_lo'], rows['bootstrap_hi'] - rows['estimate']]),\n"
        "        fmt='o', capsize=3, label=label)\n"
        "ax.axvline(0, color='grey', linewidth=1)\n"
        "ax.set(yticks=range(3), yticklabels=['s1', 's2', 's3'],\n"
        "       xlabel='Slope per original development SD', title='Matched patient-bootstrap percentile intervals')\n"
        "ax.legend(); fig.tight_layout(); plt.show()\n",
    )
    excerpt.take(155)
    excerpt.add(
        "markdown",
        "### Added adaptation of the original penalty searches\n\n"
        "The source fitted one scaler before RidgeCV or LassoCV made their internal splits. "
        "Here GridSearchCV fits the complete pipeline inside every split. "
        "The original grids and five shuffled folds are retained. "
        "Ridge keeps its original mean-R² selection criterion; lasso keeps mean squared error. "
        "The final outer comparison below assesses each complete selection procedure on omitted development patients. "
        "The selected penalties below come from the adapted pipeline searches, not the earlier dialogues.",
    )
    excerpt.take(95)
    excerpt.take(98)
    excerpt.take(
        100,
        replacements={
            "ridge_cv = make_model(RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(X_dev, y_dev)": (
                "ridge_search_full = GridSearchCV(make_model(Ridge()), {'model__alpha': ridge_alphas},\n"
                "    cv=kfold, scoring='r2').fit(X_dev[FULL], y_dev)\n"
                "ridge_cv = ridge_search_full.best_estimator_"
            ),
            "ridge_alpha_full = ridge_cv[-1].alpha_": (
                "ridge_alpha_full = ridge_search_full.best_params_['model__alpha']"
            ),
            "# ridge_cv = make_pipeline(..., RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(..., ...)   # scaler first": (
                "# ridge_search_full = GridSearchCV(make_model(Ridge()), ..., cv=kfold, scoring='r2').fit(..., ...)"
            ),
            "# ridge_alpha = ...                       # the alpha RidgeCV settled on": (
                "# ridge_alpha = ...                       # the alpha selected by the whole-pipeline search"
            ),
        },
    )
    excerpt.take(103)
    excerpt.take(
        156,
        replacements={
            "ridge_reduced = make_model(RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(X_dev[REDUCED], y_dev)": (
                "ridge_search_reduced = GridSearchCV(make_model(Ridge()), {'model__alpha': ridge_alphas},\n"
                "    cv=kfold, scoring='r2').fit(X_dev[REDUCED], y_dev)\n"
                "ridge_reduced = ridge_search_reduced.best_estimator_"
            ),
            "ridge_alpha_reduced = ridge_reduced[-1].alpha_": (
                "ridge_alpha_reduced = ridge_search_reduced.best_params_['model__alpha']"
            ),
            "# ridge_cv = make_pipeline(..., RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(..., ...)   # scaler first": (
                "# ridge_search_reduced = GridSearchCV(make_model(Ridge()), ..., cv=kfold, scoring='r2').fit(..., ...)"
            ),
            "# ridge_alpha = ...                       # the alpha RidgeCV settled on": (
                "# ridge_alpha = ...                       # the whole-pipeline search's selected alpha"
            ),
        },
    )
    for number in range(157, 161):
        excerpt.take(number)
    excerpt.take(
        120,
        replacements={
            "lasso_cv = make_model(LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(X_dev, y_dev)": (
                "lasso_search_full = GridSearchCV(make_model(Lasso(max_iter=50_000)),\n"
                "    {'model__alpha': lasso_alphas}, cv=kfold, scoring='neg_mean_squared_error').fit(X_dev[FULL], y_dev)\n"
                "lasso_cv = lasso_search_full.best_estimator_"
            ),
            "lasso_alpha_full = lasso_cv[-1].alpha_": (
                "lasso_alpha_full = lasso_search_full.best_params_['model__alpha']"
            ),
            "# lasso_cv = make_pipeline(..., LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(..., ...)": (
                "# lasso_search_full = GridSearchCV(make_model(Lasso(max_iter=50_000)), ..., cv=kfold).fit(..., ...)"
            ),
        },
    )
    excerpt.take(
        121,
        replacements={"lasso_cv_coefs == 0": "lasso_cv_coefs_full == 0"},
    )
    excerpt.take(
        161,
        replacements={
            "lasso_reduced = make_model(LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(X_dev[REDUCED], y_dev)": (
                "lasso_search_reduced = GridSearchCV(make_model(Lasso(max_iter=50_000)),\n"
                "    {'model__alpha': lasso_alphas}, cv=kfold, scoring='neg_mean_squared_error').fit(X_dev[REDUCED], y_dev)\n"
                "lasso_reduced = lasso_search_reduced.best_estimator_"
            ),
            "lasso_alpha_reduced = lasso_reduced[-1].alpha_": (
                "lasso_alpha_reduced = lasso_search_reduced.best_params_['model__alpha']"
            ),
            "# lasso_cv = make_pipeline(..., LassoCV(alphas=lasso_alphas, cv=kfold, max_iter=50_000)).fit(..., ...)": (
                "# lasso_search_reduced = GridSearchCV(make_model(Lasso(max_iter=50_000)), ..., cv=kfold).fit(..., ...)"
            ),
        },
    )
    for number in range(162, 167):
        excerpt.take(number)
    excerpt.add(
        "markdown",
        "## Added decision check: did changing the controls help prediction?\n\n"
        "The original appendix explains changed coefficients and geometry. "
        "The following comparison adds matched outer validation for the full and reduced designs. "
        "Every penalty search repeats its own preprocessing within training rows. "
        "A smaller selected penalty alone is not evidence of better future prediction. "
        "The provisional decision uses the lowest observed mean outer RMSE; no practical equivalence threshold has been supplied.",
    )
    excerpt.add(
        "code",
        "# Added nested comparison; no reserved test rows are fitted or scored.\n"
        "for saved, rebuilt in zip(CV_SPLITS, kfold.split(X_dev), strict=True):\n"
        "    for left, right in zip(saved, rebuilt, strict=True):\n"
        "        np.testing.assert_array_equal(left, right)\n"
        "source_t1_models = {('Full', 'OLS'): standardized_ols(), ('Reduced', 'OLS'): standardized_ols()}\n"
        "for label in ['Full', 'Reduced']:\n"
        "    source_t1_models[(label, 'Ridge')] = GridSearchCV(make_model(Ridge()),\n"
        "        {'model__alpha': ridge_alphas}, cv=kfold, scoring='r2')\n"
        "    source_t1_models[(label, 'Lasso')] = GridSearchCV(make_model(Lasso(max_iter=50_000)),\n"
        "        {'model__alpha': lasso_alphas}, cv=kfold, scoring='neg_mean_squared_error')\n"
        "source_t1_rows, source_t1_folds = [], {}\n"
        "for (design_label, method), estimator in source_t1_models.items():\n"
        "    names = FULL if design_label == 'Full' else REDUCED\n"
        "    result = cross_validate(estimator, X_dev[names], y_dev, cv=CV_SPLITS,\n"
        "        scoring={'rmse': 'neg_root_mean_squared_error', 'r2': 'r2'},\n"
        "        return_estimator=True, error_score='raise')\n"
        "    source_t1_folds[(design_label, method)] = -result['test_rmse']\n"
        "    source_t1_rows.append({'Design': design_label, 'Method': method,\n"
        "        'Mean outer RMSE': (-result['test_rmse']).mean(), 'Mean outer R2': result['test_r2'].mean()})\n"
        "source_t1_comparison = pd.DataFrame(source_t1_rows).sort_values('Mean outer RMSE').reset_index(drop=True)\n"
        "source_t1_changes = pd.DataFrame({method: source_t1_folds[('Reduced', method)]\n"
        "    - source_t1_folds[('Full', method)] for method in ['OLS', 'Ridge', 'Lasso']}, index=range(1, 6))\n"
        "source_t1_changes.index.name = 'Outer fold'\n"
        "display(source_t1_comparison.round(4)); display(source_t1_changes.round(4))\n"
        "source_t1_choice = source_t1_comparison.iloc[0]\n"
        "source_t1_ols_change = source_t1_changes['OLS']\n"
        "display(Markdown(f\"\"\"### Added practical decision and limitations\n\n"
        "For the stated lowest-mean-RMSE rule, provisionally carry **{source_t1_choice['Design'].lower()} {source_t1_choice['Method']}** forward "
        "(mean outer RMSE {source_t1_choice['Mean outer RMSE']:.3f}). Freeze the recipe before one final reserved-test assessment. "
        "For OLS alone, reduced minus full averages {source_t1_ols_change.mean():+.3f} points, with the reduced design winning "
        "{int((source_t1_ols_change < 0).sum())} of five folds.\n\n"
        "The numerical choice addresses prediction. A scientific question must specify which controls belong in its conditional comparison; "
        "neither a lower VIF nor a preferred sign selects that question. The bootstrap keeps those controls fixed and has finite simulation error. "
        "The five training sets overlap, so their differences are descriptive rather than five independent studies.\n\n"
        "**Central concepts:** conditioning defines the slope; paired resampling needs fixed units; prediction must be checked on omitted patients.\"\"\"))\n",
    )
