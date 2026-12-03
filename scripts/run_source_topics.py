"""Assemble and execute source-based Section 5 branches without replacing earlier work."""

from __future__ import annotations

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from hashlib import sha256
from importlib import import_module
import json
import math
import os
import re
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

    def __init__(self, master: nb.NotebookNode, previous=None):
        self.master = master
        self.cells = []
        self.previous = previous or []
        self.used_ids = set()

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
            provenance["reason"] = reason or self._reason(number)
        self._append(original.cell_type, source, provenance)

    def add(self, kind: str, source: str):
        self._append(kind, source.strip("\n"), {"origin": "extension"})

    def _append(self, kind: str, source: str, provenance: dict):
        constructor = {"code": nb.v4.new_code_cell, "markdown": nb.v4.new_markdown_cell,
                       "raw": nb.v4.new_raw_cell}[kind]
        cell = constructor(source=source)
        matches = [old for old in self.previous if old.id not in self.used_ids and (
            old.metadata.get("section05_source", {}).get("original_cell") == provenance.get("original_cell")
            if provenance.get("original_cell") else old.source == source)]
        if matches:
            cell.id = matches[0].id
            provenance["preserved_previous_branch_id"] = cell.id
        elif provenance.get("original_cell"):
            cell.id = self.master.cells[provenance["original_cell"] - 1].id
        else:
            cell.id = "source-added-" + sha256((kind + source).encode()).hexdigest()[:12]
        assert cell.id not in self.used_ids, cell.id
        self.used_ids.add(cell.id)
        cell.metadata["section05_source"] = provenance
        self.cells.append(cell)

    @staticmethod
    def _reason(number):
        """Name the statistical or execution repair behind a recorded replacement."""
        return {
            42: "Convert each resampled standardized slope to fixed development-SD units.",
            75: "Update rounded loadings to the frozen development patient matrix.",
            90: "Separate the centered mathematical derivation from the fitted unpenalized intercept.",
            91: "Identify rotation back to original predictor coordinates.",
            92: "Repair the extra dollar signs around alpha.",
            93: "Explain training-only preprocessing inside whole-pipeline cross-validation.",
            97: "Name the actual whole-pipeline search used in this revision.",
            99: "Adapt the original exercise to the leakage-free whole-pipeline search.",
            100: "Search the entire ridge pipeline with the original mean-R2 criterion and expose its selected estimator.",
            101: "Replace reserved-test scoring with nested saved-development-fold evaluation.",
            107: "Repair the stale selected-alpha name in the path legend.",
            109: "Discuss observed outer validation rather than final test scores and correct unsupported coefficient claims.",
            120: "Search the complete lasso pipeline using mean squared error and expose the selected estimator.",
            121: "Repair the stale coefficient vector in the zero mask.",
            146: "Use the same development patients and matched bootstrap draws for both conditioning sets.",
            151: "Update the VIFs and rounded reduced-direction loadings to this development sample.",
            156: "Select reduced ridge alpha with training-only preprocessing in each inner fold.",
            161: "Select reduced lasso alpha with training-only preprocessing in each inner fold.",
        }.get(number, "Apply the recorded execution, statistical, or validation repair while retaining the surrounding original cell.")

    def amend(self, cell, replacements, reason):
        """Record a further narrow adaptation, including changed heading levels."""
        source = cell.source
        for old, new in replacements.items():
            assert old in source, (cell.id, old)
            source = source.replace(old, new)
        cell.source = source
        meta = cell.metadata.section05_source
        meta.setdefault("replacements", {}).update(replacements)
        meta["exact"] = False
        meta["reason"] = "; ".join(filter(None, [meta.get("reason"), reason]))

    def ensure(self, number, replacements=None, reason=None):
        """Return one original cell, reusing an already extracted dependency."""
        matches = [c for c in self.cells if c.metadata.section05_source.get("original_cell") == number]
        assert len(matches) <= 1, (number, len(matches))
        if matches:
            cell = matches[0]
            if replacements:
                self.amend(cell, replacements, reason)
            return cell
        self.take(number, replacements, reason)
        return self.cells[-1]

    def addition(self, kind, source):
        """Return a labelled new cell for insertion without changing old chart IDs."""
        self.add(kind, source)
        return self.cells[-1]

    def organize(self, topic):
        """Move only relevant removed-core material before its first branch use."""
        original_cells = list(self.cells)
        opening = original_cells[0]
        if topic in {"T3", "T4"}:
            opening.source = opening.source.replace("# T", "## T", 1)
            opening.metadata.section05_source["reason"] = "Use a peer topic heading below the notebook title."
        if topic == "T1":
            opening.source = opening.source.replace(
                "## Added guide to this source-based investigation",
                "## T1. What changes when we drop the serum controls?", 1)
        if topic in {"T5", "T6"}:
            opening = self.addition("markdown", {
                "T5": "## T5. What do the data say about the S1 slope?\n\nKeep the original model. Compare its bootstrap uncertainty, the two original shuffle experiments, and a conditional test of S1 alone.",
                "T6": "## T6. Which interval would we give to one patient?\n\nUse the original bootstrap idea for a fitted mean, then add outcome variation and check individual intervals on held-out development patients.",
            }[topic])
        prefix = [opening]
        if topic == "T1":
            prefix.append(self.addition("code", "# Added imports for the local correlation figures and main decision.\nimport seaborn as sns\nfrom IPython.display import Markdown"))
        setup = original_cells[1] if topic in {"T2", "T3", "T4", "T7"} else None
        if setup is not None:
            prefix.append(setup)
        bootstrap_topics = {"T1", "T2", "T3", "T5"}
        if topic in bootstrap_topics:
            prefix.extend(self.ensure(n) for n in (38, 39, 40))
            self.amend(self.ensure(40), {
                "Put the last two steps in a loop.": "Put fitting and coefficient extraction in a loop.",
                "random_state=b": "rng.integers(0, len(X_dev), len(X_dev))",
                "coefficients(model)": "coefficients(model, FULL)",
            }, "Make the original exercise match the saved-generator bootstrap and explicit feature names used below.")
            correction = next((c for c in original_cells if c.cell_type == "markdown" and (
                "### Added correction to the original bootstrap" in c.source
                or "### Added dependency for the original resample-by-resample picture" in c.source)), None)
            if correction is not None:
                prefix.append(correction)
            prefix.append(self.ensure(42, None if topic != "T5" else {
                "boot[b] = coefficients(model, features)": "boot[b] = (coefficients(model, features)\n                   / X.iloc[idx][features].std(ddof=0)\n                   * X[features].std(ddof=0))"},
                "Refit the original full-model bootstrap and report slopes in fixed original development-SD units."))
            prefix.append(self.addition("code", "# Added aliases repair the original interval table's forward reference.\nbootstrap_coefs = pd.DataFrame(full_boot, columns=FULL)\nols_coefs = ols_coefs_full\nn_resamples = len(full_boot)"))
            prefix.append(self.ensure(41))
            if topic in {"T1", "T3", "T5"}:
                prefix.extend(self.ensure(n) for n in (46, 48, 49, 54, 55))
            if topic == "T3":
                prefix.append(self.ensure(43))
            if topic == "T5":
                prefix.append(self.addition("markdown", "### Added reading of the S1 bootstrap\n\nThe percentile interval below resamples the observed patient-outcome pairs. It is centered near the fitted negative association, rather than generated under a zero-S1 null. Each fit keeps all ten predictors and converts slopes to original development-SD units. The sign fraction describes those refits, not a probability that a population coefficient is positive."))
                prefix.append(self.addition("code", "# Added S1-specific output before the original shuffle questions.\ndisplay(full_boot_summary.loc[['s1'], ['estimate', 'bootstrap_lo', 'bootstrap_hi', 'Pr_bootstrap_positive']])"))
        elif topic == "T6":
            prefix.extend(self.ensure(n) for n in (38, 39))
            prefix.append(self.addition("markdown", "### Apply the original resampling idea to a prediction\n\nThe original paragraph discusses coefficient uncertainty. In the interval exercise below, the refit instead predicts at one fixed input. Only the 264 fold-training patients are resampled; the 67 validation outcomes remain outside fitting and the residual pool."))
        if topic == "T1":
            for number in range(56, 65):
                cell = self.ensure(number)
                if number == 56:
                    self.amend(cell, {"### Part 3.": "## Part 3."}, "Promote Part 3 to the same heading level as Parts 2 and 4.")
                if number == 62:
                    prefix.append(self.addition("markdown", "### Added SD convention for the original variance formula\n\nThe formula below uses unit-SD standardized columns, not unit-length columns. StandardScaler gives each nonconstant column centered squared length n. Thus the classical slope variance is sigma squared times VIF divided by n. VIF itself remains 1 divided by 1 minus the auxiliary R²."))
                if number == 64:
                    self.amend(cell, {"1.51": "1.56", "VIF_{S1}\\approx59": "VIF_{S1}\\approx61.58", "VIF_{S2}\\approx39": "VIF_{S2}\\approx40.80"}, "Update the original interpretation to the frozen development VIF table.")
                prefix.append(cell)
            prefix.extend(self.ensure(n) for n in (65, 66, 67, 68, 69, 71, 70))
        elif topic == "T2":
            prefix.extend(self.ensure(n) for n in range(65, 70))
            cell = self.ensure(78)
            self.amend(cell, {"The VIF measures that we calculated earlier tell us the consequence": "The shared core's S1 conditional-variation example shows the consequence"}, "Tie the geometry to the shared S1 example; the full fitted VIF table belongs only to T1.")
        elif topic in {"T3", "T4"}:
            prefix.extend(self.ensure(n) for n in (89, 90))
            self.amend(self.ensure(90), {"predictors and response have been centered, like we have done": "predictors and response have been centered for this derivation"}, "Distinguish the centered algebra from the fitted intercept on uncentered outcomes.")
            if topic == "T3":
                prefix.extend(self.ensure(n) for n in (95, 98))
                prefix.append(self.ensure(100, {
                    "ridge_cv = make_model(RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(X_dev, y_dev)": "ridge_search = GridSearchCV(make_model(Ridge()), {'model__alpha': ridge_alphas}, cv=kfold, scoring='r2').fit(X_dev[FULL], y_dev)\nridge_cv = ridge_search.best_estimator_",
                    "ridge_alpha_full = ridge_cv[-1].alpha_": "ridge_alpha_full = ridge_search.best_params_['model__alpha']",
                    "# ridge_cv = make_pipeline(..., RidgeCV(alphas=ridge_alphas, cv=kfold)).fit(..., ...)   # scaler first": "# ridge_search = GridSearchCV(make_model(Ridge()), ..., cv=kfold, scoring='r2').fit(..., ...)",
                    "# ridge_alpha = ...                       # the alpha RidgeCV settled on": "# ridge_alpha = ...                       # the whole-pipeline search's selected alpha",
                }, "Restore the ridge comparison locally with the same original grid and training-only whole-pipeline search."))
                prefix.append(self.ensure(102))
            else:
                prefix.append(self.ensure(98))
                prefix.append(self.ensure(110))
                prefix.append(self.ensure(111, {"$$\\sum_{i=1}^{n}\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; ": "$$\\frac{1}{2n}\\sum_{i=1}^{n}\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; "}, "Match scikit-learn's lasso normalization before the expanded-design comparison."))
        elif topic == "T7":
            prefix.extend(self.ensure(n) for n in (71, 70))
            prefix.append(self.ensure(145))
            prefix.append(self.ensure(149, {
                "vif_dev_reduced = vif_table(Z_dev_reduced)\n\n": "",
                'print("Full-model VIFs for S1/S2:")\nprint(vif_dev_full.loc[["s1", "s2"], ["VIF"]].round(2))\n\nprint("\\nReduced-model VIFs for S1/S2:")\nprint(vif_dev_reduced.loc[["s1", "s2"], ["VIF"]].round(2))\n\n': "",
            }, "Retain the original reduced-design standardization and SVD; omit the full VIF investigation assigned to T1."))
            prefix.extend(self.ensure(n) for n in (89, 90, 91))
            self.amend(self.ensure(90), {"predictors and response have been centered, like we have done": "predictors and response have been centered for this derivation"}, "Distinguish the centered derivation from a fitted intercept.")
            self.amend(self.ensure(91), {"then we rotate back to the OLS directions": "then we rotate back to the original predictor coordinates"}, "Name the original predictor coordinates correctly.")
            prefix.append(self.addition("markdown", "### Added adaptation of the original searches\n\nRetain the original grids and five shuffled folds. GridSearchCV wraps the complete pipeline so each inner fit learns its own scaling. Ridge uses the original mean-R² criterion; lasso uses mean squared error. The full-development coefficient and shrinkage plots describe the selected fits. The final outer folds assess the complete selection procedures on omitted patients."))
            prefix.extend(self.ensure(n) for n in (95, 98, 100, 103))
        used = {id(c) for c in prefix}
        if topic == "T1":
            used.add(id(original_cells[1]))
        tail = [c for c in original_cells if id(c) not in used]
        if topic == "T2":
            # Explain the rotation before calculating it, retaining the old chart IDs.
            rotation = self.ensure(71)
            tail.remove(rotation)
            tail.insert(next(i for i, c in enumerate(tail) if c.metadata.section05_source.get('original_cell') == 70), rotation)
        if topic == "T1":
            at = next(i for i, c in enumerate(tail) if c.metadata.section05_source.get('original_cell') == 155)
            decision = self.addition("code", "# Added main decision before the original penalty follow-ons.\nmain_reduced_result = cross_validate(standardized_ols(), X_dev[REDUCED], y_dev, cv=CV_SPLITS, scoring='neg_root_mean_squared_error')\nmain_reduced_rmse = -main_reduced_result['test_score']\nmain_full_rmse = cv_fold_scores['RMSE'].to_numpy()\nmain_changes = main_reduced_rmse - main_full_rmse\nmain_choice = 'full' if main_full_rmse.mean() <= main_reduced_rmse.mean() else 'reduced'\ndisplay(Markdown(f'''## Main investigation decision\n\nFor prediction, provisionally keep **{main_choice} OLS** under the lowest mean RMSE rule. Full RMSE is {main_full_rmse.mean():.3f}, reduced is {main_reduced_rmse.mean():.3f}; reduced wins {int((main_changes < 0).sum())} of five folds.\n\nS1 changes from {compare.loc['s1', 'full_OLS']:.2f} to {compare.loc['s1', 'reduced_OLS']:.2f} points per original development SD. Its VIF falls from {vif_dev_full.loc['s1', 'VIF']:.2f} to {vif_dev_reduced.loc['s1', 'VIF']:.2f}. The matched reduced-minus-full slope interval is [{paired_s1_interval[0]:.2f}, {paired_s1_interval[1]:.2f}].\n\nThe fitted slope belongs to its controls. A clearer sign after dropping controls answers a different conditional question, not a causal reversal. Fixed units make the paired uncertainty comparable; omitted patients supply the prediction decision.\n'''))\n")
            tail = tail[:at] + [decision]
        if topic == "T7":
            at_lasso = next(i for i, c in enumerate(tail) if c.metadata.section05_source.get('original_cell') == 160)
            tail[at_lasso:at_lasso] = [self.ensure(110), self.ensure(111, {
                "$$\\sum_{i=1}^{n}\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; ": "$$\\frac{1}{2n}\\sum_{i=1}^{n}\\bigl(y_i - \\hat y_i\\bigr)^2 \\;+\\; "}, "Match scikit-learn's lasso normalization before fitting.")]
            takeaway = self.ensure(166)
            self.amend(takeaway, {"We saw that with the decrease of the VIFs for S1 and S2 that much less of the variation of S1 and S2 can be put on the other predictors: the collinearity is much less.": "The reduced SVD above leaves much more spread in the thinnest direction. The separate T1 investigation measures the corresponding reduction in VIF."}, "Replace a missing local VIF table reference with this branch's computed geometry and identify T1's separate calculation.")
        for cell in tail:
            number = cell.metadata.section05_source.get('original_cell')
            if number in {189, 197, 205} and cell.source.startswith('### '):
                self.amend(cell, {'### ': '## '}, "Promote the original appendix opening to a peer investigation heading.")
            if number == 137:
                self.amend(cell, {"Part 2 flagged": "The local bootstrap above flagged"}, "Point to the bootstrap restored within this branch, rather than a missing source part.")
            if number == 186:
                self.amend(cell, {"between Part 3 and Part 5": "between the original ten-column fit and this expanded-design fit"}, "Replace stale part numbers with the two actual designs compared here.")
            if cell.metadata.section05_source.get('origin') == 'extension':
                cell.source = cell.source.replace("The shared core's fitted ridge coefficients are reused", "The locally restored ridge coefficients are reused")
                cell.source = cell.source.replace("# Added reuse of the common core's full-development ridge fit.", "# Added reuse of the locally restored full-development ridge fit.")
        self.cells = prefix + tail
        for cell in self.cells:
            if cell.cell_type != 'markdown' or cell.metadata.section05_source.get('origin') == 'extension':
                continue
            heading = cell.source.splitlines()[0]
            updated = re.sub(r"^(## )(?:(?:Part|Appendix) \d+\.\s*|A\d+\.\s*)", r"\1", heading)
            if updated != heading:
                self.amend(cell, {heading: updated}, "Retain the original heading text while removing obsolete source numbering from the standalone branch.")
        assert len({c.id for c in self.cells}) == len(self.cells)
        selected = [c.metadata.section05_source.get('original_cell') for c in self.cells if c.metadata.section05_source.get('original_cell')]
        assert len(selected) == len(set(selected)), (topic, selected)


