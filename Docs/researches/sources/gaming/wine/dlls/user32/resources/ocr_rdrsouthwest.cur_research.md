# Research: sources/gaming/wine/dlls/user32/resources/ocr_rdrsouthwest.cur

Source group: `group-019548-01f79e88e8f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/resources/ocr_ibeam.cur`
- **Purpose:** Compiled Windows cursor resource for the text-selection I‑beam (`OCR_IBEAM`) in multiple sizes/formats.
- **Important symbols/configuration:** CUR header shows type `2` (cursor) with **6 images**; entries align with 64/48/32 variants and distinct hotspots (matching the SVG’s `7,18` / `5,13` / `3,9`).
- **Dependencies:** Consumed by USER32 cursor-loading/resource code; likely generated from `ocr_ibeam.svg`.
- **Integration role:** Runtime artifact packaged into Wine `user32` resources for applications requesting system I‑beam cursor.
- **Risks:** Binary blob is hard to diff/review; hotspot mistakes cause text caret click offset; duplicated size tables can drift from SVG source.
- **Study notes:** Treat as generated output; verify behavior by checking hotspot alignment at 100%/HiDPI scales.

### `sources/gaming/wine/dlls/user32/resources/ocr_ibeam.svg`
- **Purpose:** Authoring source for I‑beam cursor graphics at 64/48/32 plus monochrome/raster fallbacks.
- **Important symbols/configuration:**  
  - `hotspot:64`, `hotspot:48`, `hotspot:32` rect IDs define active pixel.  
  - `cursor:64-32`, `cursor:48-32`, `cursor:32-32` define RGBA canvases.  
  - Embedded PNGs `cursor:64-1`, `cursor:48-1`, `cursor:32-1` provide 1‑bit style payloads.
- **Dependencies:** Inkscape-authored SVG conventions; Wine cursor generation tooling that parses these ID patterns.
- **Integration role:** Canonical editable source from which `.cur` variants are produced.
- **Risks:** Manual edits can break expected ID naming; path scaling/transforms can alter stroke thickness across sizes.
- **Study notes:** The design uses white fill + black stroke + soft shadow; compare generated CUR for pixel snapping quality.

### `sources/gaming/wine/dlls/user32/resources/ocr_icon.cur`
- **Purpose:** Compiled cursor for legacy `OCR_ICON` system cursor slot.
- **Important symbols/configuration:** CUR header indicates **single image** (32x32, monochrome-style entry).
- **Dependencies:** USER32 resource loading only; no visible paired SVG in this work item.
- **Integration role:** Fills compatibility cursor ID expected by old Win32 code paths.
- **Risks:** Hard to validate visually from raw binary; if outdated, behavior diverges from Windows expectations.
- **Study notes:** Because it is single-size and 1-bit-like, scaling quality on HiDPI may rely on system interpolation.

### `sources/gaming/wine/dlls/user32/resources/ocr_no.cur`
- **Purpose:** Compiled “not allowed/prohibited” system cursor (`OCR_NO`) in multiple sizes.
- **Important symbols/configuration:** Type `2`, count `6`; hotspots correspond to center-biased points (from SVG: `16,16`, `12,12`, `8,8`).
- **Dependencies:** Produced from `ocr_no.svg` and consumed by USER32 cursor APIs.
- **Integration role:** Used when apps/UI request deny/forbidden cursor feedback.
- **Risks:** Center hotspot must stay exact; any skew makes pointing feel wrong.
- **Study notes:** Contains both color and fallback-style image entries for broad compatibility.

### `sources/gaming/wine/dlls/user32/resources/ocr_no.svg`
- **Purpose:** Editable source for the prohibited-sign cursor at multiple sizes.
- **Important symbols/configuration:**  
  - Hotspot rects at center for 64/48/32.  
  - Vector geometry is red circular “no” symbol with black outline (`path7511` family).  
  - Embedded PNG fallbacks under `cursor:*‑1`.
- **Dependencies:** Inkscape metadata/transform stacks; Wine cursor-generation ID conventions.
- **Integration role:** Source of truth for `ocr_no.cur`.
- **Risks:** Multiple transformed groups can diverge subtly across sizes; color profile/AA differences may affect visual parity.
- **Study notes:** Good file to inspect for how Wine encodes both vector-derived and bitmap fallback cursor layers.

