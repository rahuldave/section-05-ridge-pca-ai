"""Verify the small common start, original sources, and independent numerical replay."""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
import re

import nbformat
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STEM = 'section05_common_core_05'


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_sha(source: str) -> str:
    return hashlib.sha256(source.encode()).hexdigest()


def least_squares_predictions(train_x, train_y, predict_x):
    """Reproduce scaling, intercept and OLS without the notebook's sklearn fit."""
    mean, scale = train_x.mean(axis=0), train_x.std(axis=0, ddof=0)
    z = (train_x - mean) / scale
    params = np.linalg.lstsq(np.column_stack([np.ones(len(z)), z]), train_y, rcond=None)[0]
    return params[1:], params[0] + (predict_x - mean) / scale @ params[1:]


def main() -> None:
    receipt = json.loads((ROOT / f'outputs/{STEM}.receipt.json').read_text())
    bound = {
        'source_sha256': ROOT / receipt['source'],
        'study_design_sha256': ROOT / 'data/study-design.json',
        'data_sha256': ROOT / 'data/diabetes_raw.csv',
        'lock_sha256': ROOT / 'uv.lock',
        'executed_sha256': ROOT / f'outputs/{STEM}.ipynb',
        'html_sha256': ROOT / f'outputs/{STEM}.html',
        'source_map_sha256': ROOT / 'validation/core-05-source-map.json',
    }
    for key, path in bound.items():
        assert sha256(path) == receipt[key], f'Stale or changed artifact: {path}'
    for manifest in ['source-manifest.json', 'data/manifest.json']:
        for item in json.loads((ROOT / manifest).read_text())['files']:
            assert sha256(ROOT / item['copy']) == item['sha256']
    source = nbformat.read(ROOT / receipt['source'], 4)
    executed = nbformat.read(ROOT / f'outputs/{STEM}.ipynb', 4)
    for book in [source, executed]:
        nbformat.validate(book)
    assert [(c.id, c.cell_type, c.source) for c in source.cells] == [
        (c.id, c.cell_type, c.source) for c in executed.cells]
    assert len(set(c.id for c in source.cells)) == len(source.cells)
    headings = [line for c in source.cells if c.cell_type == 'markdown'
                for line in c.source.splitlines() if re.match(r'^#{1,6} ', line)]
    assert sum(line.startswith('# ') for line in headings) == 1
    assert all(line.startswith('# ') or line.startswith('## ') for line in headings)
    assert not any(re.search(r'Part\s+\d|^##\s+\d', h) for h in headings)
    assert not any(any(ord(ch) < 32 and ch not in '\n\r\t' for ch in c.source) for c in source.cells)
    code = [c for c in executed.cells if c.cell_type == 'code']
    assert [c.execution_count for c in code] == list(range(1, len(code) + 1))
    assert not any(o.output_type == 'error' for c in code for o in c.outputs)
    assert not any(o.output_type == 'stream' and o.name == 'stderr' for c in code for o in c.outputs)
    figures = [(i, c, j, o) for i, c in enumerate(executed.cells, 1)
               for j, o in enumerate(c.get('outputs', [])) if 'image/png' in o.get('data', {})]
    assert len(figures) == 1 and figures[0][1].id == 'cd417a52'
    (position, cell, output_position, output), = figures
    png = base64.b64decode(output['data']['image/png'])
    assert len(receipt['figures']) == 1
    saved_figure, = receipt['figures']
    assert (saved_figure['cell_position'], saved_figure['cell_id'], saved_figure['output_position']) == (position, cell.id, output_position)
    assert hashlib.sha256(png).hexdigest() == saved_figure['png_sha256']
    (ROOT / 'validation/core-05-pca.png').write_bytes(png)

    # Check the original text/code claims and each retained original segment.
    mapping = json.loads((ROOT / 'validation/core-05-source-map.json').read_text())
    assert mapping['destination_sha256'] == receipt['source_sha256']
    assert mapping['source_sha256'] == sha256(ROOT / 'cs1090a_sec05.ipynb')
    assert mapping['recap_sha256'] == sha256(ROOT / 'notebooks/section05_common_core_03.ipynb')
    originals = {}
    def original(entry):
        file = entry['source_file']
        if file not in originals:
            originals[file] = nbformat.read(ROOT / file, 4)
        old = originals[file].cells[entry['source_cell'] - 1]
        assert old.id == entry['source_id'] and text_sha(old.source) == entry['source_text_sha256']
        return old.source
    assert len(mapping['cells']) == len(source.cells)
    for entry, current in zip(mapping['cells'], source.cells, strict=True):
        assert entry['destination_id'] == current.id
        assert entry['destination_text_sha256'] == text_sha(current.source)
        if 'source_file' in entry:
            old = original(entry)
            assert (current.source == old) == (entry['mode'] == 'exact')
            if entry['mode'] != 'exact':
                assert entry['diff']
        for segment in entry.get('verbatim_segments', []):
            assert original(segment) in current.source
        for segment in entry.get('adapted_segments', []):
            original(segment)
        if 'derived_from' in entry:
            original(entry['derived_from'])
    pca_source = next(c for c in source.cells if c.id == 'cd417a52').source
    old_pca = next(c for c in originals['notebooks/section05_common_core_03.ipynb'].cells if c.id == 'cd417a52').source
    assert pca_source == old_pca.replace('ols.named_steps["scale"]', 'ols.named_steps["preprocess"]')
    assert not any(re.search(r'\b(?:full_boot|vif_dev_full|ridge_alpha_full|ridge_cv|lasso|Vt|direction_variance)\s*=', c.source)
                   for c in code)

    payload = [o.data['application/json'] for o in code[-1].outputs if 'application/json' in o.get('data', {})]
    assert len(payload) == 1
    summary = payload[0]
    study = json.loads((ROOT / 'data/study-design.json').read_text())
    raw = pd.read_csv(ROOT / study['dataset'], float_precision='round_trip')
    predictors = raw[study['features']].copy()
    predictors['sex'] = (predictors['sex'] == 2).astype(int)
    dev, test = study['split']['development_row_ids'], study['split']['test_row_ids']
    assert len(dev) == 331 and len(test) == 111 and set(dev).isdisjoint(test)
    assert set(dev) | set(test) == set(range(len(raw)))
    assert summary['development_ids'] == dev and summary['reserved_ids'] == test
    assert summary['development_rows'] == 331 and summary['test_rows_reserved'] == 111
    x, y = predictors.iloc[dev].to_numpy(), raw[study['target']].iloc[dev].to_numpy()
    beta, _ = least_squares_predictions(x, y, x)
    np.testing.assert_allclose(beta, summary['ols_coefficients'], atol=1e-9, rtol=1e-10)
    marginal = np.corrcoef(np.column_stack([x, y]), rowvar=False)[:-1, -1]
    np.testing.assert_allclose(marginal, summary['marginal_correlations'], atol=1e-12)
    s1 = study['features'].index('s1')
    assert beta[s1] < 0 < marginal[s1]
    assert summary['ols_pipeline_steps'] == ['preprocess', 'model']

    z = (x - x.mean(axis=0)) / x.std(axis=0, ddof=0)
    eigenvalues, eigenvectors = np.linalg.eigh(np.cov(z, rowvar=False, ddof=1))
    eigenvalues, eigenvectors = eigenvalues[::-1], eigenvectors[:, ::-1]
    components = np.asarray(summary['pca_components'])
    np.testing.assert_allclose(components @ components.T, np.eye(x.shape[1]), atol=1e-12)
    np.testing.assert_allclose(summary['pca_variances'], eigenvalues, atol=1e-10)
    np.testing.assert_allclose(summary['pca_variance_ratios'], eigenvalues / eigenvalues.sum(), atol=1e-12)
    np.testing.assert_allclose(np.abs(components @ eigenvectors), np.eye(x.shape[1]), atol=1e-10)
    assert eigenvalues[0] > eigenvalues[1] > eigenvalues[-2] > eigenvalues[-1] > 0

    rmse, r2, validation_positions = [], [], []
    for i, fold in enumerate(study['cross_validation']['folds']):
        train, valid = np.array(fold['train_positions']), np.array(fold['validation_positions'])
        assert set(train).isdisjoint(valid) and set(train) | set(valid) == set(range(len(dev)))
        validation_positions.extend(valid.tolist())
        np.testing.assert_allclose(summary['cv_scaler_means'][i], x[train].mean(axis=0), atol=1e-12)
        assert summary['cv_scaler_n'][i] == len(train)
        _, prediction = least_squares_predictions(x[train], y[train], x[valid])
        rmse.append(float(np.sqrt(np.mean((y[valid] - prediction) ** 2))))
        r2.append(float(1 - np.sum((y[valid] - prediction) ** 2) / np.sum((y[valid] - y[valid].mean()) ** 2)))
    assert sorted(validation_positions) == list(range(len(dev)))
    np.testing.assert_allclose(rmse, summary['cv_rmse'], atol=1e-9, rtol=1e-10)
    np.testing.assert_allclose(r2, summary['cv_r2'], atol=1e-10, rtol=1e-10)
    assert summary['test_used_for_fitting_or_scoring'] is False
    protocol = next(c.source for c in source.cells if c.id == 'c05-study-protocol')
    expression = protocol.split('PROJECT_ROOT = ', 1)[1].split('\nSTUDY = ', 1)[0]
    class StagedPath:
        @staticmethod
        def cwd():
            return ROOT / 'work/source-topics-02/notebooks'
    assert eval(expression, {'Path': StagedPath}) == ROOT
    proof = {
        'status':'PASS', 'source_sha256':receipt['source_sha256'],
        'source_map_sha256':receipt['source_map_sha256'], 'figures':receipt['figures'],
        'checks':[
            'All frozen original, data, study-design and lock hashes preserved',
            'Exact/adapted source cells and joined original segments verified',
            'Source/output parity and all code cells executed without errors or stderr',
            'Single H1 with meaningful peer H2 headings; no old Part numbering',
            'Only requested three-panel actual-data PCA figure embedded',
            'No specialized fitted bootstrap/VIF/SVD/ridge/lasso results in the core',
            'Original patient split and order preserved; reserved outcomes unused',
            'OLS coefficients and conditioning sign example replayed independently with NumPy',
            'PCA spectrum and directions replayed by covariance eigendecomposition',
            'All five OLS fold scores and actual fitted-scaler means/counts checked',
            'Nested staging path finds the same project data root',
        ],
        's1_slope':float(beta[s1]), 's1_marginal_correlation':float(marginal[s1]),
        'cv_rmse':rmse, 'cv_r2':r2, 'ai_requests':0,
    }
    (ROOT / 'validation/core-05-numerical.json').write_text(json.dumps(proof,indent=2)+'\n')
    print('PASS: short shared core, original-source mapping, PCA figure, and independent OLS/fold replay.')


if __name__ == '__main__':
    main()