def write_reference(topic, core, master, source_dir):
    name = topic["id"].lower()
    previous_name = f"section05_{name}_{topic['slug']}_source_reference_01.ipynb" if name != 't7' else "section05_t1_conditioning_source_reference_01.ipynb"
    prior = ROOT / "notebooks" / previous_name
    previous = nb.read(prior, 4)
    previous_branch = [c for c in previous.cells if c.metadata.get("section05_source")]
    excerpt = SourceExcerpt(master, previous_branch)
    import_module(f"source_topics.{name}").build(excerpt)
    excerpt.organize(topic["id"])
    for cell in excerpt.cells:
        meta = cell.metadata.section05_source
        if cell.cell_type == "markdown" and meta.get("original_cell"):
            original_heading = master.cells[meta.original_cell - 1].source.splitlines()[0]
            final_heading = cell.source.splitlines()[0]
            if original_heading.startswith("#") and original_heading != final_heading:
                repairs = {old: new for old, new in meta.get("replacements", {}).items()
                           if not old.startswith("#")}
                repairs[original_heading] = final_heading
                meta["replacements"] = repairs
        if meta.get("original_cell"):
            replayed = master.cells[meta.original_cell - 1].source
            for old, new in sorted(meta.get("replacements", {}).items()):
                assert old in replayed, (topic["id"], cell.id, old)
                replayed = replayed.replace(old, new)
            assert replayed == cell.source, (topic["id"], cell.id, "Order-independent source provenance failed")
    core_originals = {c.id for c in core.cells}
    inherited = [c for c in excerpt.cells if c.metadata.section05_source.get("original_id") in core_originals]
    assert all(c.cell_type == "markdown" for c in inherited), "Review a duplicated executable prerequisite explicitly."
    excerpt.cells = [c for c in excerpt.cells if c not in inherited]
    filename = f"section05_{name}_{topic['slug']}_source_reference_02.ipynb"
    path = source_dir / filename
    book = nb.v4.new_notebook(
        cells=deepcopy(core.cells) + excerpt.cells,
        metadata=deepcopy(core.metadata),
    )
    book.metadata["section05"] = {**book.metadata.get("section05", {}),
        "role": "source_reference", "revision": "02", "core_revision": "05", "topic": topic["id"],
        "original_material_inherited_from_core": [c.metadata.section05_source.original_cell for c in inherited]}
    assert len({c.id for c in book.cells}) == len(book.cells), filename
    assert not any(c.metadata.section05_source.get("original_id") in core_originals for c in excerpt.cells), filename
    nb.validate(book)
    nb.write(book, path)
    return path, excerpt.cells


