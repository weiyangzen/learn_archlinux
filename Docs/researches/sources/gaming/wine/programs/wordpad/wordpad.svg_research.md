# Research: sources/gaming/wine/programs/wordpad/wordpad.svg

Source group: `group-020468-62d89405f770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/wordpad/wordpad.svg`

- **Purpose**
  - Master asset sheet for WordPad icons across multiple sizes and color depths, with both vector-drawn and embedded bitmap variants.

- **Important symbols / configuration**
  - `id="icon:<size>-<bpp>"` image blocks (for example `icon:16-4`, `icon:16-8`, `icon:16-32`, `icon:32-4`, etc.) indicate palette/depth-specific icon cells.
  - Transparent marker rects like `icon:32-32`, `icon:48-32`, `icon:256-32` define extraction regions for specific outputs.
  - Large `<defs>` block contains many gradients/filters (`linearGradient*`, `radialGradient*`, `filter3391*`) reused by grouped vector art (`g3639`, `g5163`, `g3283`).
  - Contains base64 PNG payloads inline via `<image xlink:href="data:image/png;base64,...">`.

- **Dependencies**
  - Inkscape-authored SVG (metadata shows old Inkscape versions).
  - Whatever Wine build tooling parses ID naming conventions to generate `.ico` resources.

- **Integration role**
  - Acts as a single source for multi-resolution app icon packaging used by WordPad resources in Wine.

- **Risks**
  - High duplication in gradients/IDs makes manual edits fragile.
  - Mixed vector + embedded raster can drift (one variant updated, others stale).
  - Large inline base64 blobs are hard to diff/review and easy to corrupt.

- **Study notes**
  - Treat ID naming as contract with build scripts.
  - If modifying visual design, verify all size/depth variants (`16/32/48/256`, `4/8/32bpp`) remain coherent.
  - Prefer scripted export/regeneration over hand-editing base64 image data.

---

## `sources/gaming/wine/programs/wordpad/zoom.cur`

- **Purpose**
  - Compiled Windows cursor file for WordPad zoom cursor(s), runtime-consumable by Win32 APIs.

- **Important symbols / configuration**
  - Binary header starts with `00 00 02 00` (CUR type) and count `06 00` (6 cursor images).
  - Directory entries encode multiple sizes and hotspots (inferred from header bytes): 64x64, 48x48, 32x32; with paired variants likely truecolor and low-color/monochrome.
  - Hotspots are encoded per entry (matching 64/48/32 layouts).

- **Dependencies**
  - Windows CUR container format (ICO-like with hotspot fields).
  - Generated from source artwork (likely `zoom.svg`) through icon/cursor conversion tooling.

- **Integration role**
  - Final shipped cursor artifact loaded by the WordPad program/resources for zoom-pointer behavior.

- **Risks**
  - Binary-only file is opaque to code review and conflict resolution.
  - Easy to desynchronize from SVG source if regenerated inconsistently.
  - Hotspot mistakes cause visible UX misalignment even when image looks correct.

- **Study notes**
  - Validate with cursor inspection tools (hotspot + per-size rendering).
  - Keep deterministic generation steps documented; avoid manual binary edits.

---

## `sources/gaming/wine/programs/wordpad/zoom.svg`

- **Purpose**
  - Source sheet for zoom cursor graphics at multiple sizes, including hotspot metadata and variant outputs.

- **Important symbols / configuration**
  - `hotspot:64`, `hotspot:48`, `hotspot:32` rects define click point coordinates.
  - `cursor:<size>-32` rects define 32bpp cursor extraction regions.
  - Vector groups (`g6087`, `g4858`, `g4872`) are scaled instances of the same magnifier-plus motif for 64/48/32 outputs.
  - Embedded bitmap fallbacks via `cursor:64-1`, `cursor:48-1`, `cursor:32-1` (base64 PNG images), likely for 1bpp/legacy generation paths.

- **Dependencies**
  - Inkscape SVG authoring conventions plus ID-based extraction expectations.
  - Cursor build pipeline that maps IDs/hotspots to `.cur` entries.

- **Integration role**
  - Canonical editable source feeding `zoom.cur` and possibly other cursor resource variants.

- **Risks**
  - Duplicate geometry across three scaled groups increases maintenance overhead.
  - Mixed vector/raster variants can diverge visually.
  - Hotspot IDs are tiny/invisible objects; accidental moves break pointer accuracy.

- **Study notes**
  - Preserve ID names and hotspot positions during edits.
  - After changes, regenerate `.cur` and verify all three sizes plus hotspot alignment in-app.
  - Consider refactoring to shared symbols/use-elements if future maintainers frequently edit this asset.

