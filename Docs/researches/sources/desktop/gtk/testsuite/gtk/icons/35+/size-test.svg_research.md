# Research: sources/desktop/gtk/testsuite/gtk/icons/35+/size-test.svg

Source group: `group-010775-49b31e5fc965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/gtk/icons/35+/size-test.svg`

**Purpose**
- Test asset SVG for GTK icon tests (likely for a `35+` size bucket) with an explicit canvas size of `40x40`.
- The visible payload is the text `40`, suggesting it is used to validate icon size selection/scaling behavior.

**Important symbols / configuration**
- Root `<svg>`: `width="40"`, `height="40"`, `version="1.1"`.
- Main drawable group: `<g id="layer1" transform="translate(0,-1012.3622)">`.
- Visible content: `<text id="text2985">` with `<tspan id="tspan3043">40</tspan>`.
- Styling of text uses `font-size:25px` and `font-family:Sans`.
- Contains Inkscape-specific metadata (`sodipodi:*`, `inkscape:*`) and extra empty `flowRoot` blocks that do not contribute visible output.

**Dependencies**
- Any SVG-capable render path used by GTK tests (e.g., SVG loader/render backend).
- Font fallback/availability for `Sans` can influence glyph metrics and raster output in rendering comparisons.

**Integration role**
- Serves as a fixture under GTK testsuite icons, likely paired with other size-labeled assets to verify icon lookup/rendering at or above certain size thresholds (`35+` directory semantics).

**Risks / fragility**
- Text-based fixtures are sensitive to font/rendering differences across environments, potentially causing visual diffs.
- Editor-generated metadata/noise (`flowRoot`, Inkscape fields) can obscure meaningful diffs during maintenance.
- Coordinate transform with large negative Y offset is valid but less human-readable than normalized local coordinates.

**Study notes**
- If tests compare pixels, confirm whether CI pins font/render stack to avoid false failures.
- Consider whether this fixture could be simplified (remove empty `flowRoot` elements) without changing expected output.
- Check sibling files in adjacent size directories to infer the full icon-size test matrix.

