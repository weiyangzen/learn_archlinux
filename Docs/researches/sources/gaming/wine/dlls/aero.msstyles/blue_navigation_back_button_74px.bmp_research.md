# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_74px.bmp

Source group: `group-018442-9a165f5c804d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_38px.bmp`
- **Purpose:** Raster sprite sheet for Aero-style “navigation back” button at 38px size.
- **Important symbols/config:** BMP header indicates `38x152`, 32-bit (`bitcount=32`) with `BI_BITFIELDS`-style metadata; vertical strip implies **4 stacked states** (`152 = 4 * 38`).
- **Dependencies:** Consumed by Wine `aero.msstyles` resource loading; expected to match the paired SVG geometry/colors.
- **Integration role:** Runtime bitmap used by themed controls where this exact size/state strip is requested.
- **Risks:** Binary asset drift (hard to review diffs), alpha/channel mistakes, and desync with `.svg`.
- **Study notes:** Treat as generated/authoritative output from SVG pipeline; validate dimensions/state ordering after edits.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_38px.svg`
- **Purpose:** Source vector definition for the 38px back-button state strip.
- **Important symbols/config:** `id="bitmap:38-32"`, `width="38" height="152"`, `viewBox="0 0 10.054 40.217"`. Four repeated arrow paths at Y offsets with fills: `#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies:** SVG-to-BMP generation workflow for `aero.msstyles`; SVG namespace/metadata is standard.
- **Integration role:** Editable master for shape, spacing, and per-state color before rasterization.
- **Risks:** Changing one path but not all states, offset mistakes causing state misalignment, color regressions.
- **Study notes:** First/last gray likely disabled/normal edge states; middle blues likely hover/active variants.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_45px.bmp`
- **Purpose:** 45px raster sprite sheet for the same back-button control.
- **Important symbols/config:** Header shows `45x180`, 32-bit BMP; `180 = 4 * 45` confirms four stacked states.
- **Dependencies:** Theme resource consumer expects fixed pixel dimensions/state order.
- **Integration role:** Size-specific fallback/selection for UI elements requiring 45px assets.
- **Risks:** Inconsistent antialiasing or colors versus SVG/other sizes; hard-to-audit binary changes.
- **Study notes:** Keep state sequencing identical to 38px/60px/74px to avoid runtime state mismatch.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_45px.svg`
- **Purpose:** Vector source for 45px back-button sprite states.
- **Important symbols/config:** `id="bitmap:45-32"`, `width="45" height="180"`, four path instances with same color sequence as other sizes.
- **Dependencies:** Raster export process; shared visual language across Aero size variants.
- **Integration role:** Defines scalable geometry tuned for this size (not just scaled bitmap copy).
- **Risks:** Geometric inconsistency with neighboring sizes can cause perceptual mismatch in mixed-DPI UI.
- **Study notes:** Path coordinates are proportionally scaled from smaller asset; verify stroke-free fills preserve crisp edges.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_60px.bmp`
- **Purpose:** 60px raster sprite strip for back-button states.
- **Important symbols/config:** BMP appears `60x240`, 32-bit; four equal slices (`240 = 4 * 60`).
- **Dependencies:** Loaded by msstyles theming path that selects this size bucket.
- **Integration role:** Medium-large icon variant for larger controls/scales.
- **Risks:** Alpha fringes become more visible at larger sizes; any export gamma differences stand out.
- **Study notes:** Cross-check against SVG for exact per-state color mapping and vertical slice boundaries.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_60px.svg`
- **Purpose:** Vector master for 60px back-button state sheet.
- **Important symbols/config:** `id="bitmap:60-32"`, `width="60" height="240"`, four arrows with same state colors (`gray/blue/blue/gray`) and enlarged geometry.
- **Dependencies:** Export/render tooling + theme packaging conventions.
- **Integration role:** Ensures clean large-size rendering while preserving Aero interaction-state semantics.
- **Risks:** Minor coordinate edits can shift centering across states; perceived jitter when state changes.
- **Study notes:** Keep exact horizontal alignment of all four paths to avoid “icon jump” between states.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_74px.bmp`
- **Purpose:** Largest listed raster sprite sheet (74px) for back-button states.
- **Important symbols/config:** Header indicates `74x296`, 32-bit BMP; `296 = 4 * 74` confirms four stacked states.
- **Dependencies:** Theme engine bitmap loader; must remain synchronized with `74px.svg`.
- **Integration role:** High-size asset for large UI scale factors/control templates.
- **Risks:** File is large binary blob; accidental corruption or partial regeneration is difficult to detect in review.
- **Study notes:** Validate that each 74px tile aligns to exact 74-row boundaries and color states match smaller variants.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_74px.svg`
- **Purpose:** Vector source for 74px back-button strip.
- **Important symbols/config:** `id="bitmap:74-32"`, `width="74" height="296"`. Four state paths; first gray path is outside `<g>`, remaining three inside `<g>` (still equivalent rendering intent). Color sequence preserved.
- **Dependencies:** Same SVG export pipeline; parser must handle minor structure difference (path outside group).
- **Integration role:** Source-of-truth for largest button geometry and per-state styling.
- **Risks:** Structural inconsistency (one path outside group) may confuse automated post-processing scripts if they assume grouped uniformity.
- **Study notes:** Normalize structure (optional) if tooling expects homogeneous grouping; keep coordinates/state offsets unchanged.

