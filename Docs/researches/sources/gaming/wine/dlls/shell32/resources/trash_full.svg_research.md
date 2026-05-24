# Research: sources/gaming/wine/dlls/shell32/resources/trash_full.svg

Source group: `group-019460-39dfbf9d6626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/trash_file.svg`
- **Purpose:** Master SVG/sprite sheet for “trash with file(s)” icon variants used by `shell32`.
- **Important symbols/configuration:** Large `<defs>` block with many `linearGradient`/`radialGradient` IDs; multiple icon slots named like `icon:16-4`, `icon:16-8`, `icon:16-32`, `icon:32-4`, `icon:48-8`, `icon:256-32`; grouped vector drawings (`g3409`, `g3690`, `g956`) at different scales.
- **Dependencies:** SVG 1.1 namespaces (`xlink`, `inkscape`, `sodipodi`), embedded base64 PNGs for low-color variants.
- **Integration role:** Likely source asset feeding ICO/resource packaging (size/depth matrix encoded in `icon:<size>-<bpp>` IDs).
- **Risks:** High duplication in gradient definitions, mixed raster+vector content, and Inkscape-specific metadata make edits error-prone.
- **Study notes:** Treat as generator/source-of-truth; preserve ID names and slot geometry when editing.

### `sources/gaming/wine/dlls/shell32/resources/trash_full.ico`
- **Purpose:** Compiled Windows `.ico` binary for “trash full” icon.
- **Important symbols/configuration:** ICO header indicates **10 images** (`00 00 01 00 0A 00`), with multiple size/bit-depth entries; includes PNG-compressed large image payload plus BMP-style lower-size payloads.
- **Dependencies:** Windows ICO format consumer in `shell32`; resource compiler/linker pipeline.
- **Integration role:** Runtime-ready icon resource (not authoring source), paired with SVG/PNG-derived variants.
- **Risks:** Binary/non-diff-friendly; easy to desync from SVG source; manual byte editing is impractical.
- **Study notes:** Regenerate from source assets/tools rather than hand-modify.

### `sources/gaming/wine/dlls/shell32/resources/trash_full.svg`
- **Purpose:** Authoring SVG for the “trash full” icon family.
- **Important symbols/configuration:** Extensive gradient library; vector body paths (`path1751`, `path1841`, etc.); scale-specific groups; icon slot IDs (`icon:256-32`, `icon:48-*`, `icon:32-*`, `icon:16-*`); embedded PNGs for indexed/low-depth variants.
- **Dependencies:** SVG/xlink rendering stack; Inkscape-style structure; downstream icon extraction/build scripts.
- **Integration role:** Primary editable source from which ICO-sized/depth variants are composed.
- **Risks:** Very dense path data and repeated transformed gradients increase regression risk during small visual tweaks.
- **Study notes:** Metadata declares creator/license context (Jakub Steiner, CC0), useful for provenance tracking.

### `sources/gaming/wine/dlls/shell32/resources/update.ico`
- **Purpose:** Compiled ICO binary for an “update”/refresh-style shell icon.
- **Important symbols/configuration:** Also a **10-image** ICO container with mixed payload types (PNG block plus classic bitmap entries) across several sizes/bit depths.
- **Dependencies:** Windows ICO decoding and shell resource loading in Wine `shell32`.
- **Integration role:** Direct runtime asset consumed by shell UI/resource tables.
- **Risks:** Opaque binary, hard to review in diffs, and potentially stale versus any upstream design source.
- **Study notes:** If visual changes are needed, locate/update the corresponding source artwork and rebuild this ICO instead of editing bytes.

