# Author a student presentation

The new release has seven team talks and one five-minute TA demonstration. It uses the completed student notebooks. The six earlier talks keep their existing sources and URLs.

The [release config](../student-release.json) lists all eight talks. Each team presentation draws on its completed native Learning-mode notebook. The builder checks the notebook against its matching receipt under `validation/`.

## Start a draft

Edit the Markdown file for the team whose talk you want to revise. The four shared frames are in `core.md`. For a new course edition, the team and core templates show the required slide structure.

The TA demonstration is in `ta-demo.md`. Its source is the T4 student notebook. It skips the four shared frames. Keep its target duration at five minutes. The demonstration uses seven frames. Keep each talk within twenty slides, including any shared opening.

In the config, set the entry's status to `draft` while preparing it. Run:

```sh
make student-presentations
make student-presentation-check
```

Drafts render locally but receive no public site links. Pending entries can have no authoring file. A draft or ready entry with a missing file, incomplete notebook, or changed evidence fails with a message naming the problem.

## Write frames and notes

Write ordinary Markdown without YAML. Use `##` headings with unique IDs. The first frame has `{#question .hero-title}`. The final two have `{#conclusion}` and `{#concepts}`. Put the supported decision and its limitations before the concepts students should carry forward.

The builder inserts the four shared frames immediately after a team's opening question. The TA demonstration can omit them through `include_shared: false` in the JSON config.

Put speaker cues in a native notes block on every frame:

```markdown
## A frame title {#unique-id}

The evidence or explanation for this frame.

::: notes
Speaker cues for this frame.
:::
```

Presenter notes appear on a public presenter page. The audience page keeps them out of the slide body.

## Use an exact notebook figure

Add a named figure under the entry's `figures` mapping:

```json
"my-plot": {
  "cell_id": "exact-cell-id-from-the-completed-student-notebook",
  "output_index": 0
}
```

The index counts PNG outputs within that cell, starting at zero. It does not count text outputs. Use the alias in Markdown:

```markdown
![Explain what the reader should see](assets/notebook/my-plot.png){.ds-fit .zoomable}
```

The builder copies the saved PNG bytes from the checked student output. The shared `core-pca` alias uses the checked core figure. It is available to the shared opening without repeating its mapping in every team entry.

For a separate asset, map its filename under `assets` to a public file in `presentations/student-source/`. Reference it as `assets/custom/filename.svg` or the matching file extension. The provenance records its source hash.

## Check layout before publication

The build runs Quarto and htmpres verification for both audience and presenter views. It checks frame counts, notes, image descriptions, and the rendered source structure. Read every frame and inspect every actual plot as well.

Serve the rendered files from a separate terminal:

```sh
uv run --locked python -m http.server 8766 --bind 127.0.0.1 \
  --directory presentations/decks
```

Open `http://127.0.0.1:8766/student-01/t1/index.html` and `presenter.html` in a browser. Replace `t1` with the selected team or `ta-demo`. In the browser console, run:

```javascript
await section05LayoutCheck({download: true})
```

The audit visits each frame and each reveal step. On desktop it measures the whole frame against the actual footer controls, reports scrolling or width overflow, and checks the text-fit scale. It also checks images and math errors. The report records the viewport, HTML hash, and provenance hash.

Check both views at a desktop size such as 1920 by 1080 and at a phone width such as 390 pixels. On a phone, scroll within the slide and notes panes. The audit checks horizontal fit and minimum text size. The audit returns to the original frame at its first step. Its automatic result does not establish visual quality or the accuracy of a plot.

## Mark a talk ready

After reviewing the evidence, both views, and the talk's timing, set its status to `ready` and run `make site`. That command also rebuilds the presentations. The main page links the fresh audience page, presenter page, and sources under that team. The TA demonstration has its own main-page entry.

Each bundle has a public `provenance.json`. It records the authoring source, notebook receipt and hash, exact figure cell IDs and PNG indices, copied image hashes, toolchain, and rendered file hashes. Teachers can download the assembled Quarto Markdown from `index.qmd` beside its audience page. For example, the [TA demonstration source](https://rahuldave.com/section-05-ridge-pca-ai/presentations/student-01/ta-demo/index.qmd) contains the whole five-minute talk.

Run `make student-presentation-release-check` before declaring the whole release complete. It requires all seven teams and the TA demonstration to be ready. Normal preparation checks succeed while entries are pending.

Use `make site` after a talk changes. The existing `--reuse-presentations` site option reuses only bundles whose inputs and hashes still match.
