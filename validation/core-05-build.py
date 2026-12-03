"""Build the small common start from original Section 5 cells and shared protocol."""
from copy import deepcopy
from pathlib import Path
import difflib
import hashlib
import json
import nbformat

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / 'cs1090a_sec05.ipynb'
RECAP = ROOT / 'notebooks/section05_common_core_03.ipynb'
DEST = ROOT / 'notebooks/section05_common_core_05.ipynb'
master, recap = nbformat.read(MASTER, 4), nbformat.read(RECAP, 4)
cells, mapping = [], []

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def retain(number, *, origin=master, path=MASTER, text=None, reason='Original cell retained verbatim.'):
    old = origin.cells[number - 1]
    cell = deepcopy(old)
    cell.metadata = {}
    if cell.cell_type == 'code':
        cell.execution_count, cell.outputs = None, []
    if text is not None:
        cell.source = text
    entry = {
        'destination_cell': len(cells) + 1, 'destination_id': cell.id,
        'cell_type': cell.cell_type, 'source_file': str(path.relative_to(ROOT)),
        'source_cell': number, 'source_id': old.id,
        'source_text_sha256': digest(old.source),
        'destination_text_sha256': digest(cell.source),
        'mode': 'exact' if cell.source == old.source else 'adapted', 'reason': reason,
    }
    if cell.source != old.source:
        entry['diff'] = ''.join(difflib.unified_diff(old.source.splitlines(True), cell.source.splitlines(True), fromfile=f'original-cell-{number}', tofile=f'core05-cell-{len(cells)+1}'))
    cell.metadata['core05_source'] = {k: entry[k] for k in ['source_file','source_cell','source_id','mode']}
    cells.append(cell)
    mapping.append(entry)

def add(kind, text, label, originals=None):
    cell = (nbformat.v4.new_code_cell if kind == 'code' else nbformat.v4.new_markdown_cell)(text)
    cell.id = 'c05-' + label
    cell.metadata['core05_source'] = {'mode': 'bridge', 'reason': label}
    entry = {'destination_cell': len(cells)+1, 'destination_id': cell.id, 'cell_type': kind,
             'mode': 'bridge', 'destination_text_sha256': digest(text), 'reason': label}
    if originals:
        entry['verbatim_segments'] = []
        for number in originals:
            original = master.cells[number-1]
            assert original.source in text
            entry['verbatim_segments'].append({'source_file': MASTER.name, 'source_cell': number,
                'source_id': original.id, 'source_text_sha256': digest(original.source)})
    cells.append(cell)
    mapping.append(entry)

add('markdown', '''# Shared start: coefficients, overlap, and prediction

Read and run this notebook before your team investigation. We use the original diabetes patients throughout. The common start establishes what an OLS coefficient means, why correlated predictors complicate that interpretation, and how we check prediction on patients left out of fitting. Each team then develops its own investigation.''', 'title')
retain(5, text='## Data and units\n\n' + master.cells[4].source, reason='Add a meaningful peer-level heading; retain the original data paragraph.')
retain(10)
retain(11)
retain(12)
add('code', '\n\n'.join(master.cells[i-1].source for i in [14,15,18]), 'predictors', originals=[14,15,18])
add('markdown', '''## Shared patients and software

We keep the saved 331 development patients and reserve the other 111. Fit, tune, resample, and compare methods using development rows only. The saved folds and seeds make results comparable across teams. The code checks the original loader against the frozen data and uses the project's locked environment, including nbinlineai.''', 'split-heading')
original_split = master.cells[18].source.replace('# The test rows are used only to report scores. Every fit uses X_dev.', '# The test rows remain reserved; every fit and score below uses development rows.')
add('code', '''%matplotlib inline
import hashlib
import json
from importlib.metadata import version
from pathlib import Path
from IPython.display import display
from sklearn.base import BaseEstimator
from sklearn.decomposition import PCA
from sklearn.model_selection import cross_validate

PROJECT_ROOT = next(
    parent for parent in (Path.cwd().resolve(), *Path.cwd().resolve().parents)
    if (parent / "data" / "study-design.json").is_file()
)
STUDY = json.loads((PROJECT_ROOT / "data" / "study-design.json").read_text())
FEATURES = STUDY["features"]
DEV_IDS, TEST_IDS = (STUDY["split"][key] for key in ["development_row_ids", "test_row_ids"])
CV_SPLITS = [(np.array(f["train_positions"]), np.array(f["validation_positions"]))
             for f in STUDY["cross_validation"]["folds"]]
SEEDS = STUDY["seeds"]
design, saved_cv = STUDY, CV_SPLITS
data_path = PROJECT_ROOT / STUDY["dataset"]
assert hashlib.sha256(data_path.read_bytes()).hexdigest() == STUDY["dataset_sha256"]
raw = pd.read_csv(data_path, float_precision="round_trip")
expected_X = raw[FEATURES].copy()
expected_X["sex"] = (expected_X["sex"] == 2).astype(int)
np.testing.assert_array_equal(X.to_numpy(), expected_X.to_numpy())
np.testing.assert_array_equal(y.to_numpy(), raw[STUDY["target"]].to_numpy())
''' + original_split + '''
assert list(X_dev.index) == DEV_IDS and list(X_test.index) == TEST_IDS
assert set(DEV_IDS).isdisjoint(TEST_IDS) and FEATURES == FULL
pd.Series({name: version(name) for name in [
    "numpy", "pandas", "scikit-learn", "jupyterlab", "nbinlineai", "nbconvert"
]}, name="installed version").to_frame()''', 'study-protocol')
mapping[-1]['adapted_segments'] = [{'source_file': MASTER.name, 'source_cell': 19,
    'source_id': master.cells[18].id, 'source_text_sha256': digest(master.cells[18].source),
    'reason': 'Original split retained; comment now states that reserved outcomes are unused.'}]
