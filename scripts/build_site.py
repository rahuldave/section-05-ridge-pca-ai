"""Render checked Section 5 notebook outputs with SmallDocs and Atelier."""

from __future__ import annotations

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urljoin
import re
from shutil import copyfile
import subprocess

from bs4 import BeautifulSoup
import nbformat as nb

from build_presentations import build_decks, publishable_decks
from build_student_presentations import build_release as build_student_release, publishable_student_decks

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
        cell.source = cell.source.replace(chr(0), "")
        cell.source = f':::: {{.callout-{kind} title="{label} {number}"}}\n\n{cell.source}\n\n::::'
    assert turns and turns.keys() == answered
    return len(turns)


def write_page(book: nb.NotebookNode, path: Path, title: str) -> None:
    """Add site front matter to a display-only copy."""
    header = '---\ntitle: ' + json.dumps(title, ensure_ascii=False) + '\n---\n\n'
    book.cells.insert(0, nb.v4.new_markdown_cell(header))
    nb.write(book, path)


def topic_page(
    topic: dict, source_core: list, rehearsal_core: list, record: dict, has_deck: bool,
    student_deck: dict | None = None, student_release: str = "student-01",
) -> str:
    """Write the topic notebooks and return their direct links for the index."""
    base = SITE / "topics" / topic["id"].lower()
    base.mkdir(parents=True, exist_ok=True)
    title = f"{topic['id']} · {topic['title']}"
    route = base.relative_to(SITE).as_posix()
    references = [("reference", "Instructor worked excursion", record)]
    if topic.get("source_correction"):
        corrected = json.loads((ROOT / topic["source_correction"]).read_text())
        assert corrected["status"] == "PASS" and corrected["core_sha256"] == record["core_sha256"]
        references.insert(0, ("corrected-reference", "Corrected TA reference", corrected))
    links = [f"- **{title}**"]
    for filename, label, evidence in references:
        assert evidence["core_cells"] == len(source_core)
        name = evidence["notebook"]
        verify_hashes({f"notebooks/{name}": evidence["source_sha256"],
                       f"outputs/{name}": evidence["output_sha256"]})
        reference = notebook(ROOT / "outputs" / name)
        assert cell_sources(reference.cells[:len(source_core)]) == source_core
        reference.cells = reference.cells[len(source_core):]
        first = reference.cells[0]
        heading = first.source.partition("\n")[0]
        page_title = topic["id"] if heading == f"## {topic['id']}. {topic['title']}" else title
        reference.cells.insert(0, nb.v4.new_markdown_cell(
            "Start with the [shared core](../../core.ipynb). The team investigation begins here."
        ))
        write_page(reference, base / f"{filename}.ipynb", f"{page_title} · {label}")
        links.append(f"  - [{label}]({route}/{filename}.ipynb)")
    if topic.get("source_rehearsal"):
        proof = json.loads((ROOT / topic["source_rehearsal"]).read_text())
        assert proof["status"] == "PASS" and proof["reference_output_sha256"] == record["output_sha256"]
        verify_hashes(proof["files_sha256"])
        for key, filename, label, count in (
            ("notebook", "student-ai", "Student AI exploration", proof["ui_reply_count"]),
            ("starter", "starter", "Student starter", proof["opening_pairs"]),
        ):
            run = ROOT / "outputs" / proof[key]
            assert str(run.relative_to(ROOT)) in proof["files_sha256"]
            book = notebook(run)
            assert cell_sources(book.cells[:len(source_core)]) == source_core
            book.cells = book.cells[len(source_core):]
            assert label_dialogue(book.cells) == count
            write_page(book, base / f"{filename}.ipynb", f"{title} · {label}")
            download = f"https://github.com/rahuldave/section-05-ridge-pca-ai/raw/refs/heads/main/outputs/{proof[key]}"
            links.append(f"  - [{label}]({route}/{filename}.ipynb) ([download notebook]({download}))")
        comparison = f"validation/{topic['id'].lower()}-source-comparison-01.md"
        assert comparison in proof["files_sha256"]
        comparison_source = (ROOT / comparison).read_text()
        _, _, body = comparison_source.partition("\n")
        public_source = f"https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/{comparison}"
        body = re.sub(r"\]\(([^()\s]+)\)", lambda match: "](" + urljoin(public_source, match[1]) + ")", body)
        (base / "comparison.md").write_text("---\ntitle: " + json.dumps(title + " · TA comparison") + "\n---\n" + body)
        links.append(f"  - [TA comparison]({route}/comparison.md)")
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
    if student_deck is not None:
        if student_deck["state"] == "ready":
            route = f"presentations/{student_release}/{student_deck['slug']}"
            links.append(f"  - [Student presentation]({route}/index.html) "
                         f"([presenter notes]({route}/presenter.html), "
                         f"[sources]({route}/provenance.json))")
        else:
            links.append("  - Student presentation: in preparation.")
    if has_deck:
        deck_route = f"presentations/{topic['id'].lower()}"
        links.append(
            f"  - [Earlier presentation]({deck_route}/index.html) "
            f"([presenter notes]({deck_route}/presenter.html))"
        )
    return "\n".join(links)


