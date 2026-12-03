"""Build a separate student presentation release from completed native notebooks."""

from __future__ import annotations

from argparse import ArgumentParser
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess

import nbformat as nb

from build_presentations import HTMPRES, PRESENTATIONS

ROOT = PRESENTATIONS.parent
CONFIG = PRESENTATIONS / "student-release.json"
RECEIPT = ROOT / "validation/student-presentations-01.json"
EXPECTED_IDS = {f"T{i}" for i in range(1, 8)} | {"TA-DEMO"}
PUBLIC_ROOT = "https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def project_path(name):
    path = (ROOT / name).resolve()
    require(path.is_relative_to(ROOT), f"Path leaves the project: {name}")
    return path


def relative(path):
    return path.relative_to(ROOT).as_posix()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def heading_rows(body):
    """Read slide boundaries while ignoring headings inside fenced code."""
    rows, fence, offset = [], None, 0
    for line in body.splitlines(keepends=True):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
        elif fence is None:
            require(not line.startswith("# "), "Use ## for slide titles; the builder supplies metadata.")
            if line.startswith("## "):
                match = re.search(r"\{[^}]*#([\w-]+)", line)
                require(match is not None, f"Give each slide a stable {{#id}}: {line.strip()}")
                rows.append((offset, match[1]))
        offset += len(line)
    require(fence is None, "An authoring code fence is not closed.")
    require(len({item[1] for item in rows}) == len(rows), "Duplicate slide IDs.")
    return rows


def read_config(path):
    config = json.loads(path.read_text())
    require(re.fullmatch(r"[a-z0-9-]+", config["release"]), "Invalid release slug.")
    entries = config["entries"]
    require({entry["id"] for entry in entries} == EXPECTED_IDS and len(entries) == 8,
            "Keep seven team entries and one TA-DEMO entry.")
    slugs = [entry["slug"] for entry in entries]
    require(len(set(slugs)) == 8 and all(re.fullmatch(r"[a-z0-9-]+", s) for s in slugs),
            "Deck slugs must be unique simple names.")
    for entry in entries:
        require(entry["status"] in {"pending", "draft", "ready"}, "Unknown presentation status.")
        require(entry["kind"] in {"team", "demo"}, "Unknown presentation kind.")
        require(entry["topic"] in EXPECTED_IDS - {"TA-DEMO"}, "Unknown notebook topic.")
        if entry["kind"] == "demo":
            require(entry["minutes"] == 5, "The TA demonstration has a five-minute scope.")
    if config.get("test_fixture"):
        require(config["release"].startswith("test-"), "Fixtures need a test- release name.")
    else:
        require(re.fullmatch(r"student-\d{2}", config["release"]), "Use a separate student-NN release.")
    return config


def core_evidence(config):
    source = project_path(config["shared"]["core_source"])
    output = ROOT / "outputs" / source.name
    receipt = json.loads(output.with_suffix(".receipt.json").read_text())
    require(digest(source) == receipt["source_sha256"], "Shared core source changed.")
    require(digest(output) == receipt["executed_sha256"], "Shared core output changed.")
    return source, output


def learner_evidence(entry, core):
    receipt_path = project_path(entry["student_receipt"])
    require(receipt_path.is_file(), f"{entry['id']}: complete and check the student notebook first.")
    proof = json.loads(receipt_path.read_text())
    require(proof["status"] == "PASS" and proof["topic"] == entry["topic"],
            f"{entry['id']}: the student receipt is not a matching PASS.")
    require(proof["core_sha256"] == digest(core), "Student notebook uses a different shared core.")
    for name, expected in proof["files_sha256"].items():
        require(digest(project_path(name)) == expected, f"Student evidence changed: {name}")
    path = ROOT / "outputs" / proof["notebook"]
    require(relative(path) in proof["files_sha256"], "Student output is not bound by its receipt.")
    book = nb.read(path, 4)
    prefix = nb.read(core, 4).cells
    identity = lambda cells: [(c.id, c.cell_type, c.source) for c in cells]
    require(identity(book.cells[:len(prefix)]) == identity(prefix), "Student shared prefix differs.")
    for cell in book.cells:
        if cell.cell_type == "code" and cell.source.strip():
            require(cell.execution_count is not None and
                    not any(o.output_type == "error" for o in cell.outputs),
                    f"Unchecked student code cell: {cell.id}")
    return receipt_path, path, book


