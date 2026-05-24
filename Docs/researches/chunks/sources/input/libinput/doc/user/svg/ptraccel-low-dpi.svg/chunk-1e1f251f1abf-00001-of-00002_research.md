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