def compare_previous(topic, output, branch):
    """Compare preserved chart IDs and displayed numerical evidence with source01."""
    old_name = output.name.replace("_02.ipynb", "_01.ipynb") if topic != 'T7' else "section05_t1_conditioning_source_reference_01.ipynb"
    old_path = ROOT / "outputs" / old_name
    previous = nb.read(old_path, 4)
    current = nb.read(output, 4)
    by_id = {c.id: c for c in current.cells}
    old_branch = [c for c in previous.cells if c.metadata.get("section05_source")]
    charts, numeric_cells, text_equal = [], [], []
    pattern = re.compile(r"(?<![A-Za-z_])[-+]?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?")
    for old in old_branch:
        images = [o.data["image/png"] for o in old.get("outputs", []) if "image/png" in o.get("data", {})]
        if images:
            if topic == 'T1' and old.id in {'source-branch-23', 'source-branch-26', 'source-branch-33'}:
                continue
            if topic == 'T7' and old.id not in {'source-branch-23', 'source-branch-26', 'source-branch-33'}:
                continue
            assert old.id in by_id, (topic, "lost chart ID", old.id)
            now = [o.data["image/png"] for o in by_id[old.id].get("outputs", []) if "image/png" in o.get("data", {})]
            assert len(images) == len(now), (topic, "lost chart", old.id)
            charts.append({"id": old.id, "png_bytes_equal": images == now})
        if old.id not in by_id or old.cell_type != "code":
            continue
        current_source = by_id[old.id].source
        same_calculation = old.source == current_source or (
            "display(Markdown(" in old.source and "display(Markdown(" in current_source
            and old.source.split("display(Markdown(", 1)[0] == current_source.split("display(Markdown(", 1)[0])
        if not same_calculation:
            continue
        def texts(cell):
            return [o.get("text", "") if o.output_type == "stream" else o.get("data", {}).get("text/plain", "")
                    for o in cell.get("outputs", [])]
        left, right = texts(old), texts(by_id[old.id])
        old_numbers = [float(x) for text in left for x in pattern.findall(text)]
        new_numbers = [float(x) for text in right for x in pattern.findall(text)]
        assert len(old_numbers) == len(new_numbers), (topic, old.id, left, right)
        assert all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(old_numbers, new_numbers)), (topic, old.id, old_numbers, new_numbers)
        if old_numbers:
            numeric_cells.append(old.id)
        if left == right:
            text_equal.append(old.id)
    return {"previous_output": str(old_path.relative_to(ROOT)), "previous_output_sha256": digest(old_path),
            "preserved_chart_ids": charts, "displayed_numeric_cells_equal": numeric_cells,
            "unchanged_code_cells_with_equal_text_outputs": text_equal,
            "scope": "Saved displayed numerical outputs of unchanged previous branch code; no claim of hidden estimator-state equality."}


