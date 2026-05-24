# Research: sources/desktop/gtk/demos/node-editor/data/scalable/apps/org.gtk.gtk4.NodeEditor.Devel.svg

Source group: `group-010398-2f473c05f843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/node-editor/data/scalable/apps/org.gtk.gtk4.NodeEditor.Devel.svg`

- Purpose: Development icon variant for the GTK4 Node Editor demo app (`.Devel` app ID), visually matching the base icon but adding a development-style overlay.
- Important symbols/configuration:
- `linearGradient` ids `a`..`f`: color ramps for the three node blocks and connector highlights.
- Shared metallic connector gradients use `xlink:href="#b"` via `c` and `d`.
- `clipPath` ids `g`,`h`,`m`,`n`, `filter` id `i`, masks `j`,`k`: define masked compositing.
- `linearGradient` `l` plus final masked paths create a yellow diagonal stripe overlay in the lower area (dev badge effect).
- All geometry is explicit `path` data; canvas is fixed at `128x128` with `viewBox="0 0 128 128"`.
- Dependencies:
- Pure SVG features (gradients, masks, clip paths, color matrix filter).
- Depends on renderer support for SVG 1.1 features including `xlink:href`.
- Integration role:
- Likely used by desktop/app packaging for the development build icon keyed by `org.gtk.gtk4.NodeEditor.Devel`.
- Maintains visual parity with production icon while signaling non-release status.
- Risks:
- `xlink:href` is legacy in SVG2 contexts; some strict tooling may warn.
- Complex mask/filter stack may rasterize differently across icon pipelines.
- Duplicate core shape paths (inside mask and again in main body) increase maintenance burden if icon shape changes.
- Study notes:
- Compare with non-`Devel` file to isolate overlay logic (`j/k/l` + final masked group).
- If simplifying, keep only one source of base geometry and compose overlay non-destructively.

## FILE: `sources/desktop/gtk/demos/node-editor/data/scalable/apps/org.gtk.gtk4.NodeEditor.svg`

- Purpose: Base production icon for GTK4 Node Editor demo app.
- Important symbols/configuration:
- Gradients `a`..`f` define the full visual language: green top node, purple/orange bottom nodes, metallic connector rods.
- Eight primary `path` elements draw raised blocks and connectors (shadow/base layering via paired paths per block).
- Fixed `128x128` viewport; no masks/filters/clip paths in this variant.
- Dependencies:
- Only standard SVG gradient + path rendering.
- Uses `xlink` namespace for gradient inheritance (`c`/`d` from `b`).
- Integration role:
- Canonical icon asset for app ID `org.gtk.gtk4.NodeEditor`.
- Serves as baseline art reused by `Devel` variant.
- Risks:
- Manual path/gradient IDs are terse (`a`..`f`), making edits error-prone.
- Repetitive path layering can drift if one layer is edited without its pair.
- Legacy `xlink` usage may require future modernization.
- Study notes:
- Treat this file as source-of-truth geometry.
- For branding updates, adjust gradient stops first; structure is already minimal and straightforward.