### `sources/gaming/wine/dlls/user32/resources/ocr_normal.cur`
- **Purpose:** Compiled default arrow cursor (`OCR_NORMAL`) in multi-size form.
- **Important symbols/configuration:** 6-image CUR; hotspot fields are zeroed (top-left origin) to match arrow tip at `(0,0)`.
- **Dependencies:** Built from `ocr_normal.svg`; loaded by core USER32 cursor lookup.
- **Integration role:** Primary system pointer used by most UI states.
- **Risks:** Even 1px hotspot/pixel-shape drift is highly visible across desktop.
- **Study notes:** Includes compatibility payloads (color + lower-depth style variants) in one CUR.

### `sources/gaming/wine/dlls/user32/resources/ocr_normal.svg`
- **Purpose:** Authoring source for default arrow cursor across 64/48/32.
- **Important symbols/configuration:**  
  - `hotspot:*` all at `(0,0)`.  
  - `cursor:*‑32` canvases + `cursor:*‑1` embedded PNG layers.  
  - Main arrow path set repeated with scale transforms.
- **Dependencies:** Inkscape-generated transforms and IDs expected by build tooling.
- **Integration role:** Editable master feeding `ocr_normal.cur`.
- **Risks:** Duplicate transformed groups can introduce inconsistencies; accidental hotspot move breaks default pointer behavior.
- **Study notes:** Useful reference for cursor style language (white fill, black outline, soft shadow).

### `sources/gaming/wine/dlls/user32/resources/ocr_pen.cur`
- **Purpose:** Compiled pen/stylus cursor (`OCR_PEN`) in multiple sizes.
- **Important symbols/configuration:** 6-image cursor; hotspot values align with tip location from SVG (`x=0`, `y=43/32/21`).
- **Dependencies:** Generated from `ocr_pen.svg`; consumed by USER32 when pen cursor is requested.
- **Integration role:** Specialized system cursor for pen-like interaction modes.
- **Risks:** Tip hotspot is critical; if off, drawing/editing clicks land incorrectly.
- **Study notes:** Larger geometry and oblique orientation make per-size rasterization fidelity important.

### `sources/gaming/wine/dlls/user32/resources/ocr_pen.svg`
- **Purpose:** Vector source for pen cursor art and per-size variants.
- **Important symbols/configuration:**  
  - Hotspot rects anchored at left edge, different `y` per size.  
  - Complex pen body composed of many paths (`path7183`…`path7209`) with shadow/outline details.  
  - Scaled groups for 64/48/32 plus embedded PNG fallback images.
