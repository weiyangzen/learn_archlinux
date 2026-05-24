# Research: sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg/chunk-1e1f251f1abf-00001-of-00002_research.md` |
| 2 | 262144-385658 | `Docs/researches/chunks/sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg/chunk-1e1f251f1abf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1e1f251f1abf-00001-of-00002`

### `sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg` (Chunk `1e1f251f1abf-00001-of-00002`)

- **Purpose**
  - Static documentation figure (SVG) showing pointer acceleration behavior at low DPI settings.
  - Axes in this chunk: `accel factor` (y) vs `speed in units/us` (x).
  - Visible series labels: `200dpi`, `400dpi`, `800dpi`.

- **Important symbols/config**
  - SVG root: `width="600" height="480" viewBox="0 0 600 480"`.
  - Namespaces: SVG + `xlink`; SVG 1.1 doctype.
  - Metadata: `<title>Gnuplot</title>`, `<desc>Produced by GNUPLOT 5.0 patchlevel 0</desc>`.
  - Reusable defs: `gpDot`, `gpPt0..gpPt14`, `textbox`, `greybox`.
  - Main plotted data is long `<path d='...'>` coordinate streams per series (generated, not hand-authored).
  - Series colors visible in chunk:
    - `200dpi`: `rgb(148,0,211)`
    - `400dpi`: `rgb(0,158,115)`
    - `800dpi`: `rgb(86,180,233)`

- **Dependencies**
  - Rendered by any SVG-capable viewer/browser.
  - Implicit dependency on gnuplot-based generation pipeline for reproducible updates.
  - Uses standard SVG/XLink only; no JS/CSS runtime logic.

- **Integration role**
  - Likely embedded by libinput user docs to explain/compare acceleration curves across DPI classes.
  - Acts as an explanatory artifact, not executable logic.

- **Risks / maintenance concerns**
  - Very large inline path data makes diffs noisy and manual edits error-prone.
  - If regenerated with different gnuplot version/settings, visual drift can occur.
  - Doctype + external DTD reference may be unnecessary for modern tooling and can be undesirable in strict/offline pipelines.

- **Study notes**
  - This chunk is a **partial file view**; plot data is truncated mid-path (third series continues).
  - For accurate interpretation/regeneration, inspect chunk 2 and the source script/data that produced this SVG.

### Chunk 2: `chunk-1e1f251f1abf-00002-of-00002`

### `sources/input/libinput/doc/user/svg/ptraccel-low-dpi.svg` (chunk `00002-of-00002`)

- **Purpose**
  - This chunk is the tail of a gnuplot-generated SVG plot used in libinput user documentation, showing low-DPI pointer acceleration behavior.
  - It includes dense path geometry for plotted curves and final canvas framing.

- **Important symbols/configuration seen**
  - Group/series structure via `<g id="gnuplot_plot_4"><title>1000dpi</title>...`.
  - Series styling: `stroke='rgb(230, 159, 0)'`, `stroke-width`, `stroke-linecap`, `stroke-linejoin`.
  - Large `<path d='M... L...'>` coordinate sequences representing sampled curve points.
  - Final plot border path: `M55.3,16.7 ... L575.0,422.4 ... Z`.
  - Text label placement via `<g transform="translate(...)" ...><text>1000dpi</text>`.

- **Dependencies**
  - SVG-capable renderer (browser/docs viewer).
  - Upstream generation toolchain is likely gnuplot (inferred from `gnuplot_plot_*` ids and structure), not handwritten SVG.

- **Integration role**
  - Acts as a static documentation asset under `doc/user/svg/`, likely referenced by user-facing docs/pages explaining pointer acceleration curves across DPI variants.
  - The chunk closes the full SVG (`</svg>`), so it is structurally critical for valid rendering.

- **Risks / maintenance concerns**
  - Extremely verbose numeric path data is fragile for manual edits and creates noisy diffs.
  - Tiny coordinate changes can alter visual interpretation without obvious textual meaning.
  - If regenerated with different gnuplot/version/settings, output may churn heavily even for minor source changes.

- **Study notes**
  - Treat this as generated artifact; prefer editing plot source/data and regenerating.
  - For review, focus on legend labels, stroke colors, and bounding box consistency rather than raw path points.
  - Since this is chunk 2/2, axis labels/scales and earlier plot definitions are likely in chunk 1; cross-check those for semantic interpretation.
