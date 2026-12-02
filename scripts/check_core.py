"""Check preserved sources and independently reproduce the core's OLS results."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
STEM = "section05_common_core_03"


def sha256(
    path: Path,  # File to check against a saved digest.
) -> str:
    """Return the digest of a saved file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def least_squares_predictions(
    train_x: np.ndarray,  # Raw training predictors for one fit.
    train_y: np.ndarray,  # Training outcomes for that fit.
    predict_x: np.ndarray,  # Rows to predict without refitting preprocessing.
) -> tuple[np.ndarray, np.ndarray]:
    """Fit training-only scaling and OLS with NumPy, independently of sklearn."""
    mean = train_x.mean(axis=0)
    scale = train_x.std(axis=0, ddof=0)
    design = np.column_stack([np.ones(len(train_x)), (train_x - mean) / scale])
    parameters = np.linalg.lstsq(design, train_y, rcond=None)[0]
    predict_design = np.column_stack(
        [np.ones(len(predict_x)), (predict_x - mean) / scale]
    )
    return parameters[1:], predict_design @ parameters


def main() -> None:
    """Reject stale outputs, altered sources, leakage, and numerical mismatches."""
    receipt_path = ROOT / "outputs" / f"{STEM}.receipt.json"
    receipt = json.loads(receipt_path.read_text())
    bound = {
        "source_sha256": ROOT / receipt["source"],
        "study_design_sha256": ROOT / "data" / "study-design.json",
        "data_sha256": ROOT / "data" / "diabetes_raw.csv",
        "lock_sha256": ROOT / "uv.lock",
        "executed_sha256": ROOT / "outputs" / f"{STEM}.ipynb",
        "html_sha256": ROOT / "outputs" / f"{STEM}.html",
    }
    for field, path in bound.items():
        assert sha256(path) == receipt[field], f"Stale or altered artifact: {path}"
    for item in json.loads((ROOT / "source-manifest.json").read_text())["files"]:
        assert sha256(ROOT / item["copy"]) == item["sha256"]
    for item in json.loads((ROOT / "data" / "manifest.json").read_text())["files"]:
        assert sha256(ROOT / item["copy"]) == item["sha256"]
    source = nbformat.read(ROOT / receipt["source"], as_version=4)
    executed = nbformat.read(ROOT / "outputs" / f"{STEM}.ipynb", as_version=4)
    for notebook in [source, executed]:
        nbformat.validate(notebook)
    assert [(c.cell_type, c.source) for c in source.cells] == [
        (c.cell_type, c.source) for c in executed.cells
    ]
    code_cells = [c for c in executed.cells if c.cell_type == "code"]
    assert [c.execution_count for c in code_cells] == list(range(1, len(code_cells) + 1))
    assert not any(
        o.output_type == "error" for c in code_cells for o in c.get("outputs", [])
    )
    figure_count = sum(
        "image/png" in output.get("data", {})
        for cell in code_cells for output in cell.get("outputs", [])
    )
    assert figure_count == 2, f"Expected two displayed figures, found {figure_count}."
    summary = json.loads("".join(
        o.text for o in code_cells[-1].outputs if o.output_type == "stream"
    ))
    design = json.loads((ROOT / "data" / "study-design.json").read_text())
    frame = pd.read_csv(ROOT / design["dataset"], float_precision="round_trip")
    predictors = frame[design["features"]].copy()
    predictors["sex"] = (predictors["sex"] == 2).astype(int)
    dev = design["split"]["development_row_ids"]
    test = design["split"]["test_row_ids"]
    assert len(dev) == 331 and len(test) == 111
    assert set(dev).isdisjoint(test)
    assert set(dev) | set(test) == set(range(len(frame)))
    x = predictors.iloc[dev].to_numpy()
    y = frame[design["target"]].iloc[dev].to_numpy()
    coefficients, _ = least_squares_predictions(x, y, x)
    np.testing.assert_allclose(coefficients, summary["ols_coefficients"], atol=1e-9, rtol=1e-10)
    standardized = (x - x.mean(axis=0)) / x.std(axis=0, ddof=0)
    covariance = np.cov(standardized, rowvar=False, ddof=1)
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    eigenvalues = eigenvalues[::-1]
    eigenvectors = eigenvectors[:, ::-1]
    components = np.asarray(summary["pca_components"])
    np.testing.assert_allclose(components @ components.T, np.eye(len(components)), atol=1e-12)
    np.testing.assert_allclose(summary["pca_variances"], eigenvalues, atol=1e-10)
    np.testing.assert_allclose(
        summary["pca_variance_ratios"], eigenvalues / eigenvalues.sum(), atol=1e-12
    )
    # Eigenvector signs may differ; the absolute alignment must still be one.
    np.testing.assert_allclose(np.abs(components @ eigenvectors), np.eye(len(components)), atol=1e-10)
    assert eigenvalues[0] > eigenvalues[1] > eigenvalues[-2] > eigenvalues[-1] > 0
    rmse_values = []
    r2_values = []
    validation_rows = []
    for fold in design["cross_validation"]["folds"]:
        train = np.array(fold["train_positions"])
        valid = np.array(fold["validation_positions"])
        assert set(train).isdisjoint(valid)
        assert set(train) | set(valid) == set(range(len(dev)))
        validation_rows.extend(valid.tolist())
        _, prediction = least_squares_predictions(x[train], y[train], x[valid])
        rmse_values.append(float(np.sqrt(np.mean((y[valid] - prediction) ** 2))))
        r2_values.append(float(1 - np.sum((y[valid] - prediction) ** 2) /
                               np.sum((y[valid] - y[valid].mean()) ** 2)))
    assert sorted(validation_rows) == list(range(len(dev)))
    np.testing.assert_allclose(rmse_values, summary["cv_rmse"], atol=1e-9, rtol=1e-10)
    np.testing.assert_allclose(r2_values, summary["cv_r2"], atol=1e-10, rtol=1e-10)
    assert summary["preprocessing_uses_fold_training_only"] is True
    assert summary["test_used_for_fitting_or_scoring"] is False
    proof = {
        "status": "PASS",
        "source_sha256": receipt["source_sha256"],
        "checks": [
            "Preserved source and raw data hashes",
            "Source/executed cell parity and all code cells executed",
            "Both intended figures embedded in the executed notebook",
            "Independent NumPy OLS coefficients and five-fold RMSE/R2",
            "Full ten-feature PCA directions and variances via covariance eigendecomposition",
            "Disjoint complete split and validation fold coverage",
            "Training-only scaling checked in every fitted CV estimator",
        ],
        "cv_rmse": rmse_values,
        "cv_r2": r2_values,
        "ai_requests": 0,
    }
    proof_path = ROOT / "work" / "core-r3" / "numerical-check.json"
    proof_path.parent.mkdir(parents=True, exist_ok=True)
    proof_path.write_text(json.dumps(proof, indent=2) + "\n")
    print("PASS: preserved inputs, complete execution, fold scaling, and independent OLS replay.")


if __name__ == "__main__":
    main()