- **Dependencies:** Inkscape output and Wine ID parsing conventions.
- **Integration role:** Master file for generating `ocr_pen.cur`.
- **Risks:** Heavy transform nesting can complicate edits; path-level tweaks may misalign tip/hotspot.
- **Study notes:** Good example of detailed cursor artwork translated into multi-resolution assets.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdr2dim.cur`
- **Purpose:** Small monochrome directional cursor variant (name suggests 2D resize/drag indicator).
- **Important symbols/configuration:** Single 32x32 entry, 2-color style (`color count` byte indicates monochrome palette usage).
- **Dependencies:** Direct USER32 resource loading.
- **Integration role:** Auxiliary system cursor slot, likely for legacy directional sizing states.
- **Risks:** Semantics are name-driven; visual meaning should be validated in runtime UI.
- **Study notes:** Compact file; easy candidate for cross-check against Windows cursor IDs.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdreast.cur`
- **Purpose:** Monochrome east-pointing directional cursor.
- **Important symbols/configuration:** One 32x32, low-depth image; compact bitmap/mask data.
- **Dependencies:** USER32 cursor resource mapping.
- **Integration role:** Direction-specific cursor likely used in horizontal-resize contexts.
- **Risks:** If hotspot defaults are wrong in table, east-edge interactions feel offset.
- **Study notes:** Compare with west/horz assets for symmetry consistency.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrhorz.cur`
- **Purpose:** Monochrome horizontal resize cursor.
- **Important symbols/configuration:** Single 32x32 monochrome-style CUR entry.
- **Dependencies:** USER32 standard cursor dispatch.
- **Integration role:** Horizontal sizing indicator in classic UI controls.
- **Risks:** Pixel-level asymmetry can look blurry on scaling.
- **Study notes:** Pair with `ocr_rdrvert.cur` to verify directional parity.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrnorth.cur`
- **Purpose:** Monochrome north-pointing directional cursor.
- **Important symbols/configuration:** Single-image 32x32 low-depth format.
- **Dependencies:** USER32 cursor resource tables.
- **Integration role:** Directional state for north-edge operations.
- **Risks:** Legacy mono assets may not match modern themed cursors visually.
- **Study notes:** Validate with northeast/northwest variants for coherent family design.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrnortheast.cur`
- **Purpose:** Monochrome northeast directional cursor.
- **Important symbols/configuration:** One 32x32 entry with diagonal arrow bitmap/mask.
- **Dependencies:** USER32 resource loading.
- **Integration role:** Diagonal-resize/drag state cue.
- **Risks:** Diagonal aliases are sensitive to raster quality; easy to misread at small scale.
- **Study notes:** Check against southwest counterpart for mirror correctness.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrnorthwest.cur`
- **Purpose:** Monochrome northwest directional cursor.
- **Important symbols/configuration:** Single 32x32 low-depth CUR payload.
- **Dependencies:** USER32 cursor table integration.
- **Integration role:** Diagonal resize/edge state indicator.
- **Risks:** If mirrored incorrectly, UX direction cues invert.
- **Study notes:** Compare bitmaps with southeast to confirm opposite-direction consistency.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrsouth.cur`
- **Purpose:** Monochrome south-pointing directional cursor.
- **Important symbols/configuration:** Single 32x32 mono entry.
- **Dependencies:** USER32 resource loader.
- **Integration role:** South-edge interaction cursor.
- **Risks:** Legacy hotspot interpretation may vary across consumers.
- **Study notes:** Should visually complement `ocr_rdrnorth.cur`.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrsoutheast.cur`
- **Purpose:** Monochrome southeast directional cursor.
- **Important symbols/configuration:** Single 32x32 low-depth format entry.
- **Dependencies:** USER32 cursor resource mapping.
- **Integration role:** Diagonal (SE) resize/drag indicator.
- **Risks:** Diagonal assets can appear uneven under non-integer DPI scaling.
- **Study notes:** Cross-check with northwest variant for mirror fidelity.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrsouthwest.cur`
- **Purpose:** Monochrome southwest directional cursor.
- **Important symbols/configuration:** One 32x32 mono-style cursor record.
- **Dependencies:** USER32 resource consumption.
- **Integration role:** Diagonal (SW) directional UI feedback.
- **Risks:** Old-style masks may produce jagged edges in composited desktops.
- **Study notes:** Compare to northeast for pair consistency.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrvert.cur`
- **Purpose:** Monochrome vertical resize cursor.
- **Important symbols/configuration:** Single 32x32 monochrome record with up/down geometry.
- **Dependencies:** USER32 cursor resource dispatch.
- **Integration role:** Vertical size/edge interaction state.
- **Risks:** Poor hotspot or asymmetric glyph impacts precision perception.
- **Study notes:** Twin of `ocr_rdrhorz.cur` in directional family.

### `sources/gaming/wine/dlls/user32/resources/ocr_rdrwest.cur`
- **Purpose:** Monochrome west-pointing directional cursor.
- **Important symbols/configuration:** Single 32x32 low-depth cursor entry.
- **Dependencies:** USER32 cursor resource map.
- **Integration role:** West-edge directional indicator.
- **Risks:** Must mirror east counterpart accurately to avoid inconsistent UX cues.
- **Study notes:** Validate pair behavior with `ocr_rdreast.cur` in runtime tests.

### `sources/gaming/wine/dlls/user32/resources/ocr_size.cur`
- **Purpose:** Compiled all-direction size/move-style cursor (`OCR_SIZE`) in multi-resolution form.
- **Important symbols/configuration:** 6-image CUR; hotspots correspond to near-center points (`19,19`, `14,14`, `10,10` from SVG).
- **Dependencies:** Generated from `ocr_size.svg`; loaded through USER32 standard cursor APIs.
- **Integration role:** Used for general move/resize operations requiring omnidirectional cue.
- **Risks:** Center hotspot accuracy is essential; many subimages increase mismatch risk.
- **Study notes:** Contains both high-color and fallback-style entries, like other primary OCR cursors.

### `sources/gaming/wine/dlls/user32/resources/ocr_size.svg`
- **Purpose:** Authoring source for the all-direction size cursor across 64/48/32.
- **Important symbols/configuration:**  
  - `hotspot:*` rects at center-ish coordinates per size.  
  - Crossed-arrow vector shape with outline/shadow (`path9366` family) and scaled duplicates.  
  - Embedded `cursor:*‑1` PNG layers for monochrome/fallback generation.
- **Dependencies:** Inkscape metadata/transforms and Wine’s SVG ID parsing conventions.
- **Integration role:** Editable upstream asset that compiles into `ocr_size.cur`.
- **Risks:** Multiple scale groups can desynchronize if only one is edited; anti-aliasing differs by export path.
- **Study notes:** Representative template for multi-size cursor authoring pattern used across this directory.

