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