def publish_teaching_pages() -> None:
    """Render the same teaching instructions instructors can read in the repository."""
    public_root = "https://rahuldave.com/section-05-ridge-pca-ai/"
    routes = {"TEACHING_GUIDE.md": "teaching.md", "FOLLOW_ON_TOPICS.md": "excursions.md",
              "prompts/STUDENT_WORKFLOW.md": "students.md"}
    links = {
        "FOLLOW_ON_TOPICS.md": "excursions.md", "prompts/STUDENT_WORKFLOW.md": "students.md",
        "outputs/section05_common_core_05.ipynb": "core.ipynb",
        "learning-style-10-lines.txt": "#learning-instructions",
        public_root: "index.md", public_root + "core.html": "core.ipynb",
    }
    for number in (4, 6):
        route = f"topics/t{number}/walkthrough"
        links[public_root + route + ".html"] = route + ".ipynb"
    for source, destination in routes.items():
        title, _, body = (ROOT / source).read_text().partition("\n")
        assert title.startswith("# ")
        for old, new in links.items():
            body = body.replace(f"]({old})", f"]({new})")
        if destination == "students.md":
            style = (ROOT / "prompts/learning-style-10-lines.txt").read_text().strip()
            body += "\n## The saved Learning instructions {#learning-instructions}\n\n> " + style + "\n"
        (SITE / destination).write_text("---\ntitle: " + json.dumps(title[2:].strip()) + "\n---\n" + body)