def copy_notebook_figure(source, book, cell_id, output_index, destination):
    cells = [cell for cell in book.cells if cell.id == cell_id]
    require(len(cells) == 1, f"Figure cell not found exactly once: {cell_id}")
    pngs = [o.data["image/png"] for o in cells[0].get("outputs", [])
            if "image/png" in o.get("data", {})]
    require(isinstance(output_index, int) and 0 <= output_index < len(pngs),
            f"No PNG {output_index} in cell {cell_id} of {relative(source)}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(base64.b64decode(pngs[output_index]))
    return {"notebook": relative(source), "notebook_sha256": digest(source),
            "notebook_url": PUBLIC_ROOT + relative(source), "cell_id": cell_id,
            "output_index": output_index, "png_sha256": digest(destination)}


def prepare(entry, config, core_source, core_output, build_dir):
    source = project_path(entry["source"])
    require(source.is_file(), f"{entry['id']}: authoring file is missing: {relative(source)}")
    if not config.get("test_fixture"):
        require(source.is_relative_to(PRESENTATIONS / "student-source"),
                "Keep public student slide bodies in presentations/student-source/.")
    proof_path, student_path, student = learner_evidence(entry, core_source)
    inputs = {relative(source): digest(source), relative(proof_path): digest(proof_path),
              relative(student_path): digest(student_path), relative(core_source): digest(core_source),
              relative(core_output): digest(core_output)}
    body = source.read_text()
    require("\x00" not in body and not body.lstrip().startswith("---"),
            "Slide bodies must be plain Markdown without YAML or U+0000.")
    require("[[AUTHOR_" not in body, "Replace every authoring-template placeholder before rendering.")
    rows = heading_rows(body)
    require(len(rows) >= 3 and rows[0][1] == "question" and
            [item[1] for item in rows[-2:]] == ["conclusion", "concepts"],
            "Open with #question and finish with #conclusion and #concepts.")
    if entry["include_shared"]:
        opening_path = project_path(config["shared"]["source"])
        require(opening_path.is_file(), "Author the four shared frames before a team draft.")
        opening = opening_path.read_text().rstrip()
        require("[[AUTHOR_" not in opening, "Finish the shared opening before rendering.")
        require(len(heading_rows(opening)) == 4, "The shared opening must have four frames.")
        inputs[relative(opening_path)] = digest(opening_path)
        boundary = rows[1][0]
        body = body[:boundary].rstrip() + "\n\n" + opening + "\n\n" + body[boundary:]
    slides = heading_rows(body)
    require(len(slides) <= entry["max_slides"], f"{entry['id']}: too many slides.")
    for index, (start, slide_id) in enumerate(slides):
        end = slides[index + 1][0] if index + 1 < len(slides) else len(body)
        require(re.search(r"^::: notes\s*$", body[start:end], re.MULTILINE),
                f"{entry['id']}: add native presenter notes to slide {slide_id}.")
    deck = build_dir / entry["slug"]
    if deck.exists():
        shutil.rmtree(deck)
    deck.mkdir(parents=True)
    aliases = {**config["shared"].get("figures", {}), **entry.get("figures", {})}
    used = set(re.findall(r"\]\(assets/notebook/([\w-]+)\.png\)", body))
    require(used <= aliases.keys(), f"Unmapped notebook figure aliases: {sorted(used - aliases.keys())}")
    core_book = None
    figures = {}
    for alias in sorted(used):
        spec = aliases[alias]
        require(spec.get("from", "student") in {"student", "core"}, "Unknown figure source.")
        figure_path, figure_book = student_path, student
        if spec.get("from") == "core":
            if core_book is None:
                core_book = nb.read(core_output, 4)
            figure_path, figure_book = core_output, core_book
        figures[alias] = copy_notebook_figure(figure_path, figure_book, spec["cell_id"],
            spec["output_index"], deck / "assets/notebook" / f"{alias}.png")
    for alias, name in entry.get("assets", {}).items():
        require(re.fullmatch(r"[\w.-]+", alias), "Custom asset names cannot contain paths.")
        asset = project_path(name)
        require(config.get("test_fixture") or asset.is_relative_to(PRESENTATIONS / "student-source"),
                "Keep custom student assets with their public authoring sources.")
        target = deck / "assets/custom" / alias
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(asset, target)
        inputs[relative(asset)] = digest(asset)
    css = project_path(config["shared"]["css"])
    shutil.copyfile(css, deck / "source.css")
    inputs[relative(css)] = digest(css)
    require(not re.search(r"\]\(assets/(?!notebook/|custom/)", body),
            "Use assets/notebook/<alias>.png or declared assets/custom/<filename>.")
    qmd = deck / "index.qmd"
    qmd.write_text("---\npagetitle: " + json.dumps(entry["title"], ensure_ascii=False) +
                  "\ndeck:\n  theme: atelier\n  color-mode: light\n  text-fit: true\n"
                  "  overflow: fit-scroll\n---\n\n" + body)
    return {"id": entry["id"], "slug": entry["slug"], "title": entry["title"],
            "kind": entry["kind"], "state": entry["status"], "minutes": entry["minutes"],
            "slide_count": len(slides), "bundle_dir": relative(deck), "inputs": inputs,
            "authoring_source": relative(source), "authoring_url": PUBLIC_ROOT + relative(source),
            "figures": figures, "student_receipt": relative(proof_path),
            "notebook": relative(student_path), "notebook_url": PUBLIC_ROOT + relative(student_path),
            "include_shared": entry["include_shared"], "qmd_sha256": digest(qmd)}


def bundle_hashes(deck):
    return {path.relative_to(deck).as_posix(): digest(path) for path in sorted(deck.rglob("*"))
            if path.is_file() and path.name != "provenance.json"}


def check_release(config_path=CONFIG, receipt_path=RECEIPT, require_complete=False):
    config = read_config(config_path)
    if not receipt_path.is_file():
        require(all(e["status"] == "pending" for e in config["entries"]),
                "Run make student-presentations before checking authored decks.")
        require(not require_complete, "All eight student presentations are still pending.")
        return {"status": "PENDING", "entries": [{"id": e["id"], "state": "pending"}
                for e in config["entries"]]}
    release = json.loads(receipt_path.read_text())
    require(release["config_sha256"] == digest(config_path), "Presentation config changed; rebuild it.")
    require(release["builder_sha256"] == digest(Path(__file__)), "Presentation builder changed; rebuild it.")
    for entry in release["entries"]:
        if entry["state"] == "pending":
            continue
        for name, expected in entry["inputs"].items():
            require(digest(project_path(name)) == expected, f"Presentation input changed: {name}")
        deck = project_path(entry["bundle_dir"])
        require(bundle_hashes(deck) == entry["files"], f"Rendered bundle changed: {entry['id']}")
        require(digest(deck / "provenance.json") == entry["provenance_sha256"],
                f"Presentation provenance changed: {entry['id']}")
    require(not require_complete or release["status"] == "PASS",
            "The complete student release needs seven ready teams and the ready TA demo.")
    return release


def build_release(*, reuse=False, config_path=CONFIG, receipt_path=RECEIPT, build_dir=None):
    config = read_config(config_path)
    if reuse and receipt_path.is_file():
        return check_release(config_path, receipt_path)
    build_dir = build_dir or PRESENTATIONS / "decks" / config["release"]
    require(build_dir.resolve() == PRESENTATIONS / "decks" / config["release"] or
            build_dir.resolve().is_relative_to(ROOT / "work"),
            "Use the separate release directory or a work/ fixture directory.")
    build_dir.mkdir(parents=True, exist_ok=True)
    active = [entry for entry in config["entries"] if entry["status"] != "pending"]
    records = []
    toolchain = PRESENTATIONS / "toolchain-lock.json"
    lock = json.loads(toolchain.read_text())
    for item in lock["files"]:
        require(digest(PRESENTATIONS / item["path"]) == item["sha256"], "The htmpres lock differs.")
    if active:
        version = subprocess.check_output(["quarto", "--version"], text=True).strip()
        require(version == lock["quarto_version_checked"], "Review the changed Quarto version first.")
        core_source, core_output = core_evidence(config)
    for entry in config["entries"]:
        if entry["status"] == "pending":
            stale = build_dir / entry["slug"]
            if stale.exists():
                shutil.rmtree(stale)
            records.append({"id": entry["id"], "slug": entry["slug"], "title": entry["title"],
                            "kind": entry["kind"], "state": "pending", "minutes": entry["minutes"]})
        else:
            records.append(prepare(entry, config, core_source, core_output, build_dir))
    rendered = [record for record in records if record["state"] != "pending"]
    if rendered:
        paths = [str(project_path(r["bundle_dir"]) / "index.qmd") for r in rendered]
        subprocess.run([*HTMPRES, "render", *paths], cwd=PRESENTATIONS, check=True)
        audit = PRESENTATIONS / "student-source/layout-check.js"
        for record in rendered:
            deck = project_path(record["bundle_dir"])
            shutil.copyfile(audit, deck / "assets/section05-layout-check.js")
            record["inputs"][relative(audit)] = digest(audit)
            record["inputs"][relative(toolchain)] = digest(toolchain)
            record["inputs"][relative(Path(__file__))] = digest(Path(__file__))
            for view in ("index.html", "presenter.html"):
                page = deck / view
                html = page.read_text()
                html = html.replace("</head>", '<link rel="alternate" type="application/json" '
                    'title="Presentation sources" href="provenance.json">\n</head>')
                html = html.replace("</body>", '<script src="assets/section05-layout-check.js"></script>\n</body>')
                page.write_text(html)
        subprocess.run([*HTMPRES, "verify", *paths], cwd=PRESENTATIONS, check=True)
        for record in rendered:
            deck = project_path(record["bundle_dir"])
            record["files"] = bundle_hashes(deck)
            write_json(deck / "provenance.json", {"release": config["release"], **record,
                "toolchain_sha256": digest(toolchain), "quarto_version": version,
                "automated_structure_check": "PASS",
                "visual_review_required": True})
            record["provenance_sha256"] = digest(deck / "provenance.json")
    ready_count = sum(record["state"] == "ready" for record in records)
    release = {"status": "PASS" if ready_count == 8 else "PARTIAL" if ready_count else "PENDING",
               "release": config["release"], "test_fixture": config.get("test_fixture", False),
               "config_sha256": digest(config_path), "builder_sha256": digest(Path(__file__)),
               "ready_count": ready_count, "entries": records}
    write_json(receipt_path, release)
    return check_release(config_path, receipt_path)


def publishable_student_decks(release, destination, rendered_destination=None):
    """Copy only ready native bundles, leaving the six earlier routes alone."""
    require(not release.get("test_fixture"), "Test fixtures cannot be published.")
    target = destination / release["release"]
    if target.exists():
        shutil.rmtree(target)
    if rendered_destination is not None:
        stale = rendered_destination / release["release"]
        if stale.exists():
            shutil.rmtree(stale)
    for entry in release["entries"]:
        folder = target / entry["slug"]
        if entry["state"] == "ready":
            shutil.copytree(project_path(entry["bundle_dir"]), folder)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--receipt", type=Path, default=RECEIPT)
    parser.add_argument("--build-dir", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    if args.check:
        release = check_release(args.config.resolve(), args.receipt.resolve(), args.require_complete)
    else:
        release = build_release(config_path=args.config.resolve(), receipt_path=args.receipt.resolve(),
                                build_dir=args.build_dir.resolve() if args.build_dir else None)
        require(not args.require_complete or release["status"] == "PASS", "Student release is incomplete.")
    print(f"Student release: {release['status']}")
    for entry in release["entries"]:
        print(f"  {entry['id']}: {entry['state']}")