retain(36, text='## Fit and read a conditional coefficient\n\n' + master.cells[35].source, reason='Add a peer-level heading; retain the original standardization explanation.')
add('code', '\n\n'.join(master.cells[i-1].source for i in [21,25,28]), 'original-helpers', originals=[21,25,28])
retain(26, text=master.cells[25].source.replace('.fit(Z_dev_full, y_dev)', '.fit(X_dev[FULL], y_dev)'), reason='Use raw predictors as the input to the original scaling pipeline; avoid double standardization.')
add('code', master.cells[28].source.split('\nols_coefs_full.round(1)')[0] + '''
ols_coefficients = ols_coefs_full
coefficient_comparison = pd.DataFrame({
    "OLS coefficient per development SD": ols_coefs_full,
    "correlation with outcome, one predictor at a time": X_dev.corrwith(y_dev),
})
coefficient_comparison.round(3)''', 'conditioning-table')
mapping[-1]['adapted_segments'] = [{'source_file': MASTER.name, 'source_cell': 29,
    'source_id': master.cells[28].id, 'source_text_sha256': digest(master.cells[28].source),
    'reason': 'Retain original coefficient assignment and show the marginal-correlation comparison alongside it.'},
    {'source_file': MASTER.name, 'source_cell': 33, 'source_id': master.cells[32].id,
     'source_text_sha256': digest(master.cells[32].source),
     'reason': 'Keep the original marginal correlations, displayed in feature order beside the slopes rather than sorted separately.'}]
retain(31, text=master.cells[30].source.replace('which Part 2 measures.', 'which the team investigations measure.'), reason='Repair the historical Part 2 cross-reference for the short shared start.')
add('markdown', r'''## What the other predictors leave over

For predictor $x_j$, temporarily make $x_j$ the response and regress it on **all the other predictors**. Let the resulting $R^2$ be called $R_j^2$. Then $1-R_j^2$ is the fraction of the predictor's variance that is **not reconstructible from the other predictors**.

The **variance inflation factor** is $VIF_j=1/(1-R_j^2)$. Little leftover variation makes a conditional slope hard to estimate precisely. T1 develops this calculation; the common start does not fit the auxiliary models. The cholesterol comparison is an association conditional on the specified controls, rather than a causal effect.''', 'overlap')
mapping[-1]['derived_from'] = {'source_file': MASTER.name, 'source_cell': 62,
    'source_id': master.cells[61].id, 'source_text_sha256': digest(master.cells[61].source),
    'reason': 'Keep the original auxiliary-regression and leftover-fraction definitions in compact inline form; omit the derivation, table, and feature comparisons.'}
