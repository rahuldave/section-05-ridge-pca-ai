"""Replay an evidence-backed revision 03 without replacing authored revision 02.

Run with the locked environment:
  uv run --locked python scripts/correct_source_reference.py --plan PLAN.json
Use --promote to save the checked pair as new canonical files. Each plan names its team,
summary, teaching_benefit, learner {path, sha256, status: COMPLETE, evidence_cells},
and authored {source_sha256, output_sha256}. Its edits are insert_after or replace
operations with a cell_id, reason, and evidence_cells from the completed learner.
An insertion supplies cells with cell_type, label, and source. A replacement
supplies before_sha256 and an ordered replacements list of {old, new} pairs.
Declare any justified changes to existing code outputs in allowed_output_changes
as {cell_id, reason, evidence_cells}. Undeclared output changes fail comparison.

The default writes only a fresh work directory. Promotion writes new 03 source
and output files and validation/tN-source-correction-01.json; it edits no manifest.
"""

from __future__ import annotations

from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import nbformat as nb

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def source_digest(source):
    return sha256(source.encode()).hexdigest()


def local_path(value):
    path = (ROOT / value).resolve()
    require(path.is_relative_to(ROOT), f"Path must stay inside the project: {value}")
    return path


def relative(path):
    return str(path.relative_to(ROOT))


def save_json(path, value):
    with path.open("x") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def check_reason(item, evidence_ids):
    require(bool(item.get("reason", "").strip()), "Every change needs a reason.")
    ids = item.get("evidence_cells", [])
    require(bool(ids) and set(ids) <= evidence_ids,
            "Every change must cite cells in the completed learner evidence.")


def construct(authored, core, plan):
    """Keep every authored cell in order and apply only disclosed branch edits."""
    count = len(core.cells)
    require(authored.cells[:count] == core.cells, "Authored core prefix differs.")
    result = deepcopy(authored)
    old_ids = [cell.id for cell in authored.cells]
    require(len(set(old_ids)) == len(old_ids), "Authored IDs are not unique.")
    protected = set(old_ids[:count])
    evidence_ids = set(plan["learner"]["evidence_cells"])
    changes, changed_ids, inserted_after = [], set(), set()
    require(bool(plan.get("edits")), "A correction must contain justified edits.")
    for index, edit in enumerate(plan["edits"], 1):
        check_reason(edit, evidence_ids)
        anchor = edit["cell_id"]
        require(anchor in old_ids, f"Unknown authored cell: {anchor}")
        require(anchor not in protected, "The shared core cannot be edited or split.")
        position = next(i for i, cell in enumerate(result.cells) if cell.id == anchor)
        record = {"operation": edit["kind"], "cell_id": anchor,
                  "reason": edit["reason"], "evidence_cells": edit["evidence_cells"]}
        if edit["kind"] == "insert_after":
            require(anchor not in inserted_after, "Use one insertion block per anchor.")
            inserted_after.add(anchor)
            require(bool(edit.get("cells")), "An insertion needs at least one cell.")
            cells = []
            for offset, item in enumerate(edit["cells"], 1):
                kind, label = item["cell_type"], item["label"].strip()
                require(kind in {"markdown", "code"} and bool(label),
                        "New cells need a type and a visible addition label.")
                require(bool(item["source"].strip()), "New cells cannot be empty.")
                marker = f"Added check: {label}"
                source = ("### " if kind == "markdown" else "# ") + marker
                source += ("\n\n" if kind == "markdown" else "\n") + item["source"]
                cell = {"markdown": nb.v4.new_markdown_cell,
                        "code": nb.v4.new_code_cell}[kind](source)
                cell.id = f"correction-{plan['team'].lower()}-{index}-{offset}"
                cell.metadata["section05_correction"] = deepcopy(record)
                cells.append(cell)
            result.cells[position + 1:position + 1] = cells
            record["added_cell_ids"] = [cell.id for cell in cells]
        elif edit["kind"] == "replace":
            require(anchor not in changed_ids, "Use one replacement operation per cell.")
            cell = result.cells[position]
            before = cell.source
            require(source_digest(before) == edit["before_sha256"],
                    f"Stale replacement source: {anchor}")
            require(bool(edit.get("replacements")), "A replacement needs exact text pairs.")
            for pair in edit["replacements"]:
                require(bool(pair["old"]) and cell.source.count(pair["old"]) == 1,
                        f"Replacement text must occur exactly once: {anchor}")
                cell.source = cell.source.replace(pair["old"], pair["new"], 1)
            require(cell.source != before, "A replacement must change the cell.")
            record.update(before_sha256=source_digest(before),
                          after_sha256=source_digest(cell.source),
                          replacements=edit["replacements"])
            # Keep the master's provenance as history rather than claiming that
            # its old replacement map still describes this newly corrected cell.
            prior = cell.metadata.pop("section05_source", None)
            cell.metadata["section05_correction"] = {
                **deepcopy(record), "authored_source_provenance": prior}
            changed_ids.add(anchor)
        else:
            raise ValueError(f"Unknown edit operation: {edit['kind']}")
        changes.append(record)
    require([c.id for c in result.cells if c.id in old_ids] == old_ids,
            "Authored cell order changed.")
    require(len({c.id for c in result.cells}) == len(result.cells), "Duplicate cell IDs.")
    require(result.cells[:count] == core.cells, "Corrected core prefix differs.")
    allowed = {}
    for item in plan.get("allowed_output_changes", []):
        check_reason(item, evidence_ids)
        key = item["cell_id"]
        require(key in old_ids and key not in protected, "Invalid output-change allowance.")
        require(authored.cells[old_ids.index(key)].cell_type == "code",
                "Only code cells have outputs to allow.")
        require(key not in allowed, "Duplicate output-change allowance.")
        allowed[key] = item
    result.metadata["section05_correction"] = {
        "team": plan["team"], "revision": "03", "summary": plan["summary"],
        "teaching_benefit": plan["teaching_benefit"], "learner": plan["learner"]}
    nb.validate(result)
    return result, changes, changed_ids, allowed