def main(*, reuse_presentations: bool = False) -> None:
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
    # SmallDocs creates an H1 from the page title. Reuse the notebook title there.
    first = core.cells[0]
    title_line, _, after_title = first.source.partition("\n")
    assert first.cell_type == "markdown" and title_line.startswith("# "), core_path
    first.source = after_title.lstrip("\n")
    if not first.source:
        core.cells.pop(0)
    for cell in core.cells:
        if cell.cell_type == "markdown":
            cell.source = re.sub(
                r"\]\(\.\./(validation/[\w.-]+|FOLLOW_ON_TOPICS\.md)\)",
                r"](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/\1)",
                cell.source,
            )
    write_page(core, SITE / "core.ipynb", title_line[2:].strip())

    rehearsal_prefix = cell_sources(nb.read(ROOT / manifest["rehearsal_core"], 4).cells)
    publish_teaching_pages()
    deck_records = json.loads((ROOT / manifest["presentation_release"]).read_text())
    deck_ids = {record["id"] for record in deck_records["topics"]}
    deck_topics = [topic for topic in manifest["topics"] if topic["id"] in deck_ids]
    student_release = build_student_release(reuse=reuse_presentations)
    student_decks = {entry["id"]: entry for entry in student_release["entries"]}
    topics = [topic_page(topic, prefix, rehearsal_prefix, records[topic["id"]], topic["id"] in deck_ids,
                         student_decks[topic["id"]], student_release["release"])
              for topic in manifest["topics"]]
    if not reuse_presentations:
        build_decks(manifest)
    publishable_decks(deck_topics, SITE / "presentations")
    publishable_student_decks(student_release, SITE / "presentations", SITE / "_site/presentations")
    demo = student_decks["TA-DEMO"]
    demo_text = "\n\n## TA demonstration\n\nThe five-minute demonstration is in preparation.\n"
    if demo["state"] == "ready":
        route = f"presentations/{student_release['release']}/{demo['slug']}"
        demo_text = ("\n\n## TA demonstration\n\n"
                     f"[Five-minute demonstration]({route}/index.html) "
                     f"([presenter notes]({route}/presenter.html), [sources]({route}/provenance.json))\n")
    (SITE / "index.md").write_text(
        "---\ntitle: Section 5 notebooks\ntoc: false\n---\n\n"
        f"The {len(topics)} **instructor worked excursions** below are the teaching team's examples. "
        "Start with the [shared core](core.ipynb). The AI-assisted notebooks are separate student-role "
        "reproductions. Each carries its own questions, code attempts, and conclusions. "
        "Links labeled *earlier* show demonstrations from a previous edition.\n\n"
        "[Teaching guide](teaching.md) · [Follow-on assignments](excursions.md) · "
        "[Student workflow and Learning-mode setup](students.md)\n\n"
        "[Original master](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/cs1090a_sec05.ipynb) "
        "· [What each team builds on](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/FOLLOW_ON_TOPICS.md) "
        f"· [Cell sources](https://github.com/rahuldave/section-05-ridge-pca-ai/blob/main/{manifest['source_rebuild']})\n\n"
        + "\n\n".join(topics) + demo_text,
        encoding="utf-8",
    )
    subprocess.run([*SMALLDOCS, "check", str(SITE)], check=True, cwd=ROOT)
    subprocess.run([*SMALLDOCS, "render", str(SITE), "--strict"], check=True, cwd=ROOT)
    # SmallDocs treats .qmd as authoring input. Include the checked, assembled
    # Quarto source as a download beside each student deck for other teachers.
    for entry in student_release["entries"]:
        if entry["state"] == "ready":
            relative = Path("presentations") / student_release["release"] / entry["slug"] / "index.qmd"
            copyfile(SITE / relative, SITE / "_site" / relative)
    verify_rendered(manifest["topics"], records, core_figures, deck_ids, student_release)


def check_heading_levels(path: Path, *, all_sections_are_peers: bool = False) -> None:
    """Check the visible notebook outline after SmallDocs adds its page title."""
    page = BeautifulSoup(path.read_text(), "html.parser")
    headings = page.select("main h1, main h2, main h3, main h4, main h5, main h6")
    levels = [int(heading.name[1]) for heading in headings]
    assert levels and levels[0] == 1 and levels.count(1) == 1, (path, levels)
    for previous, current in zip(levels, levels[1:]):
        assert current <= previous + 1, (path, levels)
    if all_sections_are_peers:
        assert len(levels) > 1 and all(level == 2 for level in levels[1:]), (path, levels)


