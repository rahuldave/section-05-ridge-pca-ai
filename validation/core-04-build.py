"""Assemble a traceable excerpt of the preserved Section 5 master."""
from copy import deepcopy
from collections import Counter
from pathlib import Path
import difflib
import hashlib
import json
import nbformat

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / 'cs1090a_sec05.ipynb'
RECAP = ROOT / 'notebooks/section05_common_core_03.ipynb'
DEST = ROOT / 'notebooks/section05_common_core_04.ipynb'
master = nbformat.read(MASTER, 4)
recap = nbformat.read(RECAP, 4)
cells, mapping = [], []

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def retain(number, *, source=master, path=MASTER, text=None, reason='Retained original cell verbatim.'):
    old = source.cells[number - 1]
    cell = deepcopy(old)
    cell.metadata = {}
    if cell.cell_type == 'code':
        cell.outputs, cell.execution_count = [], None
    if text is not None:
        cell.source = text
    exact = cell.source == old.source
    entry = {
        'destination_cell': len(cells) + 1, 'destination_id': cell.id,
        'cell_type': cell.cell_type, 'source_file': str(path.relative_to(ROOT)),
        'source_cell': number, 'source_id': old.id,
        'source_text_sha256': digest(old.source),
        'destination_text_sha256': digest(cell.source),
        'mode': 'exact' if exact else 'adapted', 'reason': reason,
    }
    if not exact:
        entry['diff'] = ''.join(difflib.unified_diff(old.source.splitlines(True), cell.source.splitlines(True), fromfile=f'original-cell-{number}', tofile=f'core04-cell-{len(cells)+1}'))
    cell.metadata['core04_source'] = {k: entry[k] for k in ['source_file', 'source_cell', 'source_id', 'mode']}
    cells.append(cell)
    mapping.append(entry)

def add(kind, text, label):
    cell = (nbformat.v4.new_code_cell if kind == 'code' else nbformat.v4.new_markdown_cell)(text)
    cell.id = f'c04-{label}'
    cell.metadata['core04_source'] = {'mode': 'protocol', 'reason': label}
    cells.append(cell)
    mapping.append({'destination_cell': len(cells), 'destination_id': cell.id, 'cell_type': kind, 'mode': 'protocol', 'destination_text_sha256': digest(text), 'reason': label})

def from_recap(number, reason):
    retain(number, source=recap, path=RECAP, reason=reason)