def comparable_outputs(cell):
    """Ignore execution counters, retaining displayed text, images, and metadata."""
    outputs = deepcopy(cell.get("outputs", []))
    for output in outputs:
        output.pop("execution_count", None)
        output.pop("transient", None)
    return outputs


def compare(authored, previous, source, executed, core, changed_ids, allowed):
    require(source.cells[:len(core.cells)] == core.cells, "Shared source prefix changed.")
    require([(c.id, c.cell_type, c.source) for c in executed.cells] ==
            [(c.id, c.cell_type, c.source) for c in source.cells],
            "Executed cells differ from the corrected source.")
    previous_by_id = {cell.id: cell for cell in previous.cells}
    current_by_id = {cell.id: cell for cell in executed.cells}
    require([(c.id, c.cell_type, c.source) for c in previous.cells] ==
            [(c.id, c.cell_type, c.source) for c in authored.cells],
            "Authored source/output pairing differs.")
    unchanged_source, unchanged_outputs, output_changes, figures = [], [], [], []
    for old in authored.cells:
        current = current_by_id[old.id]
        if old.id not in changed_ids:
            require((current.cell_type, current.source) == (old.cell_type, old.source),
                    f"Undeclared authored passage change: {old.id}")
            unchanged_source.append(old.id)
        if old.cell_type == "code":
            equal = comparable_outputs(previous_by_id[old.id]) == comparable_outputs(current)
            if old.id not in allowed:
                require(equal, f"Undeclared output change: {old.id}")
                unchanged_outputs.append(old.id)
            else:
                output_changes.append({**allowed[old.id], "outputs_equal": equal})
    for cell in executed.cells:
        if cell.cell_type == "code":
            require(cell.execution_count is not None, f"Unexecuted cell: {cell.id}")
        for output in cell.get("outputs", []):
            require(output.output_type != "error", f"Execution error: {cell.id}")
            require(output.get("name") != "stderr", f"Review warning/stderr: {cell.id}")
            if any(mime.startswith("image/") for mime in output.get("data", {})):
                if cell.id not in figures:
                    figures.append(cell.id)
    return {"shared_prefix_exact": True, "authored_cell_order_preserved": True,
            "unchanged_authored_source_cells": unchanged_source,
            "unchanged_authored_output_cells": unchanged_outputs,
            "declared_output_changes": output_changes,
            "comparison_scope": "Exact displayed outputs except execution counters and transient display IDs; cell execution metadata may differ."}, figures


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--work-dir", type=Path)
    parser.add_argument("--promote", action="store_true")
    args = parser.parse_args()
    require(sys.version_info[:3] == (3, 13, 3), "Use the locked Python 3.13.3 environment.")
    plan_path = local_path(args.plan)
    plan = json.loads(plan_path.read_text())
    team = plan["team"]
    require(bool(re.fullmatch(r"T[1-7]", team)), "Unknown team.")
    for field in ("summary", "teaching_benefit"):
        require(bool(plan.get(field, "").strip()), f"Missing {field}.")
    learner = plan["learner"]
    require(learner.get("status") == "COMPLETE", "Wait for the completed learner investigation.")
    learner_path = local_path(learner["path"])
    require(digest(learner_path) == learner["sha256"], "Learner evidence hash differs.")
    learner_book = nb.read(learner_path, 4)
    require(bool(learner.get("evidence_cells")) and
            set(learner["evidence_cells"]) <= {c.id for c in learner_book.cells},
            "Learner evidence cells are missing.")
    release_path = ROOT / "validation/source-topics-02.json"
    release = json.loads(release_path.read_text())
    record = next(t for t in release["topics"] if t["id"] == team)
    basename = record["notebook"]
    require(basename.endswith("_source_reference_02.ipynb"), "Expected authored revision 02.")
    authored_source, authored_output = [ROOT / kind / basename for kind in ("notebooks", "outputs")]
    for key, path in (("source_sha256", authored_source), ("output_sha256", authored_output)):
        require(digest(path) == record[key] == plan["authored"][key], f"Authored {key} differs.")
    core_path = local_path(release["core"])
    require(digest(core_path) == record["core_sha256"], "Shared core hash differs.")
    authored, previous, core = [nb.read(path, 4) for path in (authored_source, authored_output, core_path)]
    source, changes, changed_ids, allowed = construct(authored, core, plan)
    require([(c.id, c.cell_type, c.source) for c in learner_book.cells[:len(core.cells)]] ==
            [(c.id, c.cell_type, c.source) for c in core.cells],
            "Learner shared source prefix differs.")
    new_name = basename.replace("_02.ipynb", "_03.ipynb")
    destination_source = ROOT / "notebooks" / new_name
    destination_output = ROOT / "outputs" / new_name
    destination_receipt = ROOT / "validation" / f"{team.lower()}-source-correction-01.json"
    if args.promote:
        for path in (destination_source, destination_output, destination_receipt):
            require(not path.exists(), f"Refusing to replace an existing artifact: {path}")
    work = local_path(args.work_dir or f"work/source-corrections/{team.lower()}-01")
    require(work.is_relative_to(ROOT / "work"), "Stage corrections under work/.")
    work.mkdir(parents=True, exist_ok=False)
    source_dir, output_dir = work / "notebooks", work / "outputs"
    source_dir.mkdir(); output_dir.mkdir()
    source_path = source_dir / new_name
    nb.write(source, source_path)
    protected = {path: digest(path) for path in
                 (authored_source, authored_output, core_path, learner_path, ROOT / "uv.lock", plan_path)}
    kernel_root = work / "jupyter"
    kernel = kernel_root / "kernels/section05-source-correction"
    kernel.mkdir(parents=True)
    save_json(kernel / "kernel.json", {
        "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
        "display_name": "Section 5 source correction", "language": "python"})
    command = [sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute",
               "--ExecutePreprocessor.kernel_name=section05-source-correction",
               "--ExecutePreprocessor.timeout=1200", "--output-dir", str(output_dir),
               "--output", new_name, str(source_path)]
    env = {**os.environ, "JUPYTER_PATH": str(kernel_root), "OPENBLAS_NUM_THREADS": "1",
           "VECLIB_MAXIMUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
    with (work / "nbconvert.log").open("w") as log:
        subprocess.run(command, cwd=ROOT, env=env, check=True, stdout=log, stderr=log)
    output_path = output_dir / new_name
    executed = nb.read(output_path, 4)
    nb.validate(executed)
    comparison, figures = compare(authored, previous, source, executed, core, changed_ids, allowed)
    require(all(digest(path) == expected for path, expected in protected.items()),
            "A protected input changed during execution.")
    receipt = {"status": "PASS", "id": team, "revision": "03", "notebook": new_name,
               "source_sha256": digest(source_path), "output_sha256": digest(output_path),
               "core_sha256": digest(core_path), "core_cells": len(core.cells), "figures": figures,
               "summary": plan["summary"], "teaching_benefit": plan["teaching_benefit"],
               "educator_review": plan.get("educator_review"),
               "learner": learner, "plan": {"path": relative(plan_path), "sha256": digest(plan_path)},
               "authored_reference": {"source": relative(authored_source), "output": relative(authored_output),
                   "source_sha256": digest(authored_source), "output_sha256": digest(authored_output),
                   "release_receipt": relative(release_path), "release_receipt_sha256": digest(release_path)},
               "changes": changes, "comparison": comparison,
               "locked_environment_sha256": digest(ROOT / "uv.lock"),
               "tool_sha256": digest(Path(__file__)), "nbconvert_command": command,
               "promoted": args.promote,
               "source": relative(destination_source if args.promote else source_path),
               "output": relative(destination_output if args.promote else output_path)}
    save_json(work / "source-correction-01.json", receipt)
    if args.promote:
        for source_file, target in ((source_path, destination_source), (output_path, destination_output)):
            with target.open("xb") as stream:
                stream.write(source_file.read_bytes())
        save_json(destination_receipt, receipt)
    print(json.dumps({"status": "PASS", "team": team, "notebook": new_name,
                      "receipt": relative(destination_receipt if args.promote else work / "source-correction-01.json")}, indent=2))


if __name__ == "__main__":
    main()
