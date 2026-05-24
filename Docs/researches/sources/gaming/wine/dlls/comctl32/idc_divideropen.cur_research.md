# Research: sources/gaming/wine/dlls/comctl32/idc_divideropen.cur

Source group: `group-018525-8defb3aea1ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32/idc_divider.cur`
- **Purpose:** Compiled Windows cursor for the “divider” drag state.
- **Important symbols/configuration:** CUR header indicates type `2` (cursor), `6` images (multi-size set, likely 64/48/32 with color + low-depth variants), with per-image hotspot coordinates.
- **Dependencies:** Loaded by Win32 cursor/resource APIs in `comctl32`; authored from the SVG counterpart.
- **Integration role:** Runtime cursor asset used during splitter/divider interactions.
- **Risks:** Binary-only artifact is hard to review; hotspot/size mismatches cause visibly wrong click point.
- **Study notes:** Treat `.svg` as source of truth; regenerate `.cur` and verify all size/hotspot entries.

### `sources/gaming/wine/dlls/comctl32/idc_divider.svg`
- **Purpose:** Editable source for divider cursor artwork and hotspot metadata.
- **Important symbols/configuration:** `hotspot:64/48/32`, `cursor:64-32`/`48-32`/`32-32` rects, scaled groups (`g8966`, `g7287`, `g7293`), embedded PNG fallbacks (`cursor:*‑1` images).
- **Dependencies:** Inkscape-style SVG structure and any asset-extraction script expecting these IDs.
- **Integration role:** Design-time master used to produce the `.cur` runtime file.
- **Risks:** Dual representation (vector + embedded base64 PNG) can drift; renaming IDs can break extraction.
- **Study notes:** Keep hotspot rects stable and synced with generated CUR hotspots.

### `sources/gaming/wine/dlls/comctl32/idc_divideropen.cur`
- **Purpose:** Compiled cursor for “divider open/expand” interaction state.
- **Important symbols/configuration:** Same CUR container pattern (multi-size, per-image hotspots), distinct hotspot coordinates from the closed divider cursor.
- **Dependencies:** Win32 cursor loader; built from `idc_divideropen.svg`.
- **Integration role:** Alternate runtime pointer when divider/open behavior is active.
- **Risks:** State-pair inconsistency (with `idc_divider.cur`) can create jumpy pointer alignment between states.
- **Study notes:** Validate hotspot continuity across open/closed cursor transitions.

### `sources/gaming/wine/dlls/comctl32/idc_divideropen.svg`
- **Purpose:** Source art for the “open divider” cursor variant.
- **Important symbols/configuration:** Same `hotspot:*` and `cursor:*` slicing contract; includes additional mirrored/open arrow paths (`path8962/8964` plus lower pair `path7880/7878`) at three scales.
- **Dependencies:** Inkscape metadata, downstream cursor-generation tooling.
- **Integration role:** Authoring source for `idc_divideropen.cur`.
- **Risks:** Complex path duplication across scales increases edit drift risk.
- **Study notes:** Prefer editing one canonical shape then propagating to scaled groups to reduce divergence.

### `sources/gaming/wine/dlls/comctl32/idc_movebutton.cur`
- **Purpose:** Compiled cursor for move-button/reposition interaction.
- **Important symbols/configuration:** CUR type with 6-image multi-resolution payload and defined hotspots (matching move-button SVG hotspot pattern).
- **Dependencies:** Win32 resource loading; generated from `idc_movebutton.svg`.
- **Integration role:** Runtime drag/move pointer for button-rearrangement UX.
- **Risks:** Large opaque binary; hotspot regression would directly affect drag precision.
- **Study notes:** Rebuild from SVG and compare cursor hotspots at 64/48/32 before shipping.

### `sources/gaming/wine/dlls/comctl32/idc_movebutton.svg`
- **Purpose:** Editable source for move-button cursor (hand + framed button motif).
- **Important symbols/configuration:** `hotspot:*` and `cursor:*` rect IDs; repeated scaled groups (`g6096`, `g6680`, `g6692`) with complex hand path and border rects; embedded PNG fallbacks.
- **Dependencies:** Inkscape path metadata (`inkscape:offset`, transforms) and extraction-by-ID workflow.
- **Integration role:** Primary design source for `idc_movebutton.cur`.
- **Risks:** Many duplicated transformed groups make manual edits error-prone; base64 fallback may become stale.
- **Study notes:** Keep group semantics and ID names unchanged; script-assisted regeneration is safer than manual binary edits.

