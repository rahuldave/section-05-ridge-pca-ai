"""Check original-source provenance and independently replay the common core."""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STEM = "section05_common_core_04"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def least_squares_predictions(train_x, train_y, predict_x):
    """Fit training-only scaling and an intercept with NumPy."""
    mean, scale = train_x.mean(axis=0), train_x.std(axis=0, ddof=0)
    z = (train_x - mean) / scale
    params = np.linalg.lstsq(np.column_stack([np.ones(len(z)), z]), train_y, rcond=None)[0]
    return params[1:], params[0] + ((predict_x - mean) / scale) @ params[1:]


def main() -> None:
    receipt = json.loads((ROOT / "outputs" / f"{STEM}.receipt.json").read_text())
    bound = {
        "source_sha256": ROOT / receipt["source"],
        "study_design_sha256": ROOT / "data/study-design.json",
        "data_sha256": ROOT / "data/diabetes_raw.csv",
        "lock_sha256": ROOT / "uv.lock",
        "executed_sha256": ROOT / "outputs" / f"{STEM}.ipynb",
        "html_sha256": ROOT / "outputs" / f"{STEM}.html",
        "source_map_sha256": ROOT / "validation/core-04-source-map.json",
    }
    for field, path in bound.items():
        assert sha256(path) == receipt[field], f"Stale or altered artifact: {path}"
    for manifest in [ROOT / "source-manifest.json", ROOT / "data/manifest.json"]:
        for item in json.loads(manifest.read_text())["files"]:
            assert sha256(ROOT / item["copy"]) == item["sha256"]
    source = nbformat.read(ROOT / receipt["source"], as_version=4)
    executed = nbformat.read(ROOT / "outputs" / f"{STEM}.ipynb", as_version=4)
    for notebook in [source, executed]:
        nbformat.validate(notebook)
    assert [(c.id, c.cell_type, c.source) for c in source.cells] == [
        (c.id, c.cell_type, c.source) for c in executed.cells
    ]
    assert len({c.id for c in source.cells}) == len(source.cells)
    assert not any(any(ord(ch) < 32 and ch not in '\n\r\t' for ch in c.source) for c in source.cells)
    code = [c for c in executed.cells if c.cell_type == "code"]
    assert [c.execution_count for c in code] == list(range(1, len(code) + 1))
    assert not any(o.output_type == "error" for c in code for o in c.get("outputs", []))
    stderr = ''.join(o.text for c in code for o in c.outputs if o.output_type == 'stream' and o.name == 'stderr')
    assert 'ConvergenceWarning' not in stderr
    figures = [
        (i, c, j, o) for i, c in enumerate(executed.cells, 1)
        for j, o in enumerate(c.get("outputs", [])) if "image/png" in o.get("data", {})
    ]
    assert len(figures) == 4, f"Expected four figures, got {len(figures)}"
    assert [c.id for _, c, _, _ in figures] == [
        '84fd82f4-44cc-4e38-88cc-317847345866', '69f64128', 'cd417a52', '20cfb2d5'
    ]
    for number, ((position, cell, output_position, output), saved) in enumerate(zip(figures, receipt['figures']), 1):
        png = base64.b64decode(output['data']['image/png'])
        assert hashlib.sha256(png).hexdigest() == saved['png_sha256']
        assert (position, cell.id, output_position) == (saved['cell_position'], saved['cell_id'], saved['output_position'])
        preview_dir = ROOT / 'work/core-r4/figures'
        preview_dir.mkdir(parents=True, exist_ok=True)
        (preview_dir / f'core-04-figure-{number}.png').write_bytes(png)

    # Every claimed original cell is hash-matched, including all original bootstrap code.
    mapping = json.loads((ROOT / 'validation/core-04-source-map.json').read_text())
    assert mapping['destination_sha256'] == receipt['source_sha256']
    assert sha256(ROOT / 'cs1090a_sec05.ipynb') == mapping['source_sha256']
    assert sha256(ROOT / 'notebooks/section05_common_core_03.ipynb') == mapping['recap_sha256']
    cache = {}
    for entry, cell in zip(mapping['cells'], source.cells):
        assert entry['destination_id'] == cell.id
        assert entry['destination_text_sha256'] == text_sha(cell.source)
        if 'source_file' in entry:
            origin = cache.setdefault(entry['source_file'], nbformat.read(ROOT / entry['source_file'], 4))
            old = origin.cells[entry['source_cell'] - 1]
            assert old.id == entry['source_id']
            assert text_sha(old.source) == entry['source_text_sha256']
            assert (old.source == cell.source) == (entry['mode'] == 'exact')
            if entry['mode'] != 'exact':
                assert entry.get('diff')
    pca_cell = next(c for c in source.cells if c.id == 'cd417a52')
    assert pca_cell.source == next(c for c in cache['notebooks/section05_common_core_03.ipynb'].cells if c.id == 'cd417a52').source

    summary = json.loads(''.join(o.text for o in code[-1].outputs if o.output_type == 'stream'))
    study = json.loads((ROOT / 'data/study-design.json').read_text())
    frame = pd.read_csv(ROOT / study['dataset'], float_precision='round_trip')
    features = study['features']
    predictors = frame[features].copy()
    predictors['sex'] = (predictors['sex'] == 2).astype(int)
    dev, test = study['split']['development_row_ids'], study['split']['test_row_ids']
    assert len(dev) == 331 and len(test) == 111 and set(dev).isdisjoint(test)
    assert set(dev) | set(test) == set(range(len(frame)))
    x = predictors.iloc[dev].to_numpy()
    y = frame[study['target']].iloc[dev].to_numpy()
    n, p = x.shape
    z = (x - x.mean(axis=0)) / x.std(axis=0, ddof=0)
    coefficients, _ = least_squares_predictions(x, y, x)
    np.testing.assert_allclose(coefficients, summary['ols_coefficients'], atol=1e-9, rtol=1e-10)

    # The unchanged helper estimates standardized slopes using EACH resample's SD.
    assert summary['bootstrap_draws'] == 3000
    rng = np.random.default_rng(12345)
    boot = np.empty((3000, p))
    for b in range(len(boot)):
        rows = rng.integers(0, n, n)
        boot[b], _ = least_squares_predictions(x[rows], y[rows], x[rows])
    np.testing.assert_allclose(boot[0], summary['bootstrap_first'], atol=1e-8)
    np.testing.assert_allclose(np.quantile(boot, [.025, .5, .975], axis=0), summary['bootstrap_quantiles'], atol=1e-8)
    np.testing.assert_allclose(boot.std(axis=0, ddof=1), summary['bootstrap_sd'], atol=1e-8)
    np.testing.assert_array_equal((boot > 0).mean(axis=0), summary['bootstrap_positive'])
    vif = np.diag(np.linalg.inv(np.corrcoef(z, rowvar=False)))
    np.testing.assert_allclose(vif, summary['vif'], atol=1e-9)
    quantiles = np.quantile(boot, [.025, .975], axis=0)
    excludes = (quantiles[0] > 0) | (quantiles[1] < 0)
    assert [features[j] for j in np.flatnonzero(excludes)] == ['sex', 'bmi', 'bp', 's5']

    eigenvalues, eigenvectors = np.linalg.eigh(np.cov(z, rowvar=False, ddof=1))
    eigenvalues, eigenvectors = eigenvalues[::-1], eigenvectors[:, ::-1]
    components = np.array(summary['pca_components'])
    np.testing.assert_allclose(components @ components.T, np.eye(p), atol=1e-12)
    np.testing.assert_allclose(summary['pca_variances'], eigenvalues, atol=1e-10)
    np.testing.assert_allclose(summary['pca_variance_ratios'], eigenvalues / eigenvalues.sum(), atol=1e-12)
    np.testing.assert_allclose(np.abs(components @ eigenvectors), np.eye(p), atol=1e-10)
    np.testing.assert_allclose(summary['svd_variances_n'], eigenvalues * (n - 1) / n, atol=1e-10)
    np.testing.assert_allclose(np.abs(np.array(summary['svd_directions']) @ eigenvectors), np.eye(p), atol=1e-10)
    assert eigenvalues[0] > eigenvalues[1] > eigenvalues[-2] > eigenvalues[-1] > 0

    rmse_values, r2_values, validation_rows = [], [], []
    grids = np.logspace(-3, 3, 160)
    ridge_scores, ridge_errors = [], []
    for fold in study['cross_validation']['folds']:
        train, valid = np.array(fold['train_positions']), np.array(fold['validation_positions'])
        assert set(train).isdisjoint(valid) and set(train) | set(valid) == set(range(n))
        validation_rows.extend(valid.tolist())
        _, predicted = least_squares_predictions(x[train], y[train], x[valid])
        rmse_values.append(float(np.sqrt(np.mean((y[valid] - predicted) ** 2))))
        r2_values.append(float(1 - np.sum((y[valid] - predicted) ** 2) / np.sum((y[valid] - y[valid].mean()) ** 2)))
        mean, scale = x[train].mean(axis=0), x[train].std(axis=0, ddof=0)
        ztrain, zvalid = (x[train] - mean) / scale, (x[valid] - mean) / scale
        centered_y = y[train] - y[train].mean()
        error, score = [], []
        for alpha in grids:
            beta = np.linalg.solve(ztrain.T @ ztrain + alpha * np.eye(p), ztrain.T @ centered_y)
            prediction = y[train].mean() + zvalid @ beta
            error.append(np.sqrt(np.mean((y[valid] - prediction) ** 2)))
            score.append(1 - np.sum((y[valid] - prediction) ** 2) / np.sum((y[valid] - y[valid].mean()) ** 2))
        ridge_errors.append(error)
        ridge_scores.append(score)
    assert sorted(validation_rows) == list(range(n))
    np.testing.assert_allclose(rmse_values, summary['cv_rmse'], atol=1e-9)
    np.testing.assert_allclose(r2_values, summary['cv_r2'], atol=1e-10)
    mean_errors = np.mean(ridge_errors, axis=0)
    mean_scores = np.mean(ridge_scores, axis=0)
    np.testing.assert_allclose(mean_scores, summary['ridge_mean_fold_r2'], atol=1e-10)
    chosen = np.argmax(mean_scores)
    best_alpha = float(grids[chosen])
    assert summary['ridge_alpha'] == best_alpha
    beta_ridge = np.linalg.solve(z.T @ z + best_alpha * np.eye(p), z.T @ (y - y.mean()))
    np.testing.assert_allclose(beta_ridge, summary['ridge_coefficients'], atol=1e-9)
    d2 = eigenvalues * (n - 1)
    np.testing.assert_allclose(d2 / (d2 + best_alpha), summary['ridge_multipliers'], atol=1e-12)

    # Verify the Lasso objective's 1/(2n) normalization against its KKT conditions.
    beta_lasso = np.array(summary['lasso_coefficients'])
    gradient = z.T @ (z @ beta_lasso - (y - y.mean())) / n
    active = beta_lasso != 0
    kkt_active = float(np.max(np.abs(gradient[active] + 2 * np.sign(beta_lasso[active]))))
    kkt_inactive = float(np.max(np.maximum(np.abs(gradient[~active]) - 2, 0)))
    assert kkt_active < 0.02 and kkt_inactive < 0.02
    assert summary['lasso_iterations'] < 50_000
    assert summary['lasso_dual_gap'] < 1e-4 * np.var(y)
    assert summary['preprocessing_uses_fold_training_only'] is True
    assert summary['test_used_for_fitting_or_scoring'] is False

    # Exercise the exact root-discovery expression from a deeply nested stage.
    protocol = next(c.source for c in source.cells if c.id == 'c04-protocol')
    expression = protocol.split('PROJECT_ROOT = ', 1)[1].split('\nSTUDY = ', 1)[0]
    class StagedPath:
        @staticmethod
        def cwd():
            return ROOT / 'work/source-topics-01/notebooks'
    assert eval(expression, {'Path': StagedPath}) == ROOT

    proof = {
        'status': 'PASS', 'source_sha256': receipt['source_sha256'],
        'source_map_sha256': receipt['source_map_sha256'],
        'checks': [
            'All frozen source, environment, data, split and fold hashes preserved',
            'Every exact/adapted source cell verified against the original text hash',
            'All code cells executed in order, no cell errors or convergence warnings',
            'Four displayed figures verified by cell ID and PNG hash',
            'Original OLS and all 3000 resampled standardized coefficients replayed with NumPy',
            'Original interval claims verified on saved development rows',
            'VIF replayed from the inverse correlation matrix',
            'Full SVD and PCA replayed by covariance eigendecomposition',
            'All five OLS prediction folds independently replayed',
            'All 160 ridge grid values replayed with training-only scaling in each fold',
            'Ridge full-fit coefficients and directional multipliers independently replayed',
            'Lasso normalization, convergence and KKT conditions checked',
            'Nested staging path finds the same project data root',
        ],
        'figures': receipt['figures'], 'cv_rmse': rmse_values, 'cv_r2': r2_values,
        'ridge_alpha': best_alpha, 'ridge_tuning_rmse': float(mean_errors[chosen]), 'ridge_tuning_r2': float(mean_scores[chosen]),
        'lasso_kkt_active_max_error': kkt_active, 'lasso_kkt_inactive_max_error': kkt_inactive,
        'bootstrap_units': 'coefficient per each resample predictor SD', 'ai_requests': 0,
    }
    (ROOT / 'validation/core-04-numerical.json').write_text(json.dumps(proof, indent=2) + '\n')
    print('PASS: original source mapping, complete execution, four figures, bootstrap, VIF, SVD, OLS, ridge, and lasso.')


if __name__ == '__main__':
    main()