def verify_rendered(topics: list[dict], records: dict, core_figures: int, deck_ids: set[str],
                    student_release: dict | None = None) -> None:
    """Verify the index links, notebook figures, and every numbered exchange."""
    output = SITE / "_site"
    image_pattern = r'<img[^>]+src="data:image/png;base64,'
    index = (output / "index.html").read_text()
    assert 'href="core.html"' in index
    for name in ("teaching", "excursions", "students"):
        assert f'href="{name}.html"' in index
        page = output / f"{name}.html"
        check_heading_levels(page)
        for link in BeautifulSoup(page.read_text(), "html.parser").select("main a[href]"):
            href = link["href"].split("#")[0]
            if href and "://" not in href and not href.startswith("mailto:"):
                assert (page.parent / href).is_file(), (name, href)
    student_page = BeautifulSoup((output / "students.html").read_text(), "html.parser")
    assert student_page.find(id="learning-instructions")
    assert (ROOT / "prompts/learning-style-10-lines.txt").read_text().strip() in student_page.get_text(" ", strip=True)
    check_heading_levels(output / "core.html", all_sections_are_peers=True)
    assert len(re.findall(image_pattern, (output / "core.html").read_text())) == core_figures
    for staged in (SITE / "presentations").rglob("*"):
        if staged.is_file():
            final = output / staged.relative_to(SITE)
            assert final.read_bytes() == staged.read_bytes(), final
    if student_release is not None:
        for entry in student_release["entries"]:
            route = f"presentations/{student_release['release']}/{entry['slug']}"
            if entry["state"] == "ready":
                for view in ("index.html", "presenter.html", "provenance.json"):
                    assert f'href="{route}/{view}"' in index, (entry["id"], view)
                    assert (output / route / view).is_file(), (entry["id"], view)
            else:
                assert f'href="{route}/index.html"' not in index, entry["id"]
                assert not (output / route).exists(), entry["id"]
    for topic in topics:
        if topic["id"] in deck_ids:
            for view in ("index.html", "presenter.html"):
                assert f'href="presentations/{topic["id"].lower()}/{view}"' in index
        base = output / "topics" / topic["id"].lower()
        relative = base.relative_to(output).as_posix()
        assert f'href="{relative}/reference.html"' in index
        check_heading_levels(base / "reference.html")
        reference = (base / "reference.html").read_text()
        expected_figures = len(records[topic["id"]]["figures"]) - core_figures
        assert len(re.findall(image_pattern, reference)) == expected_figures
        if topic.get("source_correction"):
            correction = json.loads((ROOT / topic["source_correction"]).read_text())
            corrected = base / "corrected-reference.html"
            check_heading_levels(corrected)
            assert f'href="{relative}/corrected-reference.html"' in index
            assert len(re.findall(image_pattern, corrected.read_text())) == len(correction["figures"]) - core_figures
        if topic.get("source_rehearsal"):
            proof = json.loads((ROOT / topic["source_rehearsal"]).read_text())
            assert f'href="{relative}/comparison.html"' in index
            assert (base / "comparison.html").is_file()
            for filename, length in (("student-ai", proof["ui_reply_count"]), ("starter", proof["opening_pairs"])):
                rendered = (base / f"{filename}.html").read_text()
                assert f'href="{relative}/{filename}.html"' in index
                expected = [str(i) for i in range(1, length + 1)]
                assert re.findall(r">Learner question (\d+)<", rendered) == expected
                assert re.findall(r">Tutor reply (\d+)<", rendered) == expected
            print(f"{topic['id']} current student: {proof['ui_reply_count']} full pairs and "
                  f"{proof['opening_pairs']} starter pairs rendered.")
        if topic["dialogue_status"] != "complete":
            continue
        receipt = json.loads((ROOT / topic.get("synthesis_receipt", topic["comparison"])).read_text())
        assert f'href="{relative}/walkthrough.html"' in index
        walkthrough = (base / "walkthrough.html").read_text()
        assert len(re.findall(image_pattern, walkthrough)) == topic["expected_figures"] - 2
        expected = [str(n) for n in range(1, receipt["ui_reply_count"] + 1)]
        assert re.findall(r">Learner question (\d+)<", walkthrough) == expected
        assert re.findall(r">Tutor reply (\d+)<", walkthrough) == expected
        print(f"{topic['id']} earlier rehearsal: {len(expected)} saved question/reply pairs rendered.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--reuse-presentations", action="store_true",
                        help="Reuse the existing rendered htmpres bundles when only notebook or guide pages changed.")
    main(reuse_presentations=parser.parse_args().reuse_presentations)
