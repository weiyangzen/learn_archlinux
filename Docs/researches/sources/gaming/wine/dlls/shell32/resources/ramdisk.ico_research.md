# Research: sources/gaming/wine/dlls/shell32/resources/ramdisk.ico

Source group: `group-019456-1071bce33f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/resources/printer.ico`
- **Purpose**: Compiled Windows icon container for the Shell32 “printer” asset, intended for runtime/icon-resource consumption.
- **Important symbols/configuration**:
  - Standard ICO directory with **multiple image entries** (mixed size/depth variants).
  - Contains classic BMP-style icon payloads (indexed + RGBA variants) plus an embedded **PNG chunk** (typical for large 256px layer).
  - Embedded PNG metadata shows an edit timestamp (`2018-04-20T16:28:37+02:00`).
- **Dependencies**: No code/runtime logic; depends on Windows icon format support in the resource loader.
- **Integration role**: Final distributable icon asset used by Shell32 resources (selection by size/color depth at runtime).
- **Risks**:
  - Binary-only editing is error-prone; easy to break offsets/headers.
  - Palette/alpha consistency across entries can drift and cause visual mismatches.
- **Study notes**:
  - Treat as generated artifact; prefer editing the SVG source and re-exporting.
  - If visual bugs appear, compare per-entry alpha masks and 16/32/48/256 variants.

## `sources/gaming/wine/dlls/shell32/resources/printer.svg`
- **Purpose**: Source artwork for the printer icon family (multi-size variants in one canvas).
- **Important symbols/configuration**:
  - Inkscape-authored SVG (`inkscape 0.92.3`), with heavy `<defs>` usage (gradients like `linearGradient32xx`, `radialGradient32xx`).
  - Size-target markers/IDs: `icon:16-*`, `icon:32-*`, `icon:48-*`, `icon:256-32`.
  - Mixed strategy: vector groups (`g3271`, `g3487`, `g1111`) plus embedded base64 PNGs for specific low-color variants.
- **Dependencies**: SVG/gradient rendering and export tooling (Inkscape or equivalent); no executable code dependency.
- **Integration role**: Canonical editable source used to regenerate `.ico` outputs.
- **Risks**:
  - Many duplicated gradient definitions/IDs increase maintenance overhead.
  - Embedded raster fragments can diverge from vector versions across updates.
- **Study notes**:
  - Map each `icon:*` ID to ICO output entries before modifying.
  - Keep transform/scale consistency when touching both `g3487` (small) and `g1111` (large) groups.

## `sources/gaming/wine/dlls/shell32/resources/ramdisk.ico`
- **Purpose**: Compiled Windows icon container for the Shell32 “ramdisk” asset.
- **Important symbols/configuration**:
  - Multi-entry ICO with indexed and truecolor variants; includes larger PNG-based layer.
  - Embedded PNG metadata indicates timestamp (`2018-04-20T16:56:40+02:00`).
- **Dependencies**: ICO parsing/rendering in Windows-compatible resource stack.
- **Integration role**: Runtime-facing icon resource chosen by UI scaling/depth needs.
- **Risks**:
  - Editing binary icon entries directly can corrupt image directory offsets.
  - Different bit-depth variants may not stay visually aligned if regenerated inconsistently.
- **Study notes**:
  - Verify all target sizes after regeneration (especially low-depth fallback entries).
  - Keep this file synchronized with `ramdisk.svg` as the source of truth.

## `sources/gaming/wine/dlls/shell32/resources/ramdisk.svg`
- **Purpose**: Source design for ramdisk icon set across multiple resolutions/depth targets.
- **Important symbols/configuration**:
  - Inkscape SVG with extensive gradient defs (`linearGradient14780`, `14861`, many derived IDs).
  - Explicit per-size target regions and assets: `icon:16-*`, `icon:32-*`, `icon:48-*`, `icon:256-32`.
  - Vector groups for key variants (`g3345`, `g3666`, `g3873`, `g1005`) plus embedded base64 PNG image nodes for some indexed outputs.
- **Dependencies**: Inkscape/SVG export pipeline; no runtime code dependency.
- **Integration role**: Editable master used to produce `.ico` entries for shell resources.
- **Risks**:
  - Large duplicated gradient/shape blocks are easy to desync between sizes.
  - Hybrid raster+vector approach can produce inconsistent look between depth variants.
- **Study notes**:
  - Track which group maps to 16/32/48/256 output before edits.
  - Consider refactoring repeated defs if long-term maintenance is expected.

## `sources/gaming/wine/dlls/shell32/resources/recent.ico`
- **Purpose**: Compiled icon container for the Shell32 “recent” asset.
- **Important symbols/configuration**:
  - ICO header indicates **multiple entries** (including a 256-size entry encoded as `0x00` dimensions in ICO semantics).
  - Includes large embedded PNG payload and additional BMP-style entries at smaller sizes/depths.
  - Embedded PNG metadata timestamp (`2018-08-20T19:46:33+02:00`).
- **Dependencies**: Standard Windows ICO/resource loader behavior.
- **Integration role**: Final runtime icon used by shell UI/resource tables.
- **Risks**:
  - Mixed PNG/BMP entry sets can hide regressions at specific scaling levels.
  - Binary diff review is difficult; visual regressions can slip through.
- **Study notes**:
  - Validate this icon at multiple DPI/scales and color depths.
  - Prefer upstream SVG/source-based regeneration workflow (if available) rather than manual binary edits.