# Original prose remains the teaching text; a small protocol layer makes the excerpt reproducible.
retain(2, text=master.cells[1].source[master.cells[1].source.index('# CS1090A'):], reason='Title excerpt: omit only the embedded logo before the original title.')
add('markdown', 'This shared excerpt retains the original Section 5 explanation and worked examples. Read and run it before your team investigation. The common split reserves 111 patients; all fitting, resampling, and validation below use the other 331. The [source map](../validation/core-04-source-map.md) records the few repairs and the exact source cells.', 'opening')
retain(5)
retain(9)
retain(10)
add('code', '''%matplotlib inline
import hashlib
import json
from importlib.metadata import version
from pathlib import Path
from IPython.display import display
from sklearn.base import BaseEstimator
from sklearn.decomposition import PCA
from sklearn.model_selection import GridSearchCV, cross_validate

PROJECT_ROOT = next(
    parent for parent in (Path.cwd().resolve(), *Path.cwd().resolve().parents)
    if (parent / "data" / "study-design.json").is_file()
)
STUDY = json.loads((PROJECT_ROOT / "data" / "study-design.json").read_text())
FEATURES = STUDY["features"]
DEV_IDS = STUDY["split"]["development_row_ids"]
TEST_IDS = STUDY["split"]["test_row_ids"]
CV_SPLITS = [
    (np.array(fold["train_positions"]), np.array(fold["validation_positions"]))
    for fold in STUDY["cross_validation"]["folds"]
]
SEEDS = STUDY["seeds"]
design, saved_cv = STUDY, CV_SPLITS
pd.Series({name: version(name) for name in [
    "numpy", "pandas", "scikit-learn", "matplotlib", "jupyterlab", "nbinlineai", "nbconvert"
]}, name="installed version").to_frame()''', 'protocol')
retain(11)
retain(12)
retain(14)
retain(15)
retain(18)
retain(19, text=master.cells[18].source.replace('# The test rows are used only to report scores. Every fit uses X_dev.', '# The test rows remain reserved. Every fit and score below uses development rows.'), reason='Replace obsolete test-scoring comment; preserve original split code and row order.')
add('code', '''# Verify the original loader and split against the frozen project inputs.
data_path = PROJECT_ROOT / STUDY["dataset"]
assert hashlib.sha256(data_path.read_bytes()).hexdigest() == STUDY["dataset_sha256"]
raw = pd.read_csv(data_path, float_precision="round_trip")
for item in json.loads((PROJECT_ROOT / "data" / "manifest.json").read_text())["files"]:
    assert hashlib.sha256((PROJECT_ROOT / item["copy"]).read_bytes()).hexdigest() == item["sha256"]
expected_X = raw[FEATURES].copy()
expected_X["sex"] = (expected_X["sex"] == 2).astype(int)
np.testing.assert_array_equal(X.to_numpy(), expected_X.to_numpy())
np.testing.assert_array_equal(y.to_numpy(), raw[STUDY["target"]].to_numpy())
assert list(X_dev.index) == DEV_IDS and list(X_test.index) == TEST_IDS
assert len(X_dev) == 331 and len(X_test) == 111
assert set(DEV_IDS).isdisjoint(TEST_IDS)
assert list(X_dev.columns) == FEATURES == FULL
print("Original loader, saved row order, reserved split, and data hashes agree.")''', 'input-check')
retain(20)
retain(36)
retain(21)
retain(23)
retain(37)
retain(25)
retain(26, text=master.cells[25].source.replace('.fit(Z_dev_full, y_dev)', '.fit(X_dev[FULL], y_dev)'), reason='Pass raw predictors to the original scaling pipeline; remove the second standardization.')
retain(28)
retain(29)
retain(33)
retain(31)
add('markdown', 'These are conditional associations in the fitted model, rather than causal effects. Standardizing a predictor changes the slope units; it does not change which other measurements the model holds fixed.', 'conditional-note')
retain(38)
retain(39)
add('markdown', 'The original helper below standardizes again within each patient resample. Its coefficient therefore uses that resample\'s own predictor standard deviation. These intervals describe that standardized-coefficient statistic. A later investigation can instead convert every fit to one fixed development-set standard deviation; those are different coefficient units. The bootstrap resamples observed patients and does not generate data under a null hypothesis.', 'bootstrap-units')
retain(42)
add('code', '''# Restore the names required by the original interval table below.
bootstrap_coefs = pd.DataFrame(full_boot, columns=FULL)
ols_coefs = ols_coefs_full
full_boot_summary["bootstrap_sd"] = bootstrap_coefs.std()''', 'bootstrap-aliases')
retain(41, reason='Move the unchanged original interval code after its bootstrap helper and name bridge.')
retain(46)
add('markdown', 'Treat percentile-interval exclusion as an approximate uncertainty summary under patient sampling assumptions. It is not an exact conditional t test, and the fraction of positive bootstrap coefficients is not a null-model p value.', 'bootstrap-caution')
retain(49)
retain(54)
retain(55)
retain(56)
retain(57)
retain(58, text=master.cells[57].source.replace('0.897', '0.902'), reason='Update the correlation to the value on the unchanged saved development rows (0.902165...).')
retain(62)
add('markdown', r'Here each standardized development column has squared centered length $n$, so the displayed standard-error formula applies to these slope units under independent, common-variance linear-model errors. For an unstandardized column, the denominator is $\sqrt{\sum_i(x_{ij}-\bar x_j)^2}$. VIF describes the chosen conditioning set; it is not a rule for deciding which predictors to delete.', 'vif-units')
retain(63)
retain(64, text=master.cells[63].source.replace('approx1.51', 'approx1.56').replace('approx1.46', 'approx1.45').replace('approx59', 'approx62').replace('approx39', 'approx41'), reason='Update only rounded VIF numbers for the saved development rows; leave the original explanation intact.')
retain(71)
retain(70)
retain(72)
retain(73)
retain(76)
add('code', '''# Keep the original fitted objects and expose the shared team-notebook API.
def make_regression(estimator: BaseEstimator) -> Pipeline:
    return Pipeline([("scale", StandardScaler()), ("model", estimator)])

ols_original = ols
ols = Pipeline([
    ("scale", ols_original.named_steps["preprocess"].named_steps["standardscaler"]),
    ("model", ols_original.named_steps["model"]),
])
np.testing.assert_array_equal(ols.predict(X_dev), ols_original.predict(X_dev))
ols_coefficients = ols_coefs_full
coefficient_comparison = pd.DataFrame({
    "OLS coefficient per development SD": ols_coefficients,
    "correlation with outcome, one predictor at a time": X_dev.corrwith(y_dev),
})''', 'api-bridge')
from_recap(11, 'Retain the requested all-ten-predictor PCA recap from core03 verbatim.')
from_recap(12, 'Retain the existing three-panel plot verbatim, including cell id cd417a52.')
from_recap(13, 'Retain the existing PCA spread interpretation verbatim.')
add('markdown', 'The SVD table above divides squared singular values by $n$. Scikit-learn\'s PCA table divides by $n-1$. The two tables describe the same directions and differ only by this variance convention. No outcome is used to choose a principal direction.', 'svd-pca-convention')
retain(89)
ridge_text = master.cells[89].source.replace('As $\\alpha$ grows, ridge **shrinks** every\ncoefficient toward zero.', 'As $\\alpha$ grows, ridge **shrinks** every coefficient in the orthogonal\nprincipal-direction basis toward zero. A coefficient on an original predictor need not move monotonically.').replace('have been centered, like we have done,', 'have been centered for the derivation,').replace('As a practical thing we will always center before doing the ridge:', 'For the directional derivation:')
retain(90, text=ridge_text, reason='Correct shrinkage to principal-direction coefficients; clarify centering is for the derivation while sklearn fits an unpenalized intercept.')
retain(91)
retain(94)
retain(95)
add('code', '''for (train, valid), (saved_train, saved_valid) in zip(kfold.split(X_dev), CV_SPLITS):
    np.testing.assert_array_equal(train, saved_train)
    np.testing.assert_array_equal(valid, saved_valid)''', 'fold-check')
