"""Render checked Section 5 notebook outputs with SmallDocs and Atelier."""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

import nbformat as nb

from build_presentations import build_decks, publishable_decks

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
MANIFEST = ROOT / "notebooks/topic-manifest.json"
SMALLDOCS = ["uvx", "--quiet", "--python", "3.13.3", "smalldocs@0.5.13"]


def notebook(path: Path) -> nb.NotebookNode:
    """Read a notebook and require saved outputs for every nonempty code cell."""
    book = nb.read(path, 4)
    for cell in book.cells:
        if cell.cell_type == "code" and cell.source.strip():
            assert cell.execution_count is not None, path
            assert not any(output.output_type == "error" for output in cell.outputs), path
    return book


def cell_sources(cells: list) -> list[tuple[str, str]]:
    """Return the ordered cell types and sources for the shared-prefix check."""
    return [(cell.cell_type, cell.source) for cell in cells]


def verify_hashes(files: dict[str, str]) -> None:
    """Reject a notebook if a checked input no longer matches its receipt."""
    for name, expected in files.items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def label_dialogue(cells: list) -> int:
    """Wrap the saved questions and replies in distinct SmallDocs callouts."""
    turns = {}
    answered = set()
    for cell in cells:
        ai = cell.metadata.get("nbinlineai", {})
        if ai.get("isPromptCell"):
            number = len(turns) + 1
            turns[cell.id] = number
            kind, label = "note", "Learner question"
        elif ai.get("isOutputCell"):
            prompt = ai["promptCellId"]
            assert ai["status"] == "done" and prompt not in answered, prompt
            answered.add(prompt)
            number = turns[prompt]
            kind, label = "tip", "Tutor reply"
        else:
            continue
        assert cell.cell_type == "markdown" and cell.source.strip()
        cell.source = f':::: {{.callout-{kind} title="{label} {number}"}}\n\n{cell.source}\n\n::::'
    assert turns and turns.keys() == answered
    return len(turns)


def write_page(book: nb.NotebookNode, path: Path, title: str) -> None:
    """Add site front matter to a display-only copy."""
    header = '---\ntitle: ' + json.dumps(title, ensure_ascii=False) + '\n---\n\n'
    book.cells.insert(0, nb.v4.new_markdown_cell(header))
    nb.write(book, path)


def topic_page(
    topic: dict, source_core: list, rehearsal_core: list, record: dict
) -> str:
    """Write the topic notebooks and return their direct links for the index."""
    base = SITE / "topics" / topic["id"].lower()
    base.mkdir(parents=True, exist_ok=True)
    assert record["core_cells"] == len(source_core)
    reference_run = ROOT / "outputs" / record["notebook"]
    verify_hashes({f"notebooks/{record['notebook']}": record["source_sha256"],
                   f"outputs/{record['notebook']}": record["output_sha256"]})
    reference = notebook(reference_run)
    assert cell_sources(reference.cells[:len(source_core)]) == source_core, reference_run
    reference.cells = reference.cells[len(source_core):]
    title = f"{topic['id']} · {topic['title']}"
    route = base.relative_to(SITE).as_posix()
    write_page(reference, base / "reference.ipynb", f"{title} · Worked source notebook")
    links = [f"- **{title}**", f"  - [Worked source notebook]({route}/reference.ipynb)"]
    if topic["dialogue_status"] == "complete":
        receipt = json.loads((ROOT / topic.get("synthesis_receipt", topic["comparison"])).read_text())
        assert receipt["status"] == "PASS"
        verify_hashes(receipt["files_sha256"])
        dialogue_source = Path(topic["ai"])
        dialogue_run = ROOT / "outputs" / dialogue_source.name
        assert str(dialogue_run.relative_to(ROOT)) in receipt["files_sha256"]
        dialogue = notebook(dialogue_run)
        assert cell_sources(dialogue.cells[:len(rehearsal_core)]) == rehearsal_core, dialogue_run
        dialogue.cells = dialogue.cells[len(rehearsal_core):]
        assert label_dialogue(dialogue.cells) == receipt["ui_reply_count"]
        if "synthesis_receipt" in topic:
            notes = [c for c in dialogue.cells if c.metadata.get("section05", {}).get("learner_synthesis")]
            assert len(notes) == receipt["added_markdown_cells"]
        dialogue.cells.insert(0, nb.v4.new_markdown_cell(
            "This AI rehearsal used the earlier core and investigation. "
            "Its saved questions, replies, and results document that run. "
            "Read the worked source notebook for the restored exercise and its results."
        ))
        write_page(dialogue, base / "walkthrough.ipynb", f"{title} · Earlier student AI rehearsal")
        links.append(f"  - [Earlier student AI rehearsal]({route}/walkthrough.ipynb)")
    deck_route = f"presentations/{topic['id'].lower()}"
    links.append(
        f"  - [Presentation]({deck_route}/index.html) "
        f"([presenter notes]({deck_route}/presenter.html))"
    )
    return "\n".join(links)