retain(39, text='## Patient resampling and coefficient stability\n\n' + master.cells[38].source + '\n\nA coefficient\'s size and its sample-to-sample stability are different. A team must state which fitting procedure it repeats, including scaling and any penalty selection. Keep the coefficient units fixed or explain why they vary between resamples.', reason='Keep the original patient-bootstrap principle; add a short instruction about the repeated procedure and units. No bootstrap fit belongs in the shared core.')
retain(11, origin=recap, path=RECAP, text=recap.cells[10].source.replace('### PCA recap using the same patients and all ten predictors', '## PCA recap using the same patients and all ten predictors'), reason='Retain the requested recap; make its heading a peer of the other common sections.')
retain(12, origin=recap, path=RECAP, text=recap.cells[11].source.replace('ols.named_steps["scale"]', 'ols.named_steps["preprocess"]'), reason='Change only the scaler lookup to the original OLS pipeline name. Keep plot id cd417a52 and every plotting line.')
add('code', '''# Shared design alias used by the original branch geometry code.
Z_dev_full = Z_dev
full_prep = ols.named_steps["preprocess"]

def make_regression(estimator: BaseEstimator) -> Pipeline:
    return Pipeline([("scale", StandardScaler()), ("model", estimator)])''', 'branch-interface')
retain(13, origin=recap, path=RECAP, text=recap.cells[12].source.replace('The team investigation will compare', 'T2 will compare'), reason='Keep the predictor-spread distinction and name T2 as the owner of PCR/ridge comparisons.')
retain(15, origin=recap, path=RECAP, text=recap.cells[14].source.replace('## 6. Measure prediction with data left out of fitting', '## Measure prediction on patients left out of fitting'), reason='Retain the checked fold definitions and guidance; remove the old section number.')
retain(16, origin=recap, path=RECAP, reason='Keep the same five-fold OLS baseline and actual fitted-scaler checks.')
add('markdown', '''## Continue with your team

Continue with your assigned excursion in the [excursion guide](../FOLLOW_ON_TOPICS.md). The excursions develop the questions introduced here, including how changing the controls affects OLS, ridge, and lasso. Use these same patients and folds. Keep a claim about coefficients separate from a claim about prediction. No reserved test outcome has been used to fit, tune, or score this common start.''', 'continue')
contract = ['PROJECT_ROOT','STUDY','design','raw','data_path','FEATURES','FULL','REDUCED','predictors',
    'X','y','X_dev','y_dev','X_test','y_test','DEV_IDS','TEST_IDS','CV_SPLITS','saved_cv','SEEDS',
    'make_preprocessor','make_model','standardized_ols','coefficients','make_regression','ols',
    'ols_coefs_full','ols_coefficients','coefficient_comparison','full_prep','Z_dev_full','Z_dev',
    'pca','pca_scores','pca_variance','cv_result','cv_fold_scores',
    'np','pd','plt','display','LinearRegression','StandardScaler','Pipeline','PCA','cross_validate']
add('code', '''# Build record: numerical evidence for an independent replay.
core_receipt = {
    "development_rows": len(X_dev), "test_rows_reserved": len(X_test),
    "development_ids": X_dev.index.tolist(), "reserved_ids": X_test.index.tolist(),
    "ols_coefficients": ols_coefs_full.to_list(),
    "marginal_correlations": X_dev.corrwith(y_dev).to_list(),
    "pca_components": pca.components_.tolist(),
    "pca_variances": pca.explained_variance_.tolist(),
    "pca_variance_ratios": pca.explained_variance_ratio_.tolist(),
    "cv_rmse": cv_fold_scores["RMSE"].to_list(), "cv_r2": cv_fold_scores["R2"].to_list(),
    "cv_scaler_means": [fit.named_steps["scale"].mean_.tolist() for fit in cv_result["estimator"]],
    "cv_scaler_n": [int(fit.named_steps["scale"].n_samples_seen_) for fit in cv_result["estimator"]],
    "ols_pipeline_steps": list(ols.named_steps),
    "test_used_for_fitting_or_scoring": False,
}
display({"application/json": core_receipt,
         "text/plain": "Shared core checked: 331 development patients, five validation folds, 111 reserved patients."}, raw=True)''', 'receipt')
metadata = {'kernelspec': {'display_name':'Section 5 (project uv)','language':'python','name':'section05-core'},
    'language_info': {'name':'python','version':'3.13.3'},
    'section05': {'revision':'05','source_map':'validation/core-05-source-map.json'}}
