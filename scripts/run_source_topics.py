"""Assemble and execute source-based Section 5 branches without replacing earlier work."""

from __future__ import annotations

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from hashlib import sha256
from importlib import import_module
import json
import os
from pathlib import Path
import subprocess
import sys

import nbformat as nb

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "cs1090a_sec05.ipynb"
MANIFEST = ROOT / "notebooks/topic-manifest.json"


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


class SourceExcerpt:
    """Keep a machine-checkable record for each selected, adapted, or added cell."""

    def __init__(self, master: nb.NotebookNode):
        self.master = master
        self.cells = []

    def take(self, number: int, replacements: dict[str, str] | None = None, reason: str | None = None):
        original = self.master.cells[number - 1]
        source = original.source
        for old, new in (replacements or {}).items():
            assert old in source, (number, old)
            source = source.replace(old, new)
        provenance = {
            "origin": MASTER.name,
            "original_cell": number,
            "original_id": original.id,
            "original_sha256": sha256(original.source.encode()).hexdigest(),
            "exact": source == original.source,
        }
        if replacements:
            provenance["replacements"] = replacements
            if reason:
                provenance["reason"] = reason
        self._append(original.cell_type, source, provenance)

    def add(self, kind: str, source: str):
        self._append(kind, source.strip("\n"), {"origin": "extension"})

    def _append(self, kind: str, source: str, provenance: dict):
        constructor = {"code": nb.v4.new_code_cell, "markdown": nb.v4.new_markdown_cell,
                       "raw": nb.v4.new_raw_cell}[kind]
        cell = constructor(source=source)
        cell.id = f"source-branch-{len(self.cells) + 1:02d}"
        cell.metadata["section05_source"] = provenance
        self.cells.append(cell)


def write_reference(topic, core, master, source_dir):
    name = topic["id"].lower()
    excerpt = SourceExcerpt(master)
    import_module(f"source_topics.{name}").build(excerpt)
    filename = f"section05_{name}_{topic['slug']}_source_reference_01.ipynb"
    path = source_dir / filename
    book = nb.v4.new_notebook(
        cells=deepcopy(core.cells) + excerpt.cells,
        metadata=deepcopy(core.metadata),
    )
    nb.validate(book)
    nb.write(book, path)
    return path, excerpt.cells


def replay(path, output_dir, env, expected):
    command = [
        sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute",
        "--ExecutePreprocessor.kernel_name=section05-source-review",
        "--ExecutePreprocessor.timeout=600",
        "--output-dir", str(output_dir), "--output", path.name, str(path),
    ]
    subprocess.run(command, cwd=ROOT, check=True, env=env)
    output_path = output_dir / path.name
    executed = nb.read(output_path, 4)
    source = nb.read(path, 4)
    nb.validate(executed)
    assert [(c.id, c.cell_type, c.source) for c in executed.cells] == [
        (c.id, c.cell_type, c.source) for c in source.cells
    ], path
    figures = []
    for cell in executed.cells:
        if cell.cell_type == "code":
            assert cell.execution_count is not None, (path, cell.id)
        for output in cell.get("outputs", []):
            assert output.output_type != "error" and output.get("name") != "stderr", (path, cell.id)
            if "image/png" in output.get("data", {}):
                figures.append(cell.id)
    assert any(cell.id in figures for cell in expected), path
    return output_path, figures


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--topics", nargs="+", choices=[f"T{i}" for i in range(1, 7)])
    parser.add_argument("--core", type=Path)
    parser.add_argument("--build-dir", type=Path, default=ROOT / "work/source-topics-01")
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    core_path = args.core or ROOT / manifest["core"]
    master = nb.read(MASTER, 4)
    core = nb.read(core_path, 4)
    preserved = json.loads((ROOT / "source-manifest.json").read_text())["files"]
    assert digest(MASTER) == next(item["sha256"] for item in preserved if item["copy"] == MASTER.name)

    work = args.build_dir.resolve()
    kernel = work / "kernels/section05-source-review"
    kernel.mkdir(parents=True, exist_ok=True)
    source_dir = work / "notebooks"
    output_dir = work / "outputs"
    source_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    (kernel / "kernel.json").write_text(json.dumps({
        "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
        "display_name": "Section 5 source review",
        "language": "python",
    }) + "\n")
    env = {**os.environ, "JUPYTER_PATH": str(work), "OPENBLAS_NUM_THREADS": "1",
           "VECLIB_MAXIMUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
    topics = [topic for topic in manifest["topics"] if not args.topics or topic["id"] in args.topics]

    def run(topic):
        path, branch = write_reference(topic, core, master, source_dir)
        output, figures = replay(path, output_dir, env, branch)
        print(f"{topic['id']}: {len(branch)} branch cells, {len(figures)} figures in the full notebook", flush=True)
        return {
            "id": topic["id"],
            "notebook": path.name,
            "source_sha256": digest(path),
            "output_sha256": digest(output),
            "core_cells": len(core.cells),
            "figures": figures,
            "branch_cells": [
                {"id": cell.id, **cell.metadata["section05_source"]} for cell in branch
            ],
        }

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        records = list(pool.map(run, topics))
    receipt = {"status": "PASS", "master_sha256": digest(MASTER), "core_sha256": digest(core_path),
               "locked_environment_sha256": digest(ROOT / "uv.lock"), "topics": records}
    (work / "source-topics-01.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
