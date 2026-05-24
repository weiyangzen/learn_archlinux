# Research: sources/gaming/wine/dlls/shell32/resources/control.svg

Source group: `group-019445-7e725f960717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/audio.ico`
- **Purpose**: Final multi-resolution Windows icon asset for Shell32 “audio” icon.
- **Important structure**: ICO directory indicates multiple frames (256/48/32/16 variants) with mixed encodings: modern PNG-compressed frame(s) plus BMP-style legacy frames at several bit depths (32-bit RGBA, lower-bit indexed variants).
- **Dependencies**: Consumed by Windows/Wine icon loaders; depends on ICO parser behavior for frame selection by size and color depth.
- **Integration role**: Runtime-ready resource paired with `audio.svg` as editable source.
- **Risks**: Binary-only editing is error-prone (offset table, palette/mask integrity). Duplicate/near-duplicate frames increase size and can hide regressions.
- **Study notes**: Prefer editing `audio.svg` then regenerating `.ico`; verify all target sizes still render cleanly on legacy and high-DPI paths.

### `sources/gaming/wine/dlls/shell32/resources/audio.svg`
- **Purpose**: Authoring source for the “audio” icon family.
- **Important symbols/config**:  
  - Size slot markers: `icon:256-32`, `icon:48-32`, `icon:32-32`, `icon:16-32`.  
  - Embedded fallback rasters via `<image ... xlink:href="data:image/png;base64,...">` for lower-depth variants (`*-8`, `*-4`).  
  - Heavy gradient use (`radialGradient*`, `linearGradient*`) and highlight/shadow paths (`path7042*`, `path2311*`, etc.).  
  - Metadata includes creator/license (CC0/Jakub Steiner).
- **Dependencies**: SVG renderer + Inkscape-compatible IDs/gradients; xlink namespace for embedded PNG data URIs.
- **Integration role**: Canonical editable design feeding generated ICO frames.
- **Risks**: Embedded PNG blocks can drift from vector geometry if not regenerated together; many duplicated gradient IDs raise maintenance cost.
- **Study notes**: Keep slot IDs stable; treat embedded raster variants as derived artifacts, not independent designs.

### `sources/gaming/wine/dlls/shell32/resources/blank.ico`
- **Purpose**: Blank/transparent icon placeholder in ICO form.
- **Important structure**: Multi-frame ICO with an empty 256x256 PNG frame and many tiny monochrome/low-depth BMP-style frames that are effectively blank.
- **Dependencies**: ICO decoder behavior for transparent alpha + AND-mask handling.
- **Integration role**: Used where Shell32 needs a valid icon resource that visually renders as empty.
- **Risks**: Easy to accidentally introduce non-transparent pixels in one subframe; palette/mask corruption can cause visible artifacts on old paths.
- **Study notes**: Regression-test transparency at all sizes/backgrounds, especially classic-theme/low-color scenarios.

### `sources/gaming/wine/dlls/shell32/resources/blank.svg`
- **Purpose**: Minimal SVG template defining empty icon slots for blank icon generation.
- **Important symbols/config**: Only transparent `<rect>` slot markers (`icon:256-32`, `icon:48-*`, `icon:32-*`, `icon:16-*`).
- **Dependencies**: Slot ID naming convention used by icon-generation tooling/workflow.
- **Integration role**: Source-of-truth layout for producing a no-op/blank ICO.
- **Risks**: Duplicate ID issue: `icon:16-32` appears twice (last one likely intended to be a different depth slot), which can break ID-based tooling.
- **Study notes**: Normalize unique IDs before automation relies on DOM lookup.

### `sources/gaming/wine/dlls/shell32/resources/control.ico`
- **Purpose**: Final multi-resolution “control panel/control” icon ICO.
- **Important structure**: 10-frame ICO covering 16/32/48 (+256) with mixed depths (4/8/32-bit) and embedded PNG for high-res frame.
- **Dependencies**: Windows/Wine icon selection logic (size/depth preference), BMP palette + mask decoding for legacy frames.
- **Integration role**: Runtime artifact corresponding to `control.svg`.
- **Risks**: Frame mismatch vs SVG (old raster variants lingering), large binary diff noise, and legacy-depth artifacts if palette entries shift.
- **Study notes**: Validate icon appearance at all classic sizes; do not hand-edit binary offsets.

### `sources/gaming/wine/dlls/shell32/resources/control.svg`
- **Purpose**: Full vector master for control icon family, including multiple size targets.
- **Important symbols/config**:  
  - Many gradients/filters (`linearGradient*`, `radialGradient*`, `filter3391`, `filter3436`).  
  - Inkscape metadata/namespaces and duplicated collected gradient aliases (`*1011`, `*1111`, etc.).  
  - Grouped compositions for different target sizes (`g1109`, `g3430`, `g3702`, `g3008`) plus embedded PNG for `*-8`/`*-4` slots.  
  - Slot markers (`icon:256-32`, `icon:48-32`, `icon:32-32`, `icon:16-32`).
- **Dependencies**: Inkscape-style SVG features, xlink data URIs, filter support.
- **Integration role**: Primary editable source from which ICO variants are generated.
- **Risks**: Very high complexity/duplication in `<defs>` increases accidental breakage risk; embedded raster blocks can become inconsistent with vector updates.
- **Study notes**: Refactor only with care; preserve IDs and group structure expected by downstream tooling/scripts.

### `sources/gaming/wine/dlls/shell32/resources/copy.ico`
- **Purpose**: Final multi-resolution ICO for “copy” action/icon.
- **Important structure**: 10-frame ICO with one high-res PNG frame and multiple 48/32/16 legacy frames at 32-bit plus indexed depths; appears to include repeated indexed variants for compatibility.
- **Dependencies**: Same ICO decode path considerations (alpha, palette, AND mask, size/depth selection).
- **Integration role**: Runtime Shell32 icon resource (no paired SVG shown in this work item).
- **Risks**: Without an adjacent SVG in this set, provenance/editability is weaker; binary-only updates are brittle and hard to review.
- **Study notes**: If future visual changes are needed, first locate or reconstruct its vector source to avoid direct ICO surgery.

