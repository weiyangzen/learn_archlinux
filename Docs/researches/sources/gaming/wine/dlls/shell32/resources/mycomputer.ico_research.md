# Research: sources/gaming/wine/dlls/shell32/resources/mycomputer.ico

Source group: `group-019452-80024c8cddcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/resources/menu.svg`
- **Purpose:** Master artwork for a “menu” icon family (horizontal bar motif) across multiple target sizes.
- **Important symbols/config:** `defs` contains reusable gradients (`linearGradient1322`, `linearGradient7916`, many cloned IDs); size anchors via `rect` IDs `icon:256-32`, `icon:48-32`, `icon:32-32`; embedded PNG variants (`icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:32-4`, `icon:16-*`).
- **Dependencies:** SVG + `xlink` gradient/image references; heavy Inkscape-style duplicated gradient definitions.
- **Integration role:** Source-side icon sheet; paired `.ico` assets in same folder indicate this participates in multi-size shell32 icon packaging.
- **Risks:** Large inlined base64 PNG payloads and duplicated gradient IDs make diffs noisy and manual edits error-prone.
- **Study notes:** Metadata shows Tango/CC0 lineage (Andreas Nilsson, 2006), useful for license/provenance tracking.

## `sources/gaming/wine/dlls/shell32/resources/move.ico`
- **Purpose:** Runtime `.ico` container for the “move” icon.
- **Important symbols/config:** ICO directory header indicates multiple images (`0x000A` entries); includes mixed size/depth payloads and a large PNG-compressed frame.
- **Dependencies:** Windows ICO format internals (icon directory + per-image BMP/PNG blobs + masks).
- **Integration role:** Direct consumable resource for Windows shell icon loading paths.
- **Risks:** Binary-only reviewability; small visual tweaks create opaque binary churn; manual editing can corrupt offsets/masks.
- **Study notes:** Best treated as build artifact relative to `move.svg` when possible.

## `sources/gaming/wine/dlls/shell32/resources/move.svg`
- **Purpose:** Master vector source for the “move” arrow icon family.
- **Important symbols/config:** Core arrow geometry in `g4242`/`path2801`/`path2803`/`path2490`; size anchors `icon:256-32`, `icon:48-32`, `icon:32-32`; shadow ellipses (`path4202*`); embedded PNG fallback variants (`icon:*-(8|4)`).
- **Dependencies:** Extensive gradient graph (`linearGradient*`, `radialGradient*`) and `xlink` references; Inkscape-authored structure.
- **Integration role:** Authoring source aligned with final ICO outputs for shell32 resources.
- **Risks:** Many duplicated gradient definitions and mixed vector/raster content increase maintenance complexity.
- **Study notes:** Metadata is CC0 (Jakub Steiner, contributor Andreas Nilsson); subject tags appear generic/non-semantic for this icon.

## `sources/gaming/wine/dlls/shell32/resources/mycomputer.ico`
- **Purpose:** Runtime `.ico` container for “My Computer” icon variants.
- **Important symbols/config:** ICO header shows multiple entries; contains classic palette/bit-depth variants plus high-res PNG payload.
- **Dependencies:** Standard ICO binary layout and per-frame encoding rules.
- **Integration role:** Final shell32 icon resource consumed by Windows-compatible icon APIs.
- **Risks:** Hard to audit semantically; binary corruption risk if edited outside icon-aware tooling.
- **Study notes:** Coexists with `mycomputer.svg`, suggesting SVG-first authoring and ICO export workflow.

## `sources/gaming/wine/dlls/shell32/resources/mycomputer.svg`
- **Purpose:** High-detail master SVG for “My Computer” icon, including multiple scaled presentations.
- **Important symbols/config:** Very large `defs` block with many `linearGradient*`/`radialGradient*` and Inkscape perspective nodes; size anchors `icon:48-32`, `icon:256-32`; vector compositions in groups (`g3530`, `g3462`, `g1121`); embedded PNGs for small sizes (`icon:16-*`, `icon:32-*`, `icon:48-*`).
- **Dependencies:** Inkscape/Sodipodi namespaces and `xlink` references; substantial gradient reuse/cloning.
- **Integration role:** Primary editable art source; appears to feed exported raster/ICO assets for shell32.
- **Risks:** File is structurally dense with many near-duplicate defs and legacy editor metadata, making targeted edits fragile.
- **Study notes:** Keep edits scoped to active groups/IDs and verify output frames, since this file mixes source vector and embedded raster representations.

