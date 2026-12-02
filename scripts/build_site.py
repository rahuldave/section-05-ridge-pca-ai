"""Render checked Section 5 notebook outputs with SmallDocs and Atelier."""

from __future__ import annotations

from hashlib import sha256
from html import escape
import json
import re
from pathlib import Path
import subprocess

import nbformat as nb

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
REPO = "https://github.com/rahuldave/section-05-ridge-pca-ai"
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
            kind, label, role = "note", "Learner question", "question"
        elif ai.get("isOutputCell"):
            prompt = ai["promptCellId"]
            assert ai["status"] == "done" and prompt not in answered, prompt
            answered.add(prompt)
            number = turns[prompt]
            kind, label, role = "tip", "Tutor reply", "reply"
        else:
            continue
        assert cell.cell_type == "markdown" and cell.source.strip()
        cell.source = f'<span id="{role}-{number}"></span>\n\n:::: {{.callout-{kind} title="{label} {number}"}}\n\n{cell.source}\n\n::::'
    assert turns and turns.keys() == answered
    return len(turns)


def write_page(book: nb.NotebookNode, path: Path, title: str, intro: str) -> None:
    """Add site front matter and an introduction to a display-only copy."""
    header = '---\ntitle: ' + json.dumps(title, ensure_ascii=False) + '\n---\n\n'
    book.cells.insert(0, nb.v4.new_markdown_cell(header + intro))
    nb.write(book, path)


def topic_page(
    topic: dict, source_core: list, original_records: dict[str, dict]
) -> str:
    """Write the topic's verified reference, optional dialogue, and comparison."""
    base = SITE / "topics" / topic["id"].lower()
    base.mkdir(parents=True, exist_ok=True)
    complete = topic["dialogue_status"] == "complete"
    reference_source = Path(topic.get("corrected_reference", topic["reference"]))
    reference_run = ROOT / "outputs" / reference_source.name
    if complete:
        receipt = json.loads((ROOT / topic["comparison"]).read_text())
        assert receipt["status"] == "PASS"
        files = receipt["files_sha256"]
        assert str(reference_run.relative_to(ROOT)) in files
        verify_hashes(files)
    else:
        receipt = None
        original = original_records[topic["id"]]
        verify_hashes({original["executed"]: original["executed_sha256"]})

    reference = notebook(reference_run)
    assert cell_sources(reference.cells[:len(source_core)]) == source_core, reference_run
    reference.cells = reference.cells[len(source_core):]
    ref_revision = reference_source.stem.rsplit("_", 1)[1]
    write_page(reference, base / "reference.ipynb", f"Worked reference · revision {ref_revision}",
               "::: {.reader-navigation}\n[Shared core](../../core.ipynb) · [Team notebooks](../../index.md)\n:::")
    if not complete:
        return f'<a href="topics/{topic["id"].lower()}/reference.html">Read worked reference</a>'

    dialogue_source = Path(topic["ai"])
    dialogue_run = ROOT / "outputs" / dialogue_source.name
    assert str(dialogue_run.relative_to(ROOT)) in receipt["files_sha256"]
    dialogue = notebook(dialogue_run)
    assert cell_sources(dialogue.cells[:len(source_core)]) == source_core, dialogue_run
    dialogue.cells = dialogue.cells[len(source_core):]
    assert label_dialogue(dialogue.cells) == receipt["ui_reply_count"]
    ai_revision = dialogue_source.stem.rsplit("_", 1)[1]
    write_page(dialogue, base / "walkthrough.ipynb", f"Student AI walkthrough · revision {ai_revision}",
               "::: {.reader-navigation}\n[Shared core](../../core.ipynb) · [Team notebooks](../../index.md)\n:::")

    panes = []
    for title, path, download in [
        (f"Worked reference · revision {ref_revision}", "reference", reference_run.name),
        (f"Student AI walkthrough · revision {ai_revision}", "walkthrough", dialogue_run.name),
    ]:
        first_exchange = (
            ' · <a href="walkthrough.html?view=pane#question-1" target="walkthrough-pane">First AI exchange</a>'
            if path == "walkthrough" else ""
        )
        panes.append(f"""<section aria-label="{title}">
<h2>{title}</h2>
<p class="pane-links"><a href="{path}.html">Read full width</a> · <a href="{REPO}/blob/main/outputs/{download}">Notebook on GitHub</a>{first_exchange}</p>
<iframe name="{path}-pane" title="{title}" src="{path}.html?view=pane"></iframe>
</section>""")
    title = json.dumps(f"{topic['id']} · {topic['title']}", ensure_ascii=False)
    teacher_note = " The TA can use this full dialogue for the five-minute walkthrough." if topic.get("teaching_role") else ""
    comparison = Path(topic["comparison"]).with_suffix(".md")
    (base / "index.md").write_text(
        f"---\ntitle: {title}\npage-layout: full\ntoc: false\n---\n\n"
        f'<p class="comparison-intro">Read both notebooks side by side. Each pane scrolls on its own.{teacher_note}</p>\n\n'
        f"[Shared core](../../core.ipynb) · [Reference comparison notes]({REPO}/blob/main/{comparison})\n\n"
        '<div class="notebook-comparison">\n' + "\n".join(panes) + '\n</div>\n',
        encoding="utf-8",
    )
    return f'<a href="topics/{topic["id"].lower()}/index.html">Compare notebooks</a>'