retain(97, text=master.cells[96].source.replace('`RidgeCV`', '`GridSearchCV` around the complete scaling-and-ridge pipeline').replace('best mean validation score', 'best mean validation R²'), reason='Match the repaired whole-pipeline search and explicitly name the score.')
retain(98)
retain(100, text='''# Select alpha with a fresh scaler fitted only on each fold's training rows.
ridge_search = GridSearchCV(
    make_model(Ridge()), {"model__alpha": ridge_alphas},
    cv=CV_SPLITS, scoring="r2",
).fit(X_dev, y_dev)
ridge_cv = ridge_search.best_estimator_
ridge_alpha_full = ridge_search.best_params_["model__alpha"]
ridge_alpha_full''', reason='Replace internal RidgeCV after global scaling with GridSearchCV around the original full pipeline. Keep the same alpha grid and five folds; select by mean fold R² (the original RidgeCV criterion).')
add('markdown', 'This search selects a setting using development folds. Its minimum score is a tuning result, not an independent estimate of the tuned model\'s future error. A team comparing tuned methods will need an outer validation loop. The OLS scores below use the same saved folds without a tuning step.', 'tuning-scope')
retain(102)
retain(103)
from_recap(15, 'Retain the existing fold-score definitions and training-only preprocessing guidance.')
from_recap(16, 'Retain the checked shared OLS validation table and compatibility variables.')
retain(110)
lasso_text = master.cells[110].source.replace('$$\\sum_{i=1}^{n}', '$$\\frac{1}{2n}\\sum_{i=1}^{n}')
retain(111, text=lasso_text, reason='Use sklearn Lasso normalization SSE/(2n) + alpha*L1 so the formula matches the original alpha=2 code.')
retain(112)
retain(113)
retain(114)
add('markdown', 'The lasso value $\\alpha=2$ is the original illustration, not a setting selected or evaluated here. Zero coefficients depend on the model, penalty, and sampled patients. The selection-stability team will test how often those zeros persist.', 'lasso-scope')
retain(143)
add('markdown', 'The six follow-ons investigate conditioning sets, principal directions and prediction, sparse-selection stability, expanded features, conditional hypotheses, and intervals for means and individuals. Keep the shared patients, folds, and seeds. State the units and the repeated fitting procedure before comparing results. No reserved test outcome has been used for fitting, tuning, or scoring.', 'followons')
add('code', '''# Numerical audit only; the independent checker replays these statistics.
core_receipt = {
    "development_rows": len(X_dev), "test_rows_reserved": len(X_test),
    "ols_coefficients": ols_coefficients.to_list(),
    "bootstrap_draws": len(full_boot),
    "bootstrap_quantiles": np.quantile(full_boot, [0.025, 0.5, 0.975], axis=0).tolist(),
    "bootstrap_sd": bootstrap_coefs.std().tolist(),
    "bootstrap_first": full_boot[0].tolist(),
    "bootstrap_positive": (full_boot > 0).mean(axis=0).tolist(),
    "vif": vif_dev_full["VIF"].tolist(),
    "svd_variances_n": direction_variance.tolist(),
    "svd_directions": Vt.tolist(),
    "pca_components": pca.components_.tolist(),
    "pca_variances": pca.explained_variance_.tolist(),
    "pca_variance_ratios": pca.explained_variance_ratio_.tolist(),
    "ridge_alpha": float(ridge_alpha_full),
    "ridge_coefficients": coefficients(ridge_cv, FULL).tolist(),
    "ridge_multipliers": shrink_full.tolist(),
    "ridge_mean_fold_r2": ridge_search.cv_results_["mean_test_score"].tolist(),
    "lasso_coefficients": coefs.tolist(),
    "lasso_dual_gap": float(lasso[-1].dual_gap_),
    "lasso_iterations": int(lasso[-1].n_iter_),
    "cv_rmse": cv_fold_scores["RMSE"].to_list(),
    "cv_r2": cv_fold_scores["R2"].to_list(),
    "preprocessing_uses_fold_training_only": True,
    "test_used_for_fitting_or_scoring": False,
}
print(json.dumps(core_receipt, indent=2))''', 'receipt')
notebook = nbformat.v4.new_notebook(cells=cells, metadata={
    'kernelspec': {'display_name': 'Section 5 (project uv)', 'language': 'python', 'name': 'section05-core'},
    'language_info': {'name': 'python', 'version': '3.13.3'},
    'section05': {'revision': '04', 'original_master': 'cs1090a_sec05.ipynb', 'source_map': 'validation/core-04-source-map.json'},
})
nbformat.validate(notebook)
nbformat.write(notebook, DEST)
proof = {'schema': 1, 'source_sha256': hashlib.sha256(MASTER.read_bytes()).hexdigest(), 'recap_sha256': hashlib.sha256(RECAP.read_bytes()).hexdigest(), 'destination': str(DEST.relative_to(ROOT)), 'destination_sha256': hashlib.sha256(DEST.read_bytes()).hexdigest(), 'cells': mapping, 'omissions': [
    {'source_cells': [24, 30, 101], 'reason': 'Reserved test transformations and scoring are outside the shared development-only recipe.'},
    {'source_cells': [40, 45], 'reason': 'Incomplete or stale bootstrap attempts; retain the actual runnable original helper 42 and repair names for interval cell 41.'},
    {'source_cells': [47], 'reason': 'Coefficient instability does not by itself imply prediction instability.'},
    {'source_cells': list(range(65, 70)), 'reason': 'S1/S2-only example omitted as requested; retain all-ten-predictor SVD and existing PCA views.'},
    {'source_cells': [75, 77, 78, 88], 'reason': 'Historical loading numbers or unqualified association of high predictor variance with prediction signal; retain full SVD and the explicit variance/prediction distinction.'},
    {'source_cells': [93], 'reason': 'Unsupported claim that validation leakage changes tuning very little; whole-pipeline tuning repairs the leakage.'},
    {'source_cells': list(range(115, 143)), 'reason': 'Full lasso tuning, coefficient paths, and additional investigations remain team follow-ons.'},
]}
(ROOT / 'validation/core-04-source-map.json').write_text(json.dumps(proof, indent=2) + '\n')
counts = Counter((m.get('source_file', 'protocol'), m['mode']) for m in mapping)
lines = ['# Core 04 source map', '', 'Core 04 restores the original Section 5 explanation and worked code from `cs1090a_sec05.ipynb`.', 'Original files, previous core revisions, patient rows, and saved folds remain unchanged.', 'The JSON map binds every retained cell to its original text hash and records a diff for every change.', '', 'The four displayed figures are the original bootstrap forest, the original full correlation heatmap, the retained three-panel PCA recap, and the original ridge directional multipliers.', 'The PCA plot keeps cell ID `cd417a52` and its core03 source verbatim.', '', '| Source | Mode | Cells |', '| --- | --- | ---: |']
for (file, mode), count in counts.items():
    lines.append(f'| {file} | {mode} | {count} |')
