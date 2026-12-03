"""Build T2 around the master's full-design geometry and ridge development."""

from typing import Any


def build(
    excerpt: Any,  # Collector that copies original cells and records every adaptation.
) -> None:
    """Retain the original ridge narrative and label PCR as a new extension."""
    excerpt.add(
        "markdown",
        "## Added guide to the original directions and ridge investigation\n\n"
        "The following material comes from the master's full-design rotation and ridge sections. "
        "It retains their derivation, exercises, coefficient path, and shrinkage plots. "
        "Minimal adaptations remove reserved-test scoring, correct stale names, and cross-validate the complete preprocessing pipeline. "
        "Principal component regression appears afterward as an explicitly new extension. "
        "Here a weak direction means little predictor spread, not an absence of useful outcome information.",
    )
    excerpt.add(
        "code",
        "# Added imports and original aliases used by this excerpt.\n"
        "from IPython.display import Markdown\n"
        "from sklearn.base import clone\n"
        "from sklearn.linear_model import Ridge\n"
        "from sklearn.model_selection import GridSearchCV, KFold\n\n"
        "predictors = FULL.copy()\n"
        "ols_coefs_full = coefficients(ols, FULL)\n",
    )
    for number in range(70, 79):
        if number == 75:
            excerpt.take(
                number,
                replacements={
                    "0.710S1": "0.715S1",
                    "-0.563S2": "-0.568S2",
                    "-0.317S3": "-0.301S3",
                    "-0.091S4": "-0.090S4",
                    "-0.264S5": "-0.260S5",
                },
            )
        else:
            excerpt.take(number)
    excerpt.add(
        "markdown",
        "### Added dependency for the original resample-by-resample picture\n\n"
        "The source helper below supplies the bootstrap arrays used in the original coefficient-pair plots. "
        "Its only numerical adaptation converts each resampled coefficient to original development-SD units. "
        "The 3,000 patient draws use development data only. "
        "A low-variance predictor direction can have a high-variance estimated coefficient; those are different variances.",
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
    excerpt.add("code", "# Added alias for the original scatter-plot title.\nn_resamples = len(full_boot)\n")
    for number in range(79, 88):
        excerpt.take(number)
    excerpt.take(89)
    excerpt.take(
        90,
        replacements={
            "predictors and response have been centered, like we have done": (
                "predictors and response have been centered for this derivation"
            ),
        },
    )
    excerpt.take(
        91,
        replacements={
            "then we rotate back to the OLS directions": "then we rotate back to the original predictor coordinates",
        },
    )
    excerpt.take(92, replacements={"strength $$$\\alpha$": "strength $\\alpha$"})
    excerpt.take(
        93,
        replacements={
            "cross_val_score</code> in Part 5": "cross_validate</code> below",
            "<code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">RidgeCV</code> and <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">LassoCV</code> below choose \\(\\alpha\\) with their own internal folds, and\nthose folds reuse the one scaler fitted on all the training rows, which changes the chosen\n\\(\\alpha\\) very little.": (
                "In this revision, <code>GridSearchCV</code> cross-validates the whole pipeline. "
                "Each inner fit therefore learns its own scaler, rather than reusing a scaler fitted before the inner split."
            ),
        },
    )
    for number in range(94, 97):
        excerpt.take(number)
    excerpt.take(
        97,
        replacements={
            "`RidgeCV` fits ridge": "`GridSearchCV` fits the complete ridge pipeline",
        },
    )
    excerpt.take(98)
    excerpt.take(
        99,
        replacements={
            "<code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">RidgeCV(alphas=ridge_alphas, cv=kfold)</code>": (
                "<code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">Ridge()</code>"
            ),
            "second, and fit it on the training rows. Then pull out the chosen \\(\\alpha\\): it is an\nattribute of the fitted <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">RidgeCV</code> step, <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">ridge_cv[-1]</code>, and its name ends in an underscore.": (
                "second. Search <code>model__alpha</code> with <code>GridSearchCV</code> around that pipeline, "
                "using the training rows and <code>scoring='r2'</code>. "
                "Read the chosen alpha from <code>best_params_</code> and the final pipeline from <code>best_estimator_</code>."
            ),
        },
    )
    excerpt.take(
        100,
        replacements={
            "ridge_cv = make_model(RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(X_dev, y_dev)": (
                "ridge_search_full = GridSearchCV(make_model(Ridge()), {'model__alpha': ridge_alphas},\n"
                "    cv=kfold, scoring='r2').fit(X_dev[FULL], y_dev)\n"
                "ridge_cv = ridge_search_full.best_estimator_"
            ),
            "ridge_alpha_full = ridge_cv[-1].alpha_": "ridge_alpha_full = ridge_search_full.best_params_['model__alpha']",
            "# ridge_cv = make_pipeline(..., RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(..., ...)   # scaler first": (
                "# ridge_search_full = GridSearchCV(make_model(Ridge()), ..., cv=kfold, scoring='r2').fit(..., ...)"
            ),
            "# ridge_alpha = ...                       # the alpha RidgeCV settled on": (
                "# ridge_alpha = ...                       # the whole-pipeline search's selected alpha"
            ),
        },
    )
    excerpt.add(
        "markdown",
        "### Added evaluation boundary\n\n"
        "The original next cell scored the reserved test set. "
        "This revision instead repeats the whole penalty search within each saved outer training fold. "
        "The original ridge selection criterion is mean R². "
        "Both outer RMSE and outer R² are reported; these are development comparisons, not final test results.",
    )
    excerpt.take(
        101,
        replacements={
            "# Test R^2: ridge at the chosen alpha against least squares\nridge_test_r2 = r2_score(y_test, ridge_cv.predict(X_test))\npd.Series({\"OLS\": ols_test_r2, \"ridge\": ridge_test_r2}).round(3)": (
                "# Outer development R^2 and RMSE: repeat selection inside each training fold.\n"
                "source_t2_scoring = {'rmse': 'neg_root_mean_squared_error', 'r2': 'r2'}\n"
                "source_t2_outer = {\n"
                "    'OLS': cross_validate(standardized_ols(), X_dev[FULL], y_dev, cv=CV_SPLITS,\n"
                "        scoring=source_t2_scoring, return_estimator=True, error_score='raise'),\n"
                "    'Ridge': cross_validate(clone(ridge_search_full), X_dev[FULL], y_dev, cv=CV_SPLITS,\n"
                "        scoring=source_t2_scoring, return_estimator=True, error_score='raise'),\n"
                "}\n"
                "pd.DataFrame({name: {'Mean outer R2': result['test_r2'].mean(),\n"
                "    'Mean outer RMSE': (-result['test_rmse']).mean()}\n"
                "    for name, result in source_t2_outer.items()}).T.round(3)"
            ),
        },
    )
    for number in range(102, 107):
        excerpt.take(number)
    excerpt.take(107, replacements={"{ridge_alpha:.1f}": "{ridge_alpha_full:.1f}"})
    excerpt.take(108)
    excerpt.take(
        109,
        replacements={
            "two test \\(R^2\\) values": "two mean outer-validation \\(R^2\\) values",
            "which is the Part 2\nscatter plot seen along": "which is the coefficient-bootstrap\nscatter plot seen along",
            "<code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">sex</code>, <code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">s5</code>": (
                "<code style=\"background:rgba(0,0,0,0.06); color:#1F2937;\">sex</code>"
            ),
            "With many rows per coefficient there was little\nvariance to remove": (
                "On these outer folds, ridge did not improve the mean prediction score"
            ),
            "and Part 5 changes that ratio": (
                "and the wider-design investigation changes the number of rows per coefficient"
            ),
        },
    )
    excerpt.add(
        "markdown",
        "## Added extension: principal component regression\n\n"
        "Principal component regression, or PCR, is an addition to the master. "
        "It fits OLS after retaining a chosen number of the leading predictor directions. "
        "Unlike ridge's continuous multipliers, PCR uses one for a retained direction and zero for a discarded direction. "
        "Neither rule identifies a fraction of signal or noise.\n\n"
        "Use the same five outer folds and the same mean-R² inner selection criterion as the ridge comparison. "
        "Refit scaling and PCA inside every training split. "
        "Keeping all ten directions should reproduce OLS; test that identity before interpreting a cutoff.",
    )
    excerpt.add(
        "code",
        "# Added PCR extension, with preprocessing inside the inner search.\n"
        "source_pcr = Pipeline([('preprocess', make_preprocessor()),\n"
        "    ('pca', PCA(svd_solver='full')), ('model', LinearRegression())])\n"
        "source_pcr_search = GridSearchCV(source_pcr, {'pca__n_components': list(range(1, 11))},\n"
        "    cv=kfold, scoring='r2')\n"
        "source_t2_outer['PCR'] = cross_validate(source_pcr_search, X_dev[FULL], y_dev,\n"
        "    cv=CV_SPLITS, scoring=source_t2_scoring, return_estimator=True, error_score='raise')\n"
        "source_pcr_search.fit(X_dev[FULL], y_dev)\n"
        "source_pcr_k = source_pcr_search.best_params_['pca__n_components']\n"
        "source_pcr_all = clone(source_pcr).set_params(pca__n_components=10).fit(X_dev[FULL], y_dev)\n"
        "np.testing.assert_allclose(source_pcr_all.predict(X_dev[FULL]), ols.predict(X_dev[FULL]), atol=1e-9, rtol=1e-11)\n"
        "for saved, rebuilt in zip(CV_SPLITS, kfold.split(X_dev), strict=True):\n"
        "    for left, right in zip(saved, rebuilt, strict=True):\n"
        "        np.testing.assert_array_equal(left, right)\n"
        "source_t2_rmse = pd.DataFrame({name: -result['test_rmse'] for name, result in source_t2_outer.items()},\n"
        "    index=range(1, 6))\n"
        "source_t2_rmse.index.name = 'Outer fold'\n"
        "source_t2_summary = pd.DataFrame({name: {'Mean outer RMSE': (-result['test_rmse']).mean(),\n"
        "    'Mean outer R2': result['test_r2'].mean()} for name, result in source_t2_outer.items()}).T\n"
        "display(source_t2_rmse.round(4)); display(source_t2_summary.round(4))\n"
        "print('Final full-development PCR component count:', source_pcr_k)\n",
    )
    excerpt.add(
        "code",
        "# Added check of the original shrinkage formula against fitted coefficients.\n"
        "source_ols_rotated = Vt @ ols_coefs_full.to_numpy()\n"
        "source_ridge_rotated = Vt @ coefficients(ridge_cv, FULL).to_numpy()\n"
        "np.testing.assert_allclose(source_ridge_rotated, shrink_full * source_ols_rotated, atol=1e-9, rtol=1e-9)\n"
        "source_pcr_final = source_pcr_search.best_estimator_\n"
        "source_pcr_slopes = source_pcr_final.named_steps['pca'].components_.T @ source_pcr_final.named_steps['model'].coef_\n"
        "source_pcr_mask = (np.arange(len(FULL)) < source_pcr_k).astype(float)\n"
        "np.testing.assert_allclose(Vt @ source_pcr_slopes, source_pcr_mask * source_ols_rotated, atol=1e-8, rtol=1e-9)\n"
        "fig, ax = plt.subplots(figsize=(9, 4))\n"
        "ax.plot(range(1, 11), shrink_full, 'o-', label=f'Ridge alpha={ridge_alpha_full:.3g}')\n"
        "ax.step(range(1, 11), source_pcr_mask, where='mid', label=f'PCR keeps {source_pcr_k} directions')\n"
        "ax.set(xlabel='Direction, from greatest to least predictor spread', ylabel='Coefficient multiplier',\n"
        "       xticks=range(1, 11), ylim=(-0.05, 1.05), title='One full-development basis, two regularization rules')\n"
        "ax.legend(); fig.tight_layout(); plt.show()\n"
        "source_t2_changes = pd.DataFrame({'PCR minus OLS': source_t2_rmse['PCR'] - source_t2_rmse['OLS'],\n"
        "    'Ridge minus OLS': source_t2_rmse['Ridge'] - source_t2_rmse['OLS'],\n"
        "    'PCR minus ridge': source_t2_rmse['PCR'] - source_t2_rmse['Ridge']})\n"
        "display(source_t2_changes.round(4))\n"
        "source_t2_choice = source_t2_summary['Mean outer RMSE'].idxmin()\n"
        "source_t2_best_rmse = source_t2_summary.loc[source_t2_choice, 'Mean outer RMSE']\n"
        "display(Markdown(f\"\"\"## Added practical decision and limitations\n\n"
        "For the stated lowest-mean-outer-RMSE rule, provisionally carry **{source_t2_choice}** forward "
        "(RMSE {source_t2_best_rmse:.3f}). Its final development setting is "
        "{source_pcr_k} components for PCR or alpha {ridge_alpha_full:.3g} for ridge; OLS keeps all ten original predictors. "
        "Freeze that recipe before one final reserved-test assessment.\n\n"
        "Retaining every PC reproduced OLS, so a rotation alone did not improve prediction. "
        "A cutoff or a penalty changes the fitted rule. Report the paired fold margins before judging whether the observed gain merits the extra tuning. "
        "PCR still requires all ten measured predictors. No multiplier labels a direction as signal or noise.\n\n"
        "The overlapping folds, finite grid, and this exploratory development sample limit the ranking. "
        "The full-development geometry is explanatory and supplies no additional independent performance estimate.\n\n"
        "**Central concepts:** predictor spread differs from coefficient uncertainty; ridge shrinks in the rotated basis; "
        "preprocessing and selection belong inside training folds.\"\"\"))\n",
    )