def main() -> None:
    """Build the website from the manifest and the saved verification receipts."""
    manifest = json.loads(MANIFEST.read_text())
    release = json.loads((ROOT / manifest["source_rebuild"]).read_text())
    assert release["status"] == "PASS"
    records = {topic["id"]: topic for topic in release["topics"]}
    core_path = ROOT / manifest["core"]
    core_run = ROOT / "outputs" / core_path.name
    core_receipt = json.loads(core_run.with_suffix(".receipt.json").read_text())
    assert release["core_sha256"] == core_receipt["source_sha256"]
    verify_hashes({
        str(core_path.relative_to(ROOT)): core_receipt["source_sha256"],
        str(core_run.relative_to(ROOT)): core_receipt["executed_sha256"],
    })
    core = notebook(core_run)
    prefix = cell_sources(nb.read(core_path, 4).cells)
    assert cell_sources(core.cells) == prefix
    core_figures = sum("image/png" in output.get("data", {}) for cell in core.cells
                       for output in cell.get("outputs", []))
    for cell in core.cells:
        if cell.cell_type == "markdown":
            cell.source = cell.source.replace(
                "../validation/core-04-source-map.md",
                "https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/validation/core-04-source-map.md",
            )
    write_page(core, SITE / "core.ipynb", "Shared core")

    rehearsal_prefix = cell_sources(nb.read(ROOT / manifest["rehearsal_core"], 4).cells)
    topics = [topic_page(topic, prefix, rehearsal_prefix, records[topic["id"]])
              for topic in manifest["topics"]]
    build_decks(manifest)
    publishable_decks(manifest["topics"], SITE / "presentations")
    (SITE / "index.md").write_text(
        "---\ntitle: Section 5 notebooks\ntoc: false\n---\n\n"
        "Start with the [shared core](core.ipynb), which draws from the original Section 5 master. "
        "Each team has a worked source notebook and a short presentation. After stating its own question, "
        "each presentation includes the same four core slides. The earlier AI rehearsals show saved dialogue "
        "from the previous investigations.\n\n"
        "[Original master](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/cs1090a_sec05.ipynb) "
        "· [Source map](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/validation/source-topics-01.json)\n\n"
        + "\n\n".join(topics) + "\n",
        encoding="utf-8",
    )
    subprocess.run([*SMALLDOCS, "check", str(SITE)], check=True, cwd=ROOT)
    subprocess.run([*SMALLDOCS, "render", str(SITE), "--strict"], check=True, cwd=ROOT)
    verify_rendered(manifest["topics"], records, core_figures)


def verify_rendered(topics: list[dict], records: dict, core_figures: int) -> None:
    """Verify the index links, notebook figures, and every numbered exchange."""
    output = SITE / "_site"
    image_pattern = r'<img[^>]+src="data:image/png;base64,'
    index = (output / "index.html").read_text()
    assert 'href="core.html"' in index
    assert len(re.findall(image_pattern, (output / "core.html").read_text())) == core_figures
    for staged in (SITE / "presentations").rglob("*"):
        if staged.is_file():
            final = output / staged.relative_to(SITE)
            assert final.read_bytes() == staged.read_bytes(), final
    for topic in topics:
        for view in ("index.html", "presenter.html"):
            assert f'href="presentations/{topic["id"].lower()}/{view}"' in index
        base = output / "topics" / topic["id"].lower()
        relative = base.relative_to(output).as_posix()
        assert f'href="{relative}/reference.html"' in index
        reference = (base / "reference.html").read_text()
        expected_figures = len(records[topic["id"]]["figures"]) - core_figures
        assert len(re.findall(image_pattern, reference)) == expected_figures
        if topic["dialogue_status"] != "complete":
            continue
        receipt = json.loads((ROOT / topic.get("synthesis_receipt", topic["comparison"])).read_text())
        assert f'href="{relative}/walkthrough.html"' in index
        walkthrough = (base / "walkthrough.html").read_text()
        assert len(re.findall(image_pattern, walkthrough)) == topic["expected_figures"] - 2
        expected = [str(n) for n in range(1, receipt["ui_reply_count"] + 1)]
        assert re.findall(r">Learner question (\d+)<", walkthrough) == expected
        assert re.findall(r">Tutor reply (\d+)<", walkthrough) == expected
        print(f"{topic['id']}: {len(expected)} saved questions and replies rendered.")


if __name__ == "__main__":
    main()
