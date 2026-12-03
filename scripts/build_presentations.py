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


def figure_outputs(path: Path, skip: int = 0) -> list[str]:
    """Find the saved PNGs in notebook order, after the shared prefix if requested."""
    return [
        output.data["image/png"]
        for cell in nb.read(path, 4).cells[skip:]
        for output in cell.get("outputs", [])
        if "image/png" in output.get("data", {})
    ]


def prepare_deck(topic: dict, opening: str, pca_figure: str) -> Path:
    name = topic["id"].lower()
    deck = DECKS / name
    assets = deck / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    path = ROOT / "outputs" / Path(topic["ai"]).name
    receipt = json.loads((ROOT / topic["comparison"]).read_text())
    assert receipt["status"] == "PASS", path
    if "synthesis_receipt" in topic:
        receipt = json.loads((ROOT / topic["synthesis_receipt"]).read_text())
        assert receipt["status"] == "PASS", path
    verify_hash(path, receipt["files_sha256"][str(path.relative_to(ROOT))])
    figures = figure_outputs(path, skip=topic["core_cells"])
    assert len(figures) == topic["expected_figures"] - 2, path
    (assets / "core-pca.png").write_bytes(base64.b64decode(pca_figure))
    for number, figure in enumerate(figures, start=1):
        (assets / f"study-{number}.png").write_bytes(base64.b64decode(figure))

    title = json.dumps(f"{topic['id']} · {topic['title']}", ensure_ascii=False)
    investigation = (SOURCE / f"{name}.md").read_text()
    body = opening + "\n\n" + investigation
    assert len(re.findall(r"^## ", opening, re.MULTILINE)) == 4, name
    assert 4 < len(re.findall(r"^## ", body, re.MULTILINE)) <= 20, name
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
    core = ROOT / "outputs" / Path(manifest["core"]).name
    core_receipt = json.loads(core.with_suffix(".receipt.json").read_text())
    verify_hash(core, core_receipt["executed_sha256"])
    _, pca_figure = figure_outputs(core)
    decks = [prepare_deck(topic, opening, pca_figure) for topic in manifest["topics"]]
    for action in ("render", "verify"):
        subprocess.run([*HTMPRES, action, *decks], cwd=PRESENTATIONS, check=True)


def publishable_decks(topics: list[dict], destination: Path) -> None:
    """Stage the complete standalone HTML bundles as SmallDocs resources."""
    for topic in topics:
        name = topic["id"].lower()
        source = DECKS / name
        target = destination / name
        shutil.copytree(source / "assets", target / "assets", dirs_exist_ok=True)
        for view in ("index.html", "presenter.html"):
            shutil.copyfile(source / view, target / view)


if __name__ == "__main__":
    build_decks(json.loads((ROOT / "notebooks/topic-manifest.json").read_text()))
