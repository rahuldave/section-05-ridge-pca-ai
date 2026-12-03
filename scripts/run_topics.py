"""Execute and validate the six directly authored topic notebooks with nbconvert."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import nbformat


ROOT = Path(__file__).resolve().parents[1]


def digest(
    path: Path,  # Artifact to bind into the public execution receipt.
) -> str:
    """Return a file's SHA256 digest."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    """Run each reference, require the exact core prefix, and reject missing figures."""
    manifest = json.loads((ROOT / "notebooks" / "topic-manifest.json").read_text())
    core_path = ROOT / manifest.get("rehearsal_core", manifest["core"])
    core = nbformat.read(core_path, as_version=4)
    prefix = [(cell.cell_type, cell.source) for cell in core.cells]
    kernel_root = ROOT / "work" / "jupyter"
    kernel_dir = kernel_root / "kernels" / "section05-topics"
    kernel_dir.mkdir(parents=True, exist_ok=True)
    (kernel_dir / "kernel.json").write_text(json.dumps({
        "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
        "display_name": "Section 5 topics (uv)", "language": "python",
    }) + "\n")
    env = os.environ.copy()
    env["JUPYTER_PATH"] = os.pathsep.join(filter(None, [str(kernel_root), env.get("JUPYTER_PATH", "")]))
    records = []
    for topic in manifest["topics"]:
        if "reference" not in topic:
            continue  # This excursion was added after the historical edition.
        source = ROOT / topic["reference"]
        notebook = nbformat.read(source, as_version=4)
        assert [(c.cell_type, c.source) for c in notebook.cells[:len(prefix)]] == prefix
        subprocess.run([
            sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute",
            "--ExecutePreprocessor.kernel_name=section05-topics",
            "--ExecutePreprocessor.timeout=600", "--output-dir", str(ROOT / "outputs"),
            "--output", source.name, str(source),
        ], cwd=ROOT, env=env, check=True)
        executed_path = ROOT / "outputs" / source.name
        executed = nbformat.read(executed_path, as_version=4)
        nbformat.validate(executed)
        assert [(c.cell_type, c.source) for c in executed.cells] == [
            (c.cell_type, c.source) for c in notebook.cells
        ]
        codes = [c for c in executed.cells if c.cell_type == "code"]
        assert [c.execution_count for c in codes] == list(range(1, len(codes) + 1))
        errors = [o for c in codes for o in c.outputs if o.output_type == "error"]
        convergence_warnings = [o for c in codes for o in c.outputs
                                if "ConvergenceWarning" in o.get("text", "")]
        figures = sum("image/png" in o.get("data", {}) for c in codes for o in c.outputs)
        assert not errors
        assert not convergence_warnings, f"Unconverged estimator in {topic['id']}"
        assert figures == topic["expected_figures"], (topic["id"], figures)
        subprocess.run([
            sys.executable, "-m", "nbconvert", "--to", "html",
            "--output-dir", str(ROOT / "outputs"), "--output", source.with_suffix(".html").name,
            str(executed_path),
        ], cwd=ROOT, env=env, check=True)
        records.append({
            "id": topic["id"], "source": topic["reference"], "source_sha256": digest(source),
            "executed": str(executed_path.relative_to(ROOT)), "executed_sha256": digest(executed_path),
            "html_sha256": digest(executed_path.with_suffix(".html")),
            "core_prefix_identical": True, "code_cells": len(codes), "figures": figures,
            "execution_errors": 0, "ai_requests": 0,
        })
        print(f"PASS {topic['id']}: {len(codes)} code cells, {figures} figures", flush=True)
    receipt = {"status": "PASS", "core_sha256": digest(core_path), "lock_sha256": digest(ROOT / "uv.lock"),
               "topics": records, "test_set_used": False, "ai_requests": 0}
    (ROOT / "validation" / "references-01.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