book = nbformat.v4.new_notebook(cells=cells, metadata=metadata)
nbformat.validate(book)
nbformat.write(book, DEST)
proof = {'schema':1,'source_sha256':hashlib.sha256(MASTER.read_bytes()).hexdigest(),
    'recap_sha256':hashlib.sha256(RECAP.read_bytes()).hexdigest(),
    'destination':str(DEST.relative_to(ROOT)),'destination_sha256':hashlib.sha256(DEST.read_bytes()).hexdigest(),
    'cells':mapping,'specialized_results_excluded':['fitted bootstrap arrays/distributions','full VIF table and standard-error derivation','SVD singular values/loadings','ridge/lasso tuning and paths']}
(ROOT / 'validation/core-05-source-map.json').write_text(json.dumps(proof,indent=2)+'\n')
(ROOT / 'validation/core-05-interface.json').write_text(json.dumps({
    'provided_symbols':contract,'ols_pipeline_steps':['preprocess','model'],
    'make_model_steps':['preprocess','model'],'make_regression_steps':['scale','model'],
    'PCA_cell_id':'cd417a52','PCA_transform_lookup':'ols.named_steps["preprocess"]',
    'not_provided':['d','U','Vt','direction_variance','full_boot','full_boot_summary','vif_dev_full','ridge_cv','ridge_alpha_full','lasso'],
    'branch_repairs_required':{'T1':'Compute its own SVD before using d.','T3':'Fit or remove the stale ridge_cv coefficient comparison.'},
    'root_discovery':'First of cwd and all parents with data/study-design.json',
    'reserved_outcomes_used_for_analysis':False},indent=2)+'\n')
counts = {mode:sum(m['mode']==mode for m in mapping) for mode in ['exact','adapted','bridge']}
lines = ['# Core 05 source map','',
    'Core 05 is the short shared start. It keeps the original data, units, OLS helpers, conditioning example, and patient-bootstrap principle.',
    'The requested PCA recap and the checked five-fold OLS baseline remain. Fitted resampling distributions and specialized models belong to the team branches.',
    'The original files and every earlier core revision remain unchanged.','',
    '## Scope and interface','',
    'The source has one main heading and peer headings for each part of the shared start.', '',
    'The figure shows three views of the ten-predictor PCA scores.',
    'The plot keeps cell ID `cd417a52`. Only its scaler lookup changes, from `scale` to the original pipeline name `preprocess`.',
    '', 'The JSON interface lists the exact shared symbols. T1 must supply its own SVD. T3 must supply or remove its ridge comparison.',
    'Data-root discovery checks the current directory and all parents, so nested staging folders use the same frozen inputs.','',
    '## Necessary repairs','',
    '- The OLS pipeline receives raw predictors. The original cell passed standardized predictors through a second scaler.',
    '- The original split code stays. Its comment now states that test patients are reserved.',
    '- The conditioning discussion points to team investigations rather than a removed Part 2.',
    '- Section headings have meaningful names and share one level.',
    '- The VIF definition stays brief. Its auxiliary fits, table, and derivation belong to T1.',
    '- The numerical build record uses a JSON display payload with a short reading-copy message.',
    '- The closing route points to the excursion guide and includes changed-controls penalty questions without fixing the number of teams.','',
    '## Cell record','',
    'Cell positions use one-based numbering. The JSON map records text hashes and diffs for each changed source cell.',
    'Some bridge cells join unchanged original code segments. The map records each segment separately.','',
    '| Core cell | ID | Source | Mode | Reason |','| ---: | --- | --- | --- | --- |']
for m in mapping:
    origin=f"{m['source_file']}:{m['source_cell']}" if 'source_file' in m else ', '.join(f"{v['source_file']}:{v['source_cell']}" for v in m.get('verbatim_segments',[]) + m.get('adapted_segments',[]) + ([m['derived_from']] if 'derived_from' in m else [])) or 'New bridge or protocol'
    lines.append(f"| {m['destination_cell']} | {m['destination_id']} | {origin} | {m['mode']} | {m['reason']} |")
lines += ['', '## Deliberate exclusions','',
    'The common start does not calculate bootstrap intervals, a full VIF table, SVD loadings, ridge or lasso penalties, or coefficient paths.',
    'Those calculations appear in their team investigations. There is no additional dataset or two-predictor example.',
    'No test outcome is used for fitting, tuning, or scoring.','']
(ROOT / 'validation/core-05-source-map.md').write_text('\n'.join(lines))
print(f'Built core05: {len(cells)} cells; {sum(c.cell_type=="code" for c in cells)} code cells; {counts}')