def main() -> None:
    """Build the website from the manifest and the saved verification receipts."""
    manifest = json.loads(MANIFEST.read_text())
    reference_receipt = json.loads((ROOT / "validation/references-01.json").read_text())
    records = {topic["id"]: topic for topic in reference_receipt["topics"]}
    core_path = ROOT / manifest["core"]
    core_run = ROOT / "outputs" / core_path.name
    core_receipt = json.loads(core_run.with_suffix(".receipt.json").read_text())
    verify_hashes({
        str(core_path.relative_to(ROOT)): core_receipt["source_sha256"],
        str(core_run.relative_to(ROOT)): core_receipt["executed_sha256"],
    })
    core = notebook(core_run)
    prefix = cell_sources(nb.read(core_path, 4).cells)
    assert cell_sources(core.cells) == prefix
    write_page(core, SITE / "core.ipynb", "Shared core",
               "Start here. This notebook introduces the data, validation folds, principal directions, and regression baseline used by all six teams.")

    rows = []
    for topic in manifest["topics"]:
        link = topic_page(topic, prefix, records)
        title = escape(f"{topic['id']} · {topic['title']}")
        status = "" if topic["dialogue_status"] == "complete" else "<br><small>AI walkthrough in preparation</small>"
        rows.append(f'<li><span class="topic-title">{title}{status}</span>{link}</li>')
    (SITE / "index.md").write_text(
        "---\ntitle: Section 5 notebook comparisons\ntoc: false\n---\n\n"
        "Read the [shared core](core.ipynb) once. Then choose a team to compare the worked reference with its student AI walkthrough. "
        "Learner questions and tutor replies are marked in the walkthroughs. Figures and tables show the saved results.\n\n"
        '<ul class="topic-list">\n' + "\n".join(rows) + '\n</ul>\n',
        encoding="utf-8",
    )
    subprocess.run([*SMALLDOCS, "check", str(SITE)], check=True, cwd=ROOT)
    subprocess.run([*SMALLDOCS, "render", str(SITE), "--strict"], check=True, cwd=ROOT)
    verify_rendered(manifest["topics"])


def verify_rendered(topics: list[dict]) -> None:
    """Require separate core figures and every numbered question and reply."""
    output = SITE / "_site"
    image_pattern = r'<img[^>]+src="data:image/png;base64,'
    assert len(re.findall(image_pattern, (output / "core.html").read_text())) == 2
    for topic in topics:
        base = output / "topics" / topic["id"].lower()
        reference = (base / "reference.html").read_text()
        assert len(re.findall(image_pattern, reference)) == topic["expected_figures"] - 2
        if topic["dialogue_status"] != "complete":
            continue
        receipt = json.loads((ROOT / topic["comparison"]).read_text())
        walkthrough = (base / "walkthrough.html").read_text()
        assert len(re.findall(image_pattern, walkthrough)) == topic["expected_figures"] - 2
        expected = [str(n) for n in range(1, receipt["ui_reply_count"] + 1)]
        assert re.findall(r">Learner question (\d+)<", walkthrough) == expected
        assert re.findall(r">Tutor reply (\d+)<", walkthrough) == expected
        assert 'id="question-1"' in walkthrough
        print(f"{topic['id']}: {len(expected)} saved questions and replies rendered.")


if __name__ == "__main__":
    main()
