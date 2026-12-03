"""Execute the canonical common core with nbconvert in the locked interpreter."""

from __future__ import annotations

import base64
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys

import nbformat


ROOT = Path(__file__).resolve().parents[1]
STEM = "section05_common_core_05"
SOURCE = ROOT / "notebooks" / f"{STEM}.ipynb"
OUTPUTS = ROOT / "outputs"


def sha256(
    path: Path,  # File whose exact bytes are bound to the build.
) -> str:
    """Return the SHA256 digest of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    """Run nbconvert, reject execution errors, and bind the output files."""
    OUTPUTS.mkdir(exist_ok=True)
    kernel_root = ROOT / "work" / "jupyter"
    kernel_dir = kernel_root / "kernels" / "section05-core"
    kernel_dir.mkdir(parents=True, exist_ok=True)
    kernel_spec = {
        "argv": [
            sys.executable,
            "-m",
            "ipykernel_launcher",
            "-f",
            "{connection_file}",
        ],
        "display_name": "Section 5 (project uv)",
        "language": "python",
    }
    (kernel_dir / "kernel.json").write_text(json.dumps(kernel_spec, indent=2) + "\n")
    env = os.environ.copy()
    env["JUPYTER_PATH"] = os.pathsep.join(
        filter(None, [str(kernel_root), env.get("JUPYTER_PATH", "")])
    )
    command = [
        sys.executable,
        "-m",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        "--ExecutePreprocessor.kernel_name=section05-core",
        "--ExecutePreprocessor.timeout=300",
        "--output-dir",
        str(OUTPUTS),
        "--output",
        f"{STEM}.ipynb",
        str(SOURCE),
    ]
    subprocess.run(command, cwd=ROOT, env=env, check=True)
    executed_path = OUTPUTS / f"{STEM}.ipynb"
    executed = nbformat.read(executed_path, as_version=4)
    nbformat.validate(executed)
    errors = [
        output
        for cell in executed.cells
        for output in cell.get("outputs", [])
        if output.get("output_type") == "error"
    ]
    if errors:
        raise RuntimeError(f"The common core contains {len(errors)} execution errors.")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "nbconvert",
            "--to",
            "html",
            "--output-dir",
            str(OUTPUTS),
            "--output",
            f"{STEM}.html",
            str(executed_path),
        ],
        cwd=ROOT,
        env=env,
        check=True,
    )
    receipt = {
        "status": "EXECUTED",
        "command": command,
        "python": sys.executable,
        "python_version": sys.version,
        "packages": {
            name: importlib.metadata.version(name)
            for name in [
                "numpy", "pandas", "scipy", "scikit-learn", "matplotlib",
                "jupyterlab", "nbinlineai", "nbconvert", "nbformat",
            ]
        },
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": sha256(SOURCE),
        "study_design_sha256": sha256(ROOT / "data" / "study-design.json"),
        "data_sha256": sha256(ROOT / "data" / "diabetes_raw.csv"),
        "lock_sha256": sha256(ROOT / "uv.lock"),
        "executed_sha256": sha256(executed_path),
        "html_sha256": sha256(OUTPUTS / f"{STEM}.html"),
        "code_cells": sum(cell.cell_type == "code" for cell in executed.cells),
        "execution_errors": len(errors),
        "ai_requests": 0,
        "source_map_sha256": sha256(ROOT / "validation" / "core-05-source-map.json"),
        "figures": [
            {
                "cell_id": cell.id,
                "cell_position": position,
                "output_position": output_position,
                "png_sha256": hashlib.sha256(
                    base64.b64decode(output["data"]["image/png"])
                ).hexdigest(),
            }
            for position, cell in enumerate(executed.cells, 1)
            for output_position, output in enumerate(cell.get("outputs", []))
            if "image/png" in output.get("data", {})
        ],
    }
    (OUTPUTS / f"{STEM}.receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"Executed core and HTML: {executed_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
