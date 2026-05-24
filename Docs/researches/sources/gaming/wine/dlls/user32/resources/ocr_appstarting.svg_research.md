# Research: sources/gaming/wine/dlls/user32/resources/ocr_appstarting.svg

Source group: `group-019547-ad57bee66013`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/resources/obm_btncorners.bmp`
- **Purpose:** 1-bit 14x14 legacy UI bitmap for button-corner rendering.
- **Symbols/config:** Windows 3.x BMP, monochrome (`14x14x1`).
- **Dependencies:** Loaded by user32 resource tables (OBM-style stock bitmaps).
- **Integration role:** Pixel-level primitive likely reused by classic non-themed controls.
- **Risks:** 1bpp edge artifacts on scaling/theme blending; hard to edit safely as binary.
- **Study notes:** Compare with sibling `obm_btsize.bmp`/`obm_size.bmp` to map usage.

### `sources/gaming/wine/dlls/user32/resources/obm_btsize.bmp`
- **Purpose:** 1-bit 15x15 stock “button size” glyph asset.
- **Symbols/config:** Windows 3.x BMP (`15x15x1`).
- **Dependencies:** user32 stock bitmap lookup.
- **Integration role:** Likely used for sizing affordances in old control chrome.
- **Risks:** Off-by-one visual mismatch vs 14x14/13x13 neighbors.
- **Study notes:** Track callsites requesting size-related OBM IDs.

### `sources/gaming/wine/dlls/user32/resources/obm_check.bmp`
- **Purpose:** Monochrome check-mark bitmap primitive.
- **Symbols/config:** Windows 3.x BMP (`14x14x1`).
- **Dependencies:** user32/menu/button drawing paths.
- **Integration role:** Classic check state rendering in low-color paths.
- **Risks:** Aliasing at non-integer scaling; possible inconsistency with `obm_checkboxes.bmp`.
- **Study notes:** Validate checkmark shape parity against checkbox strip resource.

### `sources/gaming/wine/dlls/user32/resources/obm_checkboxes.bmp`
- **Purpose:** Composite 1-bit checkbox strip/sheet (multiple states packed).
- **Symbols/config:** Windows 3.x BMP (`56x39x1`), notably larger than other OBMs.
- **Dependencies:** Frame extraction logic in control draw code.
- **Integration role:** Central sprite source for checkbox states in classic mode.
- **Risks:** Wrong frame slicing if dimensions/stride assumptions drift.
- **Study notes:** Reverse-map frame grid (likely multi-state/multi-style) before edits.

### `sources/gaming/wine/dlls/user32/resources/obm_close.bmp`
- **Purpose:** 4bpp stock close-button glyph sheet.
- **Symbols/config:** Windows 3.x BMP (`36x18x4`).
- **Dependencies:** Caption/control-box rendering in old visual style.
- **Integration role:** “Newer” color-depth counterpart to `obm_old_close.bmp`.
- **Risks:** Palette/index differences can break intended highlight/shadow contrast.
- **Study notes:** Diff with `obm_old_close.bmp` to understand compatibility targets.

### `sources/gaming/wine/dlls/user32/resources/obm_combo.bmp`
- **Purpose:** Tiny monochrome combo-box arrow marker.
- **Symbols/config:** Windows 3.x BMP (`7x9x1`).
- **Dependencies:** Combo control classic draw path.
- **Integration role:** Minimal arrow glyph for compact non-themed controls.
- **Risks:** Easily blurred or misaligned at DPI scaling.
- **Study notes:** Verify hotspot/padding assumptions in combo button painting.

### `sources/gaming/wine/dlls/user32/resources/obm_dnarrow.bmp`
- **Purpose:** Down-arrow bitmap, normal state.
- **Symbols/config:** Windows 3.x BMP (`17x17x4`).
- **Dependencies:** Scroll/spin/menu arrow rendering.
- **Integration role:** Baseline arrow sprite in classic color controls.
- **Risks:** State mismatch with `dnarrowd`/`dnarrowi` causes inconsistent UX.
- **Study notes:** Treat with its state variants as one set.

### `sources/gaming/wine/dlls/user32/resources/obm_dnarrowd.bmp`
- **Purpose:** Down-arrow state variant (likely disabled/depressed).
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Control state machine selecting variant resources.
- **Integration role:** Accessibility/feedback state for arrow controls.
- **Risks:** Naming-driven semantics are easy to misread; confirm in code.
- **Study notes:** Check exact mapping of suffix `d` in user32 drawing logic.

### `sources/gaming/wine/dlls/user32/resources/obm_dnarrowi.bmp`
- **Purpose:** Alternate down-arrow state (likely inactive/inverted/hover-era variant).
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Same state dispatch as other down-arrow assets.
- **Integration role:** Completes down-arrow state triad.
- **Risks:** Ambiguous suffix `i`; accidental swap with `d` is common.
- **Study notes:** Validate visually against runtime states before changing.

### `sources/gaming/wine/dlls/user32/resources/obm_lfarrow.bmp`
- **Purpose:** Left-arrow normal state asset.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Scrollbar/spinner/menu draw paths.
- **Integration role:** Horizontal navigation affordance in classic controls.
- **Risks:** Directional asymmetry with right-arrow set.
- **Study notes:** Keep geometry symmetric with `obm_rgarrow.bmp`.

### `sources/gaming/wine/dlls/user32/resources/obm_lfarrowd.bmp`
- **Purpose:** Left-arrow state variant (`d`).
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** State-based resource selection.
- **Integration role:** Disabled/depressed visual feedback.
- **Risks:** Contrast loss in low-contrast themes.
- **Study notes:** Compare with `rgarrowd` for consistency.

### `sources/gaming/wine/dlls/user32/resources/obm_lfarrowi.bmp`
- **Purpose:** Left-arrow state variant (`i`).
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Same as l/r/u/d arrow variant family.
- **Integration role:** Additional state rendering path.
- **Risks:** Unknown semantic of `i` without callsite confirmation.
- **Study notes:** Document semantic once traced in code to avoid future drift.

### `sources/gaming/wine/dlls/user32/resources/obm_mnarrow.bmp`
- **Purpose:** Small monochrome arrow glyph (`mnarrow`).
- **Symbols/config:** BMP (`7x11x1`).
- **Dependencies:** Legacy/menu miniature arrow usage.
- **Integration role:** Compact fallback arrow where 17x17 is too large.
- **Risks:** Hard-coded offsets may assume this exact size.
- **Study notes:** Search for size-specific blits using this resource ID.

### `sources/gaming/wine/dlls/user32/resources/obm_old_close.bmp`
- **Purpose:** Legacy close-button bitmap set.
- **Symbols/config:** BMP (`36x18x4`), same geometry as `obm_close.bmp`.
- **Dependencies:** Compatibility paths emulating older Windows visuals.
- **Integration role:** Preserves older look while modern variant coexists.
- **Risks:** Divergence from `obm_close.bmp` can cause style inconsistency by mode.
- **Study notes:** Keep both old/new variants intentionally distinct but aligned in semantics.

### `sources/gaming/wine/dlls/user32/resources/obm_old_dnarrow.bmp`
- **Purpose:** Legacy down-arrow glyph.
- **Symbols/config:** BMP (`15x15x1`).
- **Dependencies:** Old-style monochrome drawing paths.
- **Integration role:** Fallback/compatibility for historical UI appearance.
- **Risks:** Mixed use with 4bpp set creates visual jumps.
- **Study notes:** Audit where old/new selection occurs (theme/classic/version mode).

### `sources/gaming/wine/dlls/user32/resources/obm_old_lfarrow.bmp`
- **Purpose:** Legacy left-arrow glyph.
- **Symbols/config:** BMP (`15x15x1`).
- **Dependencies:** Monochrome compatibility rendering.
- **Integration role:** Part of old directional arrow family.
- **Risks:** Directional families must stay matched in stroke weight/padding.
- **Study notes:** Validate alongside old right/up/down assets.

### `sources/gaming/wine/dlls/user32/resources/obm_old_reduce.bmp`
- **Purpose:** Legacy “reduce/minimize” control glyph.
- **Symbols/config:** BMP (`25x19x1`).
- **Dependencies:** Caption button rendering in old mode.
- **Integration role:** Historical caption icon set.
- **Risks:** Confusion with zoom/restore symbols if edited blindly.
- **Study notes:** Keep semantic pairing with `old_restore` and `old_zoom`.

### `sources/gaming/wine/dlls/user32/resources/obm_old_restore.bmp`
- **Purpose:** Legacy restore glyph.
- **Symbols/config:** BMP (`25x19x1`).
- **Dependencies:** Old caption control rendering.
- **Integration role:** Restore counterpart for minimized/maximized transitions.
- **Risks:** Symbol readability at 1bpp is fragile.
- **Study notes:** Test against both active/inactive titlebar states.

### `sources/gaming/wine/dlls/user32/resources/obm_old_rgarrow.bmp`
- **Purpose:** Legacy right-arrow glyph.
- **Symbols/config:** BMP (`15x15x1`).
- **Dependencies:** Monochrome compatibility drawing.
- **Integration role:** Right-arrow member of old family.
- **Risks:** Must remain mirror-consistent with old left-arrow.
- **Study notes:** Verify pair symmetry with pixel-diff tooling.

### `sources/gaming/wine/dlls/user32/resources/obm_old_uparrow.bmp`
- **Purpose:** Legacy up-arrow glyph.
- **Symbols/config:** BMP (`15x15x1`).
- **Dependencies:** Old scrolling/menu arrows.
- **Integration role:** Up-direction in old arrow set.
- **Risks:** Perceptual mismatch with old down-arrow if stroke width differs.
- **Study notes:** Validate all four old arrows as a unit.

### `sources/gaming/wine/dlls/user32/resources/obm_old_zoom.bmp`
- **Purpose:** Legacy maximize/zoom glyph.
- **Symbols/config:** BMP (`25x19x1`).
- **Dependencies:** Old caption button assets.
- **Integration role:** Completes old caption-state icon triad.
- **Risks:** Semantic confusion with restore icon.
- **Study notes:** Ensure state transitions map correctly in caption logic.

### `sources/gaming/wine/dlls/user32/resources/obm_reduce.bmp`
- **Purpose:** 4bpp reduce/minimize glyph.
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** Modernized classic caption button rendering.
- **Integration role:** Newer color-depth minimize icon.
- **Risks:** Must visually align with `zoom/restore` family.
- **Study notes:** Compare with `obm_reduced.bmp` for state mapping.

### `sources/gaming/wine/dlls/user32/resources/obm_reduced.bmp`
- **Purpose:** Reduced-state variant for minimize/control button.
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** State-aware caption/control drawing.
- **Integration role:** Disabled/inactive/depressed-style counterpart.
- **Risks:** Suffix semantics unclear without callsite trace.
- **Study notes:** Confirm exact state usage before redesign.

### `sources/gaming/wine/dlls/user32/resources/obm_restore.bmp`
- **Purpose:** 4bpp restore glyph.
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** Caption button state rendering.
- **Integration role:** Restore action icon in newer set.
- **Risks:** Pixel overlap/outline errors are easy at small sizes.
- **Study notes:** Keep geometry coherent with `zoom.bmp`.

### `sources/gaming/wine/dlls/user32/resources/obm_restored.bmp`
- **Purpose:** Restore-state variant (`restored`) for caption controls.
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** Same state dispatch as `restore`.
- **Integration role:** Secondary visual state in restore flow.
- **Risks:** Misassignment can invert active/inactive meaning.
- **Study notes:** Validate in runtime caption button state transitions.

### `sources/gaming/wine/dlls/user32/resources/obm_rgarrow.bmp`
- **Purpose:** Right-arrow normal state.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Scroll/spin/menu draw logic.
- **Integration role:** Right-direction counterpart to left-arrow.
- **Risks:** Mirror mismatch with `lfarrow`.
- **Study notes:** Test pair on all states and themes.

### `sources/gaming/wine/dlls/user32/resources/obm_rgarrowd.bmp`
- **Purpose:** Right-arrow `d` state variant.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** State-driven glyph selection.
- **Integration role:** Non-normal right-arrow state.
- **Risks:** Low contrast for disabled-like states.
- **Study notes:** Cross-check with `lfarrowd` and vertical `*d` resources.

### `sources/gaming/wine/dlls/user32/resources/obm_rgarrowi.bmp`
- **Purpose:** Right-arrow `i` state variant.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Same variant dispatch table.
- **Integration role:** Additional state feedback path.
- **Risks:** Ambiguous semantics if undocumented.
- **Study notes:** Add internal note once mapped to concrete state meaning.

### `sources/gaming/wine/dlls/user32/resources/obm_size.bmp`
- **Purpose:** Small monochrome sizing glyph.
- **Symbols/config:** BMP (`13x13x1`).
- **Dependencies:** Window edge/corner sizing cues in classic drawing.
- **Integration role:** Legacy compact resize indicator.
- **Risks:** Tiny size can become unreadable under scaling.
- **Study notes:** Compare against `obm_btsize.bmp` for function split.

### `sources/gaming/wine/dlls/user32/resources/obm_trtype.bmp`
- **Purpose:** 4bpp tiny control-type/state glyph (`trtype` naming unclear).
- **Symbols/config:** BMP (`14x14x4`).
- **Dependencies:** Specific control rendering path in user32 resources.
- **Integration role:** Specialized icon-like primitive in stock set.
- **Risks:** Semantics unclear from name alone; high risk of wrong edits.
- **Study notes:** Must trace resource ID references before modification.

### `sources/gaming/wine/dlls/user32/resources/obm_uparrow.bmp`
- **Purpose:** Up-arrow normal state.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Scroll/spin/menu rendering.
- **Integration role:** Vertical arrow family (newer color set).
- **Risks:** Alignment inconsistency with down-arrow on paired controls.
- **Study notes:** Validate visual centering against `dnarrow.bmp`.

### `sources/gaming/wine/dlls/user32/resources/obm_uparrowd.bmp`
- **Purpose:** Up-arrow `d` variant.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Control state logic.
- **Integration role:** Non-normal up-arrow state rendering.
- **Risks:** State legibility in low-color fallback.
- **Study notes:** Keep tonal ramps consistent with other `*d` variants.

### `sources/gaming/wine/dlls/user32/resources/obm_uparrowi.bmp`
- **Purpose:** Up-arrow `i` variant.
- **Symbols/config:** BMP (`17x17x4`).
- **Dependencies:** Variant dispatch.
- **Integration role:** Completes up-arrow state set.
- **Risks:** Wrong mapping can subtly break interaction feedback.
- **Study notes:** Runtime capture recommended to map `i` to exact UI state.

### `sources/gaming/wine/dlls/user32/resources/obm_zoom.bmp`
- **Purpose:** 4bpp maximize/zoom glyph.
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** Caption button rendering.
- **Integration role:** Maximize action icon in modern classic set.
- **Risks:** Must remain visually distinct from restore at tiny size.
- **Study notes:** Pair-test with `zoomd.bmp` and restore pair.

### `sources/gaming/wine/dlls/user32/resources/obm_zoomd.bmp`
- **Purpose:** Zoom state variant (`d`).
- **Symbols/config:** BMP (`16x14x4`).
- **Dependencies:** State-aware caption drawing.
- **Integration role:** Non-normal maximize icon state.
- **Risks:** Incorrect contrast can hide affordance.
- **Study notes:** Validate active/inactive/pressed rendering matrix.

### `sources/gaming/wine/dlls/user32/resources/ocr_appstarting.cur`
- **Purpose:** Compiled cursor resource for “app starting” pointer.
- **Symbols/config:** `.cur` with 6 images: 64/48/32 at 32bpp-like entries plus 64/48/32 bitmap fallbacks; all hotspots `(0,0)`.
- **Dependencies:** Windows cursor loader, user32 OCR resource mapping.
- **Integration role:** Runtime cursor served directly when OCR_APPSTARTING requested.
- **Risks:** Drift from source SVG (hotspot/shape mismatch), fallback entries can diverge from PNG-like entries.
- **Study notes:** Keep `.cur` regenerated from `ocr_appstarting.svg` to maintain deterministic variants.

### `sources/gaming/wine/dlls/user32/resources/ocr_appstarting.svg`
- **Purpose:** Authoring source for `ocr_appstarting.cur`.
- **Symbols/config:** Key IDs: `hotspot:64/48/32`, `cursor:64-32`, `cursor:48-32`, `cursor:32-32`; includes vector art plus embedded raster `cursor:*‑1` images.
- **Dependencies:** Inkscape/export tooling and project cursor-generation scripts.
- **Integration role:** Single editable source for multi-size cursor output.
- **Risks:** Mixed vector + embedded PNG can cause stale exports; accidental hotspot ID edits break generated `.cur`.
- **Study notes:** Preserve ID naming contract exactly; verify hotspots after export.

### `sources/gaming/wine/dlls/user32/resources/ocr_cross.cur`
- **Purpose:** Compiled crosshair cursor resource.
- **Symbols/config:** 6 entries; hotspots: `64:(30,30)`, `48:(22,23)`, `32:(15,15)` plus fallback duplicates.
- **Dependencies:** OCR_CROSS mapping in user32.
- **Integration role:** Precision crosshair for selection/drawing contexts.
- **Risks:** Hotspot off-by-one yields immediately visible aiming errors.
- **Study notes:** Cross-check hotspot values with SVG hotspot rects before committing changes.

### `sources/gaming/wine/dlls/user32/resources/ocr_cross.svg`
- **Purpose:** Editable source for crosshair cursor.
- **Symbols/config:** Defines hotspot rects at `(30,30)`, `(22,23)`, `(15,15)` and cursor bounding rect IDs; contains vector cross + embedded PNG variants.
- **Dependencies:** Inkscape/export pipeline.
- **Integration role:** Drives generated multi-resolution `.cur`.
- **Risks:** Inconsistent hotspot between vector and embedded outputs.
- **Study notes:** Favor single-source generation and avoid manual `.cur` patching.

### `sources/gaming/wine/dlls/user32/resources/ocr_hand.cur`
- **Purpose:** Compiled hand-pointer cursor.
- **Symbols/config:** 6 entries; hotspots `64:(15,0)`, `48:(11,0)`, `32:(7,0)` plus fallback duplicates.
- **Dependencies:** OCR_HAND binding in user32.
- **Integration role:** Hyperlink/action hand cursor at multiple sizes/fallback formats.
- **Risks:** Hotspot or silhouette drift causes click-point mismatch.
- **Study notes:** Verify tip-of-finger alignment after any redraw.

### `sources/gaming/wine/dlls/user32/resources/ocr_hand.svg`
- **Purpose:** Hand cursor authoring source.
- **Symbols/config:** Hotspot IDs at x offsets `15/11/7`, y `0`; includes layered vector hand and embedded PNG cursor strips.
- **Dependencies:** Inkscape + cursor export tooling.
- **Integration role:** Canonical editable source for `ocr_hand.cur`.
- **Risks:** Complex path stack increases chance of accidental style/regression edits.
- **Study notes:** Lock hotspot rect IDs; regression-test 64/48/32 outputs side-by-side.

### `sources/gaming/wine/dlls/user32/resources/ocr_help.cur`
- **Purpose:** Compiled help cursor (arrow + question bubble style).
- **Symbols/config:** 6 entries, all hotspots `(0,0)` with PNG-like + bitmap fallback triples.
- **Dependencies:** OCR_HELP lookup in user32.
- **Integration role:** Standard help-select cursor delivery.
- **Risks:** Mixed-entry inconsistency (primary vs fallback) and stale export risk.
- **Study notes:** Treat as generated artifact from SVG, not hand-edited binary.

### `sources/gaming/wine/dlls/user32/resources/ocr_help.svg`
- **Purpose:** Editable source for help cursor.
- **Symbols/config:** Hotspot IDs all at origin; combines reused arrow motif and help symbol vector groups, plus embedded PNG `cursor:*‑1` images.
- **Dependencies:** Inkscape and cursor generation workflow.
- **Integration role:** Upstream design source feeding `ocr_help.cur`.
- **Risks:** Multiple grouped transforms make small edits error-prone; hotspot ID changes break integration.
- **Study notes:** When modifying visuals, re-export all sizes and verify hotspot invariants and fallback parity.

---

### Cross-file study summary
- **Pattern:** `obm_*` files are mostly Windows 3.x BMP stock UI glyph resources (mix of `1bpp` legacy and `4bpp` newer sets, with `old_*` compatibility variants and state suffixes like `d/i`).
- **Cursor pipeline:** `ocr_*.svg` are authoring sources using strict ID conventions; `ocr_*.cur` pack six entries (3 primary + 3 fallback) with explicit per-size hotspots.
- **Main integration risks:** binary hand edits, hotspot drift, state-variant mislabeling, and old/new resource divergence across classic/themed/fallback paths.