### `sources/gaming/wine/dlls/comctl32/idi_dragarrow.ico`
- **Purpose:** Drag-arrow icon resource.
- **Important symbols/configuration:** ICO container with one `32x32` image, `1bpp` (monochrome) bitmap+mask style.
- **Dependencies:** Standard Win32 icon loading from module resources.
- **Integration role:** Lightweight drag indicator icon in classic/non-themed paths.
- **Risks:** Monochrome asset can look aliased on modern DPI/scaling.
- **Study notes:** If modernizing, preserve shape/semantics but consider higher-color-depth variants.

### `sources/gaming/wine/dlls/comctl32/idi_tt_error_md.ico`
- **Purpose:** Medium-size tooltip “error” icon.
- **Important symbols/configuration:** Single `32x32`, `4bpp` ICO with custom palette and explicit XOR/AND masks.
- **Dependencies:** Tooltip/balloon rendering code in `comctl32` resource lookup.
- **Integration role:** Shown in error-state tooltip UI.
- **Risks:** Palette-limited rendering and mask artifacts on some compositors/themes.
- **Study notes:** Keep naming and size pairing aligned with `_sm` variant.

### `sources/gaming/wine/dlls/comctl32/idi_tt_error_sm.ico`
- **Purpose:** Small-size tooltip “error” icon.
- **Important symbols/configuration:** Single `16x16`, `4bpp` ICO.
- **Dependencies:** Same tooltip icon selection path as medium icon.
- **Integration role:** Compact UI contexts needing a smaller error glyph.
- **Risks:** Small icon legibility is sensitive to palette/mask changes.
- **Study notes:** Update medium/small together to keep visual consistency.

### `sources/gaming/wine/dlls/comctl32/idi_tt_info_md.ico`
- **Purpose:** Medium-size tooltip “info” icon.
- **Important symbols/configuration:** Single `32x32`, `4bpp` ICO with palette-indexed pixel art.
- **Dependencies:** Tooltip resource mapping for info severity/type.
- **Integration role:** Info-state balloon/tooltips.
- **Risks:** Any palette edits can unintentionally remap existing indices.
- **Study notes:** Preserve palette order unless all indexed pixels are regenerated.

### `sources/gaming/wine/dlls/comctl32/idi_tt_info_sm.ico`
- **Purpose:** Small-size tooltip “info” icon.
- **Important symbols/configuration:** Single `16x16`, `4bpp` ICO.
- **Dependencies:** Shared tooltip icon selection pipeline.
- **Integration role:** Small info indicator in dense layouts.
- **Risks:** Downscaled detail loss and index-color artifacts.
- **Study notes:** Validate at 100% and scaled DPI to catch blur/aliasing regressions.

### `sources/gaming/wine/dlls/comctl32/idi_tt_warn_md.ico`
- **Purpose:** Medium-size tooltip “warning” icon.
- **Important symbols/configuration:** Single `32x32`, `4bpp` ICO with warning-style palette and mask.
- **Dependencies:** Tooltip warning-state resource usage.
- **Integration role:** Warning balloon/icon rendering.
- **Risks:** Palette/mask edits can produce halo edges around triangle/glyph.
- **Study notes:** Check contrast against both light and dark themed backgrounds.

### `sources/gaming/wine/dlls/comctl32/idi_tt_warn_sm.ico`
- **Purpose:** Small-size tooltip “warning” icon.
- **Important symbols/configuration:** Single `16x16`, `4bpp` ICO.
- **Dependencies:** Same warning icon lookup path as medium counterpart.
- **Integration role:** Small warning indicator for compact controls/tooltips.
- **Risks:** Minimal pixel budget makes symbol clarity fragile.
- **Study notes:** Keep stroke weight and center glyph readable at 1x scale.

### `sources/gaming/wine/dlls/comctl32/idt_check.bmp`
- **Purpose:** Bitmap strip for checkmark-related UI imagery (legacy `comctl32` resource).
- **Important symbols/configuration:** BMP header indicates `31x16`, `4bpp`, palette-indexed data (nonstandard width suggests tightly packed sprite/shape layout rather than full-scene art).
- **Dependencies:** GDI bitmap resource loading and any code expecting exact dimensions/indexed colors.
- **Integration role:** Reusable check/selection glyph asset in classic rendering paths.
- **Risks:** Indexed-color and odd width are easy to break during re-export; row alignment/padding errors can corrupt appearance.
- **Study notes:** If editing, preserve exact bit depth, dimensions, and palette indexing; verify byte-level size remains compatible.

