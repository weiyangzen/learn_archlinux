# Research: sources/gaming/wine/dlls/shell32/resources/trash_file.ico

Source group: `group-019459-138f1ca6cfd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/resources/shut_down.ico`
- **Purpose:** Compiled multi-resolution Windows icon for the Shell32 “shut down” asset.
- **Important structure/config:** Binary ICO with an icon directory and multiple image entries (16/32/48/256-scale variants and mixed 4/8/32-bit encodings; includes PNG-compressed payload for high-res entries).
- **Dependencies:** Windows/Wine icon loader behavior (ICO parsing, alpha/mask handling), and whatever build/resource step packages this into `shell32`.
- **Integration role:** Runtime-friendly fallback/primary icon source where raster `.ico` is required (dialogs, legacy icon extraction paths, non-SVG consumers).
- **Risks:** Binary diffs are opaque in reviews; per-size variants can drift stylistically; low-bit-depth entries can show palette/banding/halo artifacts; alpha-vs-AND-mask mismatches can appear on some render paths.
- **Study notes:** Verify size table and bit depths with `icotool -l`; extract and visually compare per-size layers (`icotool -x`) against `shut_down.svg` to catch divergence.

## `sources/gaming/wine/dlls/shell32/resources/shut_down.svg`
- **Purpose:** Source-design SVG for the “shut down” icon family, including multiple target sizes and stylistic variants.
- **Important symbols/config:** Large `<defs>` block with many `linearGradient`/`radialGradient` IDs, repeated scaled gradient sets, explicit icon guides (`id="icon:256-32"`, `icon:48-32`, `icon:32-32`), and embedded base64 PNG `<image>` nodes for alternative 48/32/16 outputs.
- **Dependencies:** SVG renderer supporting `xlink:href` gradient references and embedded data-URI PNG images.
- **Integration role:** Authoring/master asset from which raster outputs are derived or compared; also a direct vector resource candidate for modern paths.
- **Risks:** High ID duplication/variant suffixes (`-6`, `-9`, etc.) are easy to break during edits; embedded PNG snapshots may become stale vs vector layers; large inline blobs reduce maintainability.
- **Study notes:** Track which elements belong to each size block before editing; keep gradient ID mapping stable; validate visual parity of vector vs embedded raster at 16/32/48.

## `sources/gaming/wine/dlls/shell32/resources/sleep.ico`
- **Purpose:** Compiled multi-resolution Windows icon for the Shell32 “sleep/screensaver” asset.
- **Important structure/config:** Multi-entry ICO (16/32/48/256 class images, mixed color depths, high-res PNG-containing entry plus classic BMP-style subimages).
- **Dependencies:** ICO decoding in Wine/Windows shell paths, including transparency behavior.
- **Integration role:** Raster delivery format for shell/UI surfaces that consume `.ico` directly.
- **Risks:** Same maintenance issues as other ICO binaries (non-reviewable changes, potential per-size inconsistency, old palette entries causing visible degradation at small sizes).
- **Study notes:** Audit extracted frames for aliasing/outline consistency; ensure low-size glyph remains recognizable and matches `sleep.svg` semantics.

## `sources/gaming/wine/dlls/shell32/resources/sleep.svg`
- **Purpose:** Master SVG artwork for the “sleep” icon set (monitor + moon/stars motif) across multiple icon sizes.
- **Important symbols/config:** Extensive gradient definitions, repeated scaled groups for 256/48/32 regions, icon guide rectangles (`icon:256-32`, `icon:48-32`, `icon:32-32`), metadata naming Jakub Steiner and CC0/public-domain dedication, and embedded PNG alternatives for 48/32/16.
- **Dependencies:** SVG gradient/link support and correct handling of embedded raster data URIs.
- **Integration role:** Editable source-of-truth for appearance; likely upstream for generated/icon-packed raster assets.
- **Risks:** Large, layered SVG is fragile to manual refactors; repeated duplicated defs can desynchronize; mixing vector + embedded raster can introduce accidental precedence/confusion.
- **Study notes:** When modifying, isolate one size block at a time and regression-check all size guides; keep licensing metadata intact; compare output at dark/light backgrounds for edge halos.

## `sources/gaming/wine/dlls/shell32/resources/trash_file.ico`
- **Purpose:** Compiled multi-resolution Windows icon for the Shell32 “trash file” asset.
- **Important structure/config:** ICO with many subimages (16/32/48 plus high-res PNG-based data), combining indexed and RGBA representations.
- **Dependencies:** Icon parser and alpha/mask composition in target shell implementation.
- **Integration role:** Consumable runtime icon asset for trash/file-related shell visuals where `.ico` lookup is used.
- **Risks:** Asset is binary-heavy and hard to diff; many per-size layers increase chance of mismatch; palette-based small sizes can lose detail in trash-can/file overlays.
- **Study notes:** Extract and inspect each frame, especially 16x16/32x32 legibility; verify silhouette and contrast against typical shell backgrounds; keep this synchronized with any corresponding vector source if present.

