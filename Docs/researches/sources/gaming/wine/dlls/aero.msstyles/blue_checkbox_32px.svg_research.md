# Research: sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_32px.svg

Source group: `group-018432-c22fa9d16428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_26px.bmp`
- **Purpose:** Pre-rendered bitmap sprite sheet for Aero “blue” checkbox visuals at 26px tile size.
- **Important symbols/configuration:** BMP signature `BM`; DIB header appears to be V4-style (`124`-byte info header), `26x520`, `24bpp` (`0x18`), with `BGRs` color-space marker; height implies a vertical strip of ~20 states (`520 / 26`).
- **Dependencies:** Paired with `blue_checkbox_26px.svg` as raster counterpart; consumed by msstyles/theme resource loading rather than code symbols.
- **Integration role:** Runtime-ready asset for checkbox state rendering where raster resources are used/expected.
- **Risks:** Binary-only diffs are opaque; easy SVG/BMP drift; no alpha channel in 24bpp BMP means edge quality depends on baked background/antialiasing.
- **Study notes:** Treat as generated artifact; verify visual/state order against the SVG before edits.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_26px.svg`
- **Purpose:** Source vector sprite sheet defining multiple checkbox states for 26px layout.
- **Important symbols/configuration:** `id="bitmap:26-24"`, `viewBox="0 0 26 520"`; repeated border `rect`s in gray/blue (`#aeaeae`, `#3096fa`, `#2979ff`); glyph paths for checkmarks, indeterminate bars, and X-marks; heavy use of grouped transforms for state rows.
- **Dependencies:** Upstream design source for the matching BMP; depends on SVG renderer fidelity for export consistency.
- **Integration role:** Canonical editable theme asset for this size tier in `aero.msstyles`.
- **Risks:** State ordering is positional, so reordering rows can silently map wrong UI states; transform-heavy geometry can cause subpixel drift.
- **Study notes:** Row pitch is 26px; appears structured as repeated state families (unchecked/check/indeterminate/alternate check/X).

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_32px.bmp`
- **Purpose:** Pre-rendered 32px checkbox sprite sheet.
- **Important symbols/configuration:** BMP with `32x640`, `24bpp`, `BGRs`; vertical packing again suggests ~20 frames (`640 / 32`).
- **Dependencies:** Raster pair of `blue_checkbox_32px.svg`.
- **Integration role:** 32px size bucket for themed checkbox rendering (likely DPI/size variant).
- **Risks:** Same binary-maintenance issues; large opaque blobs hinder review and merge conflict resolution.
- **Study notes:** Keep state sequence aligned with the SVG and other size variants (26/40) to avoid cross-size behavior mismatch.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_32px.svg`
- **Purpose:** Vector definition of 32px checkbox state strip.
- **Important symbols/configuration:** `id="bitmap:32-24"`, `viewBox="0 0 32 640"`; 20 border rectangles at 32px pitch; check glyphs, indeterminate bars, and X glyphs repeated with color variants.
- **Dependencies:** Source for the 32px BMP export; stylistically coupled to other `blue_checkbox_*px.svg` files.
- **Integration role:** Editable master for this size in the Aero blue theme.
- **Risks:** Manual coordinate edits can break alignment between border and glyph layers; duplicated path blocks increase copy/paste error risk.
- **Study notes:** Compared with 26px/40px, this file is the clearest reference for intended per-row icon families.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_40px.bmp`
- **Purpose:** Pre-rendered 40px checkbox sprite strip for largest variant in this group.
- **Important symbols/configuration:** BMP `40x800`, `24bpp`, `BGRs`; ~20 vertically stacked states (`800 / 40`).
- **Dependencies:** Raster output corresponding to `blue_checkbox_40px.svg`.
- **Integration role:** High-size asset variant for theme rendering consistency across control sizes/scales.
- **Risks:** Very large binary payload amplifies repository noise and makes targeted review difficult; easy to desync from SVG master.
- **Study notes:** If regenerating, validate all three sizes together to keep stroke weight and color behavior coherent.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_40px.svg`
- **Purpose:** Vector source for 40px checkbox states.
- **Important symbols/configuration:** `id="bitmap:40-24"`, `viewBox="0 0 40 800"`; many transformed groups, repeated state rectangles, checkmarks (black/blue/gray), indeterminate bars, and X glyphs; same palette as smaller sizes.
- **Dependencies:** Drives/should match `blue_checkbox_40px.bmp`; structurally aligned with 26px/32px variants.
- **Integration role:** Largest editable template in this checkbox family; likely baseline for high-DPI appearance tuning.
- **Risks:** Most complex file in set; transform stacking and duplicated primitives raise maintenance error probability; positional state mapping is fragile.
- **Study notes:** This file appears to contain more redundant geometry than 26/32 versions; cleanup/refactor would improve maintainability but must preserve exact row order and pixel output.

