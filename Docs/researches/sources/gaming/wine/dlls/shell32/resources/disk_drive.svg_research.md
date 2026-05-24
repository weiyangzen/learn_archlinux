# Research: sources/gaming/wine/dlls/shell32/resources/disk_drive.svg

Source group: `group-019447-205c6a8c43d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shell32/resources/desktop.svg`
- **Purpose:** SVG source sheet for the `desktop` shell icon family, combining vector master art plus embedded raster variants.
- **Important symbols/config:** Uses `id` naming like `icon:16-4`, `icon:16-8`, `icon:16-32`, `icon:32-4`, etc., and placeholder rectangles like `icon:256-32`; heavy `<defs>` reuse of gradients (`linearGradient*`, `radialGradient*`), plus repeated Inkscape-collected aliases.
- **Dependencies:** Standard SVG + `xlink` data-URI PNG payloads; authored in Inkscape 0.92.3.
- **Integration role:** Likely consumed by Wine icon/resource generation logic that maps `icon:<size>-<depth>` elements into `.ico` outputs.
- **Risks:** Duplicate gradient definitions and mixed vector/raster content can drift out of sync; manual edits are error-prone because IDs are build-significant.
- **Study notes:** `g3007`, `g3089`, and scaled `g994` appear to represent different size targets from one base motif.

## FILE: `sources/gaming/wine/dlls/shell32/resources/disk_drive.ico`
- **Purpose:** Compiled Windows `.ico` for disk-drive/floppy-style shell icon.
- **Important symbols/config:** ICO header indicates a multi-image set (10 entries) covering common sizes/depths (16/32/48 with 4/8/32bpp plus 256 entry). Contains embedded PNG chunk (`IHDR` 256x256) and PNG text timestamps.
- **Dependencies:** Windows icon decoder behavior (BMP-style and/or PNG frames in ICO).
- **Integration role:** Runtime-ready icon asset used directly by shell32 resources.
- **Risks:** Binary format is hard to diff/review; easy for this file to diverge from SVG source; palette/alpha regressions are difficult to spot in text diffs.
- **Study notes:** Timestamp metadata in embedded PNG suggests asset export workflow around 2018-04-20.

## FILE: `sources/gaming/wine/dlls/shell32/resources/disk_drive.svg`
- **Purpose:** Editable source for disk-drive icon family.
- **Important symbols/config:** `sodipodi:docname="floppy.svg"` (name mismatch vs file path), multiple gradients for body/shine/shadow, embedded low-size PNGs (`icon:*` IDs), vector groups for larger variants (`g2950`, `g3242`, scaled `g934`).
- **Dependencies:** Inkscape-authored SVG, gradient-heavy rendering, embedded raster data URIs.
- **Integration role:** Source-of-truth candidate for regenerating `disk_drive.ico` variants.
- **Risks:** Filename/docname inconsistency can confuse tooling or maintainers; duplicated defs increase maintenance cost.
- **Study notes:** Structure mirrors other shell32 icon sheets: raster compatibility thumbnails + vector master composition.

## FILE: `sources/gaming/wine/dlls/shell32/resources/document.ico`
- **Purpose:** Compiled `.ico` for document/file icon.
- **Important symbols/config:** Multi-frame ICO (same general 10-frame layout pattern: 16/32/48 at 4/8/32bpp + 256 PNG entry).
- **Dependencies:** Windows ICO support including alpha-enabled PNG frame for large size.
- **Integration role:** Direct shell32 resource payload for document icon display.
- **Risks:** Binary-only review, possible stale frames relative to SVG, and hard-to-detect antialias/alpha changes.
- **Study notes:** Embedded PNG text timestamps indicate export metadata (2018-04-20).

## FILE: `sources/gaming/wine/dlls/shell32/resources/document.svg`
- **Purpose:** Vector/raster hybrid source sheet for document icon family.
- **Important symbols/config:** Gradient stacks (`radialGradient2878`, `3441`, etc.), embedded PNGs for small sizes, and grouped vector compositions for 32/48/256-style outputs (`g989`, `g1101`, `g1167`).
- **Dependencies:** Inkscape SVG semantics; many `inkscape:collect="always"` duplicated gradient aliases.
- **Integration role:** Editable master for document icon regeneration and consistency across depths/sizes.
- **Risks:** Large duplicated defs and repeated groups can introduce accidental mismatch between displayed sizes.
- **Study notes:** Visual motif (paper body, binder holes, text lines) is parameterized mainly by gradients and repeated rect-line elements.

## FILE: `sources/gaming/wine/dlls/shell32/resources/drive.ico`
- **Purpose:** Compiled `.ico` for generic drive/storage icon.
- **Important symbols/config:** Multi-frame ICO with standard small/medium sizes and a 256 PNG frame; binary payload includes indexed and alpha variants.
- **Dependencies:** Windows icon selection by size/depth at runtime.
- **Integration role:** Final shell32 resource artifact used by the application.
- **Risks:** Binary merge conflicts and inability to quickly audit visual changes; potential mismatch with `drive.svg`.
- **Study notes:** Same packaging pattern as `disk_drive.ico`/`document.ico`, suggesting shared build/export process.

## FILE: `sources/gaming/wine/dlls/shell32/resources/drive.svg`
- **Purpose:** Editable source sheet for drive icon variants.
- **Important symbols/config:** `icon:<size>-<depth>` embedded PNG elements, placeholder rects (`icon:32-32`, `icon:48-32`, `icon:256-32`), and major vector groups (`g3264`, `g3722`, scaled `g994`) with extensive gradient defs.
- **Dependencies:** SVG gradients + data-URI PNGs; Inkscape-specific metadata and transforms.
- **Integration role:** Likely upstream source for generating `drive.ico` and ensuring consistent shell icon rendering across resolutions.
- **Risks:** Complex transform stacks and repeated defs make targeted edits fragile; keeping embedded PNGs aligned with vector edits is non-trivial.
- **Study notes:** Shares a common design/template architecture with other shell32 icon SVGs in this batch, useful for bulk maintenance or scripted validation.