lines += ['', '## Changes required to run the excerpt', '', '- The original raw-data loader and split are retained. New checks bind them to the frozen CSV, patient order, data hashes, and saved validation folds.', '- The OLS fit now passes raw predictors into its scaling pipeline. The original fit passed already standardized predictors through that scaler again.', '- The original 3,000-draw bootstrap helper is unchanged. Its coefficients use the standard deviation of each resample. A short note distinguishes this statistic from fixed-development-SD coefficients used in later investigations.', '- The interval table is unchanged but follows its helper. A small bridge defines its missing names and the standard-error column mentioned by the original prose.', '- Correlation and VIF prose retain their wording; only rounded numbers change to match the saved development rows.', '- The ridge prose specifies shrinkage along principal directions and makes centering an algebraic convention. The response is not silently replaced by a centered target.', '- Ridge tuning searches the whole original pipeline within each saved fold. It keeps the original alpha grid and selects by mean fold R², matching the original criterion. The tuning minimum is not presented as a performance estimate.', '- The lasso objective uses the scikit-learn normalization that matches the original alpha of two.', '- A compatibility view reuses the original fitted scaler and regression object under the core03 step names. It checks identical predictions. The original modeling helpers remain available.', '- Project-root discovery checks the current directory and every parent. This supports notebooks staged in nested project folders.', '', '## Cell-level record', '', 'Cell positions below use one-based numbering.', '', '| Core cell | ID | Original cell | Mode | Reason |', '| ---: | --- | --- | --- | --- |']
for m in mapping:
    origin = f"{m['source_file']}:{m['source_cell']}" if 'source_file' in m else 'New protocol'
    lines.append(f"| {m['destination_cell']} | {m['destination_id']} | {origin} | {m['mode']} | {m['reason']} |")
lines += ['', '## Deliberate omissions', '', 'The excerpt leaves test scoring, incomplete historical attempts, coefficient paths, and full follow-on investigations out of the common start.', 'It also omits the two-column example and passages that equate predictor variance with predictive usefulness.', 'The JSON map lists the relevant source cell numbers and reasons.', 'No companion-notebook material is needed.', '']
(ROOT / 'validation/core-04-source-map.md').write_text('\n'.join(lines))
print(f'Built {len(cells)} cells; {sum(c.cell_type == "code" for c in cells)} code cells.')
print(dict(counts))
