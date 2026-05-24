# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_74px.bmp

Source group: `group-018445-c5031ccde13a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_38px.bmp`
- **Purpose:** Raster sprite sheet for a 38px “blue navigation forward button” skin asset in Wine’s `aero.msstyles`.
- **Important symbols/config:** BMP signature `BM`; `BITMAPV5HEADER`-style DIB size `0x7C`; width `38`, height `152` (4 stacked 38px rows); `32bpp`; compression `BI_BITFIELDS` (`0x03`), with `BGRs` color-space marker.
- **Dependencies:** Consumed by msstyles/theme rendering code that expects fixed bitmap format and row ordering.
- **Integration role:** Runtime-ready bitmap variant paired with same-name SVG, likely used directly by the style resource pipeline/loader.
- **Risks:** Any mismatch vs SVG (dimensions/state order/colors/alpha) can cause wrong visual state rendering; binary edits are error-prone.
- **Study notes:** Height = `4 * width` strongly indicates 4 visual states in one vertical strip.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_38px.svg`
- **Purpose:** Vector source for the 38px forward button state strip.
- **Important symbols/config:** `id="bitmap:38-32"`, `width="38" height="152"`, `viewBox="0 0 10.054 40.217"`, mirrored group `transform="matrix(-1 0 0 1 9.5251 0)"`.
- **Dependencies:** SVG renderer/tooling used by project asset flow; paired `.bmp` for final raster consumption.
- **Integration role:** Defines four stacked arrow paths (disabled/normal/pressed/disabled-like): fills `#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`.
- **Risks:** Editing path geometry or transform without preserving row offsets/state order breaks state mapping.
- **Study notes:** Repeated path with Y offsets encodes state machine visually instead of separate files.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_45px.bmp`
- **Purpose:** 45px raster sprite sheet for the same forward button family.
- **Important symbols/config:** BMP + `0x7C` DIB; width `45`, height `180` (4 stacked states), `32bpp`, `BI_BITFIELDS`, `BGRs`.
- **Dependencies:** Same msstyles bitmap expectations as other sizes.
- **Integration role:** DPI/size variant for UI scaling tiers.
- **Risks:** Cross-size inconsistency (state order/color drift) can cause inconsistent hover/pressed behavior across DPIs.
- **Study notes:** Structure mirrors 38px file, indicating standardized asset template.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_45px.svg`
- **Purpose:** Vector definition for 45px forward button strip.
- **Important symbols/config:** `id="bitmap:45-32"`, `width="45" height="180"`, `viewBox="0 0 11.906 47.625"`, mirrored group `matrix(-1 0 0 1 11.642 0)`.
- **Dependencies:** SVG-to-bitmap generation or direct source control artifact.
- **Integration role:** Four vertically offset arrow paths using same state colors as 38px.
- **Risks:** Minor coordinate changes can anti-alias differently after rasterization, causing visual mismatch vs neighboring sizes.
- **Study notes:** Geometry scales proportionally from 38px asset with preserved state semantics.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_60px.bmp`
- **Purpose:** 60px raster state strip for forward navigation button.
- **Important symbols/config:** Width `60`, height `240` (=4 states), `32bpp`, `BI_BITFIELDS`, `BGRs` profile marker, BMP v5-style header length.
- **Dependencies:** msstyles image loader contract (bit depth/compression/layout).
- **Integration role:** Larger-size raster used for higher scaling buckets.
- **Risks:** If alpha edges differ from SVG intent, large-size artifacts become more noticeable.
- **Study notes:** Continues same 4-row sprite convention; strongly template-driven.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_60px.svg`
- **Purpose:** Vector source for the 60px forward button strip.
- **Important symbols/config:** `id="bitmap:60-32"`, `width="60" height="240"`, `viewBox="0 0 15.875 63.5"`, mirrored group `matrix(-1 0 0 1 16.139 0)`.
- **Dependencies:** Asset conversion/render pipeline and paired BMP output.
- **Integration role:** Four stacked arrow states, colors preserved (`#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`).
- **Risks:** Wrong transform origin would flip/shift all states simultaneously.
- **Study notes:** Path shape is a scaled-up analog of smaller assets, preserving brand/state consistency.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_74px.bmp`
- **Purpose:** 74px raster sprite sheet for forward button.
- **Important symbols/config:** Width `74`, height `296` (=4 states), `32bpp`, `BI_BITFIELDS`, `BGRs`, BMP header pattern consistent with other sizes.
- **Dependencies:** Same binary format assumptions as other `.bmp` assets.
- **Integration role:** Largest variant in this set for high-DPI or large UI surfaces.
- **Risks:** Larger texture increases visibility of any row misalignment or alpha halo issues.
- **Study notes:** File size/structure expands predictably with dimensions and same 4-state vertical packing.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_74px.svg`
- **Purpose:** Vector source for 74px forward button states.
- **Important symbols/config:** `id="bitmap:74-32"`, `width="74" height="296"`, `viewBox="0 0 19.579 78.317"`.
- **Dependencies:** Same pairing with BMP and style resource consumption.
- **Integration role:** Four state arrows, but structure differs: first gray state path is outside the mirrored `<g>`, remaining three states are inside `matrix(-1 0 0 1 19.844 0)`.
- **Risks:** This structural asymmetry is a maintenance hazard; future edits may accidentally desync first-state orientation/position from other states.
- **Study notes:** Unlike 38/45/60 SVGs (all four paths in one mirrored group), this file needs extra care during refactors due to split grouping.

