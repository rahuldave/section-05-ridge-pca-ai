"""Restore the master's one-patient interval exercise and check it on a fold."""

from __future__ import annotations


def build(excerpt):
    excerpt.take(197)
    excerpt.add("markdown", """**Investigation.** For the same patient measurements, how does an interval for expected progression differ from an interval for an individual's outcome? We will follow the original exercise, then check the individual ranges on the first saved development validation fold.""")
    excerpt.take(198, replacements={"Take one test patient": "Take one held-out development patient"},
                 reason="Reserve the original final test patients for later.")
    excerpt.add("code", """first_fold = STUDY["cross_validation"]["folds"][0]
fit_positions = first_fold["train_positions"]
hold_positions = first_fold["validation_positions"]
X_interval_train = X_dev.iloc[fit_positions]
y_interval_train = y_dev.iloc[fit_positions]
X_interval_holdout = X_dev.iloc[hold_positions]
y_interval_holdout = y_dev.iloc[hold_positions]
interval_ols = standardized_ols().fit(X_interval_train[FULL], y_interval_train)
train = X_interval_train[FULL].assign(target=y_interval_train)
n_resamples = 1000""")
    excerpt.take(199, replacements={
        "# One test patient": "# One held-out development patient",
        "X_test.iloc": "X_interval_holdout[FULL].iloc",
        "y_test.iloc": "y_interval_holdout.iloc",
        "ols.predict(patient)": "interval_ols.predict(patient)",
    }, reason="Use the first saved development fold and its training-only fit.")
    excerpt.take(200, replacements={
        "# The patient's prediction from each bootstrap refit (the same resamples as Exercise 1)":
            "# The patient's prediction from each bootstrap refit of the fold training rows",
        "bootstrap_predictions = []": "bootstrap_predictions = []\nfold_mean_predictions = []",
        "    bootstrap_predictions.append(refit.predict(patient)[0])":
            "    bootstrap_predictions.append(refit.predict(patient)[0])\n    fold_mean_predictions.append(refit.predict(X_interval_holdout[FULL]))",
    }, reason="Keep the original resampling loop and also save its predictions for the held-out check.")
    excerpt.take(201, replacements={"confidence interval for the prediction": "interval for the fitted mean"},
                 reason="Name the estimand explicitly.")
    excerpt.take(202, replacements={
        "(y_dev - ols.predict(X_dev)).to_numpy()":
            "(y_interval_train - interval_ols.predict(X_interval_train[FULL])).to_numpy()",
    }, reason="Construct the error pool from the fold's training patients only.")
    excerpt.take(203)
    excerpt.take(204)

    excerpt.add("markdown", """### Extension: check the same individual-interval rule on the whole fold

Each observed outcome lets us check inclusion in its prediction interval. The true expected progression at a patient's input stays unknown. We reuse the original refits and residual draws above for all 67 held-out inputs. Sharing simulated residual draws keeps the comparisons aligned. The ranges are separate pointwise intervals at each input.""")
    excerpt.add("code", """fold_mean_predictions = np.asarray(fold_mean_predictions)
np.testing.assert_allclose(fold_mean_predictions[:, 0], bootstrap_predictions)
error_draws = with_residual - bootstrap_predictions
fold_individual_predictions = fold_mean_predictions + error_draws[:, None]
mean_lo, mean_hi = np.quantile(fold_mean_predictions, [0.025, 0.975], axis=0)
pred_lo, pred_hi = np.quantile(fold_individual_predictions, [0.025, 0.975], axis=0)
np.testing.assert_allclose([mean_lo[0], mean_hi[0]], confidence)
np.testing.assert_allclose([pred_lo[0], pred_hi[0]], prediction)
contained = (pred_lo <= y_interval_holdout.to_numpy()) & (y_interval_holdout.to_numpy() <= pred_hi)
print(f"Patient row: {patient.index[0]}; observed outcome: {actual:.0f}")
print(f"Fitted mean interval: [{confidence[0]:.2f}, {confidence[1]:.2f}]")
print(f"Individual interval: [{prediction[0]:.2f}, {prediction[1]:.2f}]")
print(f"Individuals in prediction intervals: {contained.sum()}/{len(contained)}")
print(f"Median widths: mean {np.median(mean_hi - mean_lo):.2f}; individual {np.median(pred_hi - pred_lo):.2f}")
print(f"Draw SDs: refitted mean {bootstrap_predictions.std():.2f}; sampled error {error_draws.std():.2f}")""")
    excerpt.add("code", """training_fit = interval_ols.predict(X_interval_train[FULL])
diagnostic = pd.DataFrame({
    "residual": training_residuals,
    "quarter": pd.qcut(training_fit, 4, labels=False) + 1,
})
diagnostic.groupby("quarter")["residual"].agg(["count", "std"]).round(2)""")
    excerpt.add("code", """order = np.argsort(interval_ols.predict(X_interval_holdout[FULL]))
positions = np.arange(1, len(order) + 1)
outcomes = y_interval_holdout.to_numpy()[order]
missed = ~contained[order]
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.fill_between(positions, pred_lo[order], pred_hi[order], color="#C8DDE1", label="Individual interval")
ax.fill_between(positions, mean_lo[order], mean_hi[order], color="#4B8C9D", label="Fitted-mean interval")
ax.scatter(positions, outcomes, s=15, color="#28343C", label="Held-out outcome")
ax.scatter(positions[missed], outcomes[missed], s=32, color="#B34E25", zorder=3, label="Outside individual interval")
ax.set(xlabel="Held-out patients ordered by their fitted mean", ylabel="Progression points",
       title=f"The individual intervals contain {contained.sum()} of {len(contained)} held-out outcomes")
ax.legend(ncol=2, loc="upper left")
plt.show()""")
    excerpt.add("markdown", """### What we would report

For row 330's individual outcome, give the approximate prediction interval **[63.53, 277.81]**. The actual score of 244 falls inside it. For expected progression at the same measurements, give the fitted-mean interval **[150.58, 193.79]**.

The fold check found **65 of 67** observed outcomes inside their individual ranges. Training residual SD was about 33 points in the lowest fitted-value quarter and 57 to 60 in the others. Report the 65 of 67 as an overall check on this fold. More evidence is needed to rely on a common error pool at a specific patient profile.

- **Two targets at the same input.** A resampled fit varies the estimated mean. An added error draw represents outcome variation around that mean.
- **Two sources of variation.** More informative training data can improve the mean estimate. Increased sample size does not make individual outcomes deterministic.
- **Two different coverage checks.** A patient's observed outcome checks the individual range at that input. It cannot reveal whether a range contains the unknown expected outcome.""")
