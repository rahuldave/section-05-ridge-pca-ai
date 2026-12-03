"""Render Atelier presentations from the checked Section 5 notebook evidence."""

from __future__ import annotations

import base64
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess

import nbformat as nb

ROOT = Path(__file__).resolve().parents[1]
PRESENTATIONS = ROOT / "presentations"
SOURCE = PRESENTATIONS / "source"
DECKS = PRESENTATIONS / "decks"
HTMPRES = ["quarto", "run", "_extensions/htmpres/htmpres.ts"]


def verify_hash(path: Path, expected: str) -> None:
    assert sha256(path.read_bytes()).hexdigest() == expected, path


def figure_outputs(path: Path, skip: int = 0, cell_id: str | None = None) -> list[str]:
    """Find the saved PNGs in notebook order, after the shared prefix if requested."""
    return [
        output.data["image/png"]
        for cell in nb.read(path, 4).cells[skip:]
        if cell_id is None or cell.id == cell_id
        for output in cell.get("outputs", [])
        if "image/png" in output.get("data", {})
    ]


def prepare_deck(topic: dict, result: dict, opening: str, pca_figure: str) -> Path:
    name = topic["id"].lower()
    deck = DECKS / name
    assets = deck / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    path = ROOT / "outputs" / result["notebook"]
    verify_hash(path, result["output_sha256"])
    figures = figure_outputs(path, skip=result["core_cells"])

    title = json.dumps(f"{topic['id']} · {topic['title']}", ensure_ascii=False)
    investigation = (SOURCE / f"{name}.md").read_text()
    question, remaining = re.split(r"\n(?=## )", investigation, maxsplit=1)
    body = question.rstrip() + "\n\n" + opening + "\n\n" + remaining
    headings = re.findall(r"^## (.*)$", body, re.MULTILINE)
    assert len(re.findall(r"^## ", opening, re.MULTILINE)) == 4, name
    assert 6 < len(headings) <= 20 and "{#question " in headings[0], name
    assert headings[-2].endswith("{#conclusion}") and headings[-1].endswith("{#concepts}"), name
    (assets / "core-pca.png").write_bytes(base64.b64decode(pca_figure))
    study_figures = set(re.findall(r"\]\(assets/(study-\d+\.png)\)", body))
    for prior in assets.glob("study-*.png"):
        if prior.name not in study_figures:
            prior.unlink()
    for image in study_figures:
        number = int(Path(image).stem.split("-")[1])
        assert 1 <= number <= len(figures), (name, image)
        (assets / image).write_bytes(base64.b64decode(figures[number - 1]))
    for image in set(re.findall(r"\]\(assets/([\w.-]+\.svg)\)", body)):
        shutil.copyfile(SOURCE / "diagrams" / image, assets / image)
    shutil.copyfile(SOURCE / "source.css", deck / "source.css")
    qmd = deck / "index.qmd"
    qmd.write_text(
        f"---\npagetitle: {title}\ndeck:\n  theme: atelier\n  color-mode: light\n"
        "  text-fit: true\n  overflow: fit-scroll\n---\n\n" + body,
        encoding="utf-8",
    )
    return qmd.relative_to(PRESENTATIONS)


def build_decks(manifest: dict) -> None:
    """Assemble each deck, then render and check both htmpres views."""
    opening = (SOURCE / "core.md").read_text().rstrip()
    core = ROOT / "outputs" / Path(manifest["presentation_core"]).name
    core_receipt = json.loads(core.with_suffix(".receipt.json").read_text())
    verify_hash(core, core_receipt["executed_sha256"])
    [pca_figure] = figure_outputs(core, cell_id="cd417a52")
    release = json.loads((ROOT / manifest["presentation_release"]).read_text())
    assert release["status"] == "PASS"
    assert release["core_sha256"] == core_receipt["source_sha256"]
    results = {topic["id"]: topic for topic in release["topics"]}
    decks = [prepare_deck(topic, results[topic["id"]], opening, pca_figure)
             for topic in manifest["topics"] if topic["id"] in results]
    for action in ("render", "verify"):
        subprocess.run([*HTMPRES, action, *decks], cwd=PRESENTATIONS, check=True)


def publishable_decks(topics: list[dict], destination: Path) -> None:
    """Stage the complete standalone HTML bundles as SmallDocs resources."""
    for topic in topics:
        name = topic["id"].lower()
        source = DECKS / name
        target = destination / name
        for prior in (target / "assets").glob("study-*.png"):
            if not (source / "assets" / prior.name).is_file():
                prior.unlink()
        shutil.copytree(source / "assets", target / "assets", dirs_exist_ok=True)
        for view in ("index.html", "presenter.html"):
            shutil.copyfile(source / view, target / view)


if __name__ == "__main__":
    build_decks(json.loads((ROOT / "notebooks/topic-manifest.json").read_text()))