def promote_receipt(work):
    """Promote an already executed and hash-verified complete candidate collection."""
    receipt_path = work / "source-topics-02.json"
    receipt = json.loads(receipt_path.read_text())
    assert receipt["status"] == "PASS" and len(receipt["topics"]) == 7
    assert digest(ROOT / receipt["core"]) == receipt["core_sha256"]
    for name, expected in receipt["preserved_source01_sha256"].items():
        assert digest(ROOT / name) == expected, name
    for topic in receipt["topics"]:
        for folder, key in [("notebooks", "source_sha256"), ("outputs", "output_sha256")]:
            source = work / folder / topic["notebook"]
            assert digest(source) == topic[key], source
            destination = ROOT / folder / topic["notebook"]
            if destination.exists():
                assert digest(destination) == topic[key], ("Preserve an existing different revision", destination)
            else:
                destination.write_bytes(source.read_bytes())
    destination = ROOT / "validation/source-topics-02.json"
    if destination.exists():
        assert destination.read_bytes() == receipt_path.read_bytes(), destination
    else:
        destination.write_bytes(receipt_path.read_bytes())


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
    parser.add_argument("--topics", nargs="+", choices=[f"T{i}" for i in range(1, 8)])
    parser.add_argument("--core", type=Path)
    parser.add_argument("--build-dir", type=Path, default=ROOT / "work/source-topics-02-final")
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--promote", action="store_true")
    parser.add_argument("--promote-existing", action="store_true")
    args = parser.parse_args()
    if args.promote_existing:
        promote_receipt(args.build_dir.resolve())
        return
    manifest = json.loads(MANIFEST.read_text())
    core_path = (args.core or ROOT / "notebooks/section05_common_core_05.ipynb").resolve()
    master = nb.read(MASTER, 4)
    core = nb.read(core_path, 4)
    core_sha256 = digest(core_path)
    preserved = json.loads((ROOT / "source-manifest.json").read_text())["files"]
    assert digest(MASTER) == next(item["sha256"] for item in preserved if item["copy"] == MASTER.name)

    work = args.build_dir.resolve()
    preserved_paths = [ROOT / "validation/source-topics-01.json"]
    preserved_paths += list((ROOT / "notebooks").glob("*source_reference_01.ipynb"))
    preserved_paths += list((ROOT / "outputs").glob("*source_reference_01.ipynb"))
    old_hashes = {str(path.relative_to(ROOT)): digest(path) for path in preserved_paths}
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
        comparison = compare_previous(topic["id"], output, branch)
        preservation = {name: digest(ROOT / name) == expected for name, expected in old_hashes.items()}
        assert all(preservation.values()), preservation
        if args.promote:
            for local, destination in [(path, ROOT / "notebooks" / path.name), (output, ROOT / "outputs" / output.name)]:
                assert not destination.exists(), ("Refusing to replace an earlier artifact", destination)
                destination.write_bytes(local.read_bytes())
        print(f"{topic['id']}: {len(branch)} branch cells, {len(figures)} figures in the full notebook", flush=True)
        record = {
            "id": topic["id"],
            "notebook": path.name,
            "source_sha256": digest(path),
            "output_sha256": digest(output),
            "core_cells": len(core.cells),
            "core_sha256": core_sha256,
            "figures": figures,
            "previous_branch_comparison": comparison,
            "branch_cells": [
                {"id": cell.id, **cell.metadata["section05_source"]} for cell in branch
            ],
        }
        (work / f"{topic['id']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
        return record

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        records = list(pool.map(run, topics))
    completed = {record["id"]: record for record in records}
    for path in work.glob("T[1-7].json"):
        record = json.loads(path.read_text())
        if record.get("core_sha256") == core_sha256:
            assert digest(source_dir / record["notebook"]) == record["source_sha256"]
            assert digest(output_dir / record["notebook"]) == record["output_sha256"]
            completed[record["id"]] = record
    records = [completed[key] for key in sorted(completed)]
    assert digest(core_path) == core_sha256, "Shared core changed during the replay."
    receipt = {"status": "PASS" if len(records) == 7 else "PARTIAL", "revision": "02", "master_sha256": digest(MASTER),
               "core": str(core_path.relative_to(ROOT)), "core_sha256": core_sha256,
               "locked_environment_sha256": digest(ROOT / "uv.lock"),
               "preserved_source01_sha256": old_hashes, "topics": records}
    receipt_path = work / "source-topics-02.json"
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    if args.promote:
        promote_receipt(work)


if __name__ == "__main__":
    main()
