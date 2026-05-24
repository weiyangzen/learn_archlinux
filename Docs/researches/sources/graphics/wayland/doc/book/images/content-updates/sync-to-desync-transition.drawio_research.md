# Research: sources/graphics/wayland/doc/book/images/content-updates/sync-to-desync-transition.drawio

Source group: `group-022246-a9eae9344d4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/doc/book/images/content-updates/sync-subsurf-case2.drawio`

- **Purpose**: Three-frame draw.io sequence (`state 1..3`) illustrating a complex subsurface sync case (“case2”) with entities labeled `SS2`, `SS1`, `T1` and numbered nodes (`1..8`).
- **Important symbols/configuration**:
  - `SS2` region is highlighted with dashed magenta polygon boundaries.
  - Numbered circular nodes use two color families: green (`#d5e8d4`) and blue (`#B5E3FE`) to distinguish classes of updates.
  - Red dashed `B` badge appears in `state 1` near node `1`, absent in `state 2`, and merged textual summaries appear in `state 3` (`2,3`, `4`, `1,6`).
  - Directed open-arrow edges encode ordering/dependency between numbered updates.
- **Dependencies**: Pure `.drawio` XML (`mxfile`/`mxGraphModel`) using standard draw.io shapes (`mxgraph.flowchart.on-page_reference`, polygon custom `polyCoords`).
- **Integration role**: Documentation image source for Wayland book “content-updates” section; likely consumed as exported SVG/PNG in docs build/manual publishing.
- **Risks**:
  - Semantics are encoded visually only (numbers/arrows/colors), with no legend in-file.
  - Several arrows have implicit targets via geometry only, which can be misread or broken by editor auto-layout.
  - `state 1` vs `state 2` are very similar; intent may be unclear without surrounding narrative text.
- **Study notes**:
  - Treat `state 3` as a condensed interpretation frame: multiple earlier numbered events are grouped per surface row.
  - Track transitions by color shifts and presence/absence of `B`, not only by node positions.

---

### `sources/graphics/wayland/doc/book/images/content-updates/sync-to-desync-subsurf.drawio`

- **Purpose**: Three-frame sequence for a subsurface-level transition from sync to desync mode (`sync-to-desync-subsurf`).
- **Important symbols/configuration**:
  - Persistent actors: `SS2`, `SS1`, `T1`; numbered nodes begin with `1..4`.
  - `B` badge overlays near node `4` in early states.
  - `state 3` introduces node `5` (blue) and keeps `4` blue, indicating newly separated/desynced updates relative to earlier green chain.
  - Dashed magenta polygon marks the `SS2` boundary throughout.
- **Dependencies**: Standard draw.io XML and style attributes; no external assets/scripts.
- **Integration role**: Companion diagram to explain per-subsurface behavior during sync→desync changes in the Wayland docs chapter.
- **Risks**:
  - `state 1` and `state 2` are effectively identical, which may be intentional for animation pacing but can look redundant.
  - Some edges in `state 3` are drawn without explicit `target` IDs, so meaning relies on placement.
- **Study notes**:
  - Compare node color migration (green→blue) between states to understand which updates stop participating in synchronized batching.

---

### `sources/graphics/wayland/doc/book/images/content-updates/sync-to-desync-transition.drawio`

- **Purpose**: Transition-focused sequence (`state 1..3`) showing intermediate phases when switching sync→desync (broader than the subsurface-only file).
- **Important symbols/configuration**:
  - `state 1`: no dashed boundary; nodes `1..4` are green; `B` marker near node `2`.
  - `state 2`: dashed magenta boundary appears around the `SS2` column; node `2` turns blue while others remain green.
  - `state 3`: nodes `2`, `3`, `4` are blue; dashed boundary remains; arrow topology stays consistent (`4 -> 3 -> 1`, `2 -> 1`).
- **Dependencies**: Draw.io `mxGraphModel` pages with custom polygon boundary and flowchart-reference nodes.
- **Integration role**: Bridges conceptual gap between fully synchronized and desynchronized behavior in chapter visuals; likely paired with explanatory prose.
- **Risks**:
  - Transition semantics depend on color convention not embedded as legend.
  - Small positional changes between states can be mistaken for edits rather than phase progression.
- **Study notes**:
  - Read this file as a **state machine storyboard**: boundary appears first, then update classes recolor to indicate mode migration completion.

