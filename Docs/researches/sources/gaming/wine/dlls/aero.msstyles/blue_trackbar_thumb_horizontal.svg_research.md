# Research: sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_horizontal.svg

Source group: `group-018460-9cf4e35abf77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_33px.bmp`
- **Purpose:** Raster sprite sheet for the blue Aero vertical trackbar thumb (down-oriented), 33px variant.
- **Important symbols/config:** BMP (`BM`) with extended DIB header (`0x7C`), appears 32-bit + bitfields (`BI_BITFIELDS`) with `BGRs` color-space tag.
- **Dependencies:** Paired with `blue_trackbar_thumb_down_33px.svg`; consumed by Wine’s `aero.msstyles` theme assets.
- **Integration role:** Runtime bitmap used by theming code; likely one frame strip containing multiple visual states.
- **Risks:** Binary-only edits are brittle; easy to desync from SVG source; hardcoded dimensions/colors.
- **Study notes:** Treat BMP as generated artifact; validate against the SVG’s size/state layout before modifying.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_33px.svg`
- **Purpose:** Vector source defining the 33px down-thumb sprite strip.
- **Important symbols/config:** `id="bitmap:33-32"`, `width="33" height="285"`, `viewBox="0 0 8.7312 75.406"`; 5 stacked thumb shapes via top-level paths + grouped paths; palette uses `#fff`, `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies:** Converted/rasterized into the matching BMP; relies on SVG namespace/metadata only for format compliance.
- **Integration role:** Canonical editable design for trackbar thumb states.
- **Risks:** Fractional coordinates/stroke widths can shift raster edges between renderers.
- **Study notes:** State ordering appears encoded by vertical position; preserve order and total canvas height.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_44px.bmp`
- **Purpose:** Raster sprite sheet for blue Aero down-thumb, 44px variant.
- **Important symbols/config:** BMP with extended DIB header and 32-bit pixel format; likely generated.
- **Dependencies:** Paired with `blue_trackbar_thumb_down_44px.svg`.
- **Integration role:** Size-specific runtime texture for themed trackbars.
- **Risks:** Any manual byte edits risk corruption; mismatch with SVG breaks consistency across sizes.
- **Study notes:** Keep this synchronized with the 44px SVG and the 33px family styling.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_down_44px.svg`
- **Purpose:** Vector definition for 44px down-thumb states.
- **Important symbols/config:** `id="bitmap:44-32"`, `width="44" height="380"`, `viewBox="0 0 11.642 100.54"`; same 5-state stacked structure and color scheme as 33px version.
- **Dependencies:** Rasterized to matching BMP.
- **Integration role:** Editable source for larger-DPI/size visual.
- **Risks:** Diverging geometry ratios from other sizes can create inconsistent UI feel.
- **Study notes:** This is a scale-up of the same motif; preserve proportional offsets/stroke intent.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_horizontal.bmp`
- **Purpose:** Raster sprite sheet for horizontal blue trackbar thumb states.
- **Important symbols/config:** BMP appears 24-bit (`0x18`) rather than 32-bit; no alpha channel implied.
- **Dependencies:** Paired with `blue_trackbar_thumb_horizontal.svg`.
- **Integration role:** Runtime bitmap for horizontal orientation theme rendering.
- **Risks:** 24-bit asset may blend differently from 32-bit siblings; conversion pipeline must preserve expected background handling.
- **Study notes:** Verify state slicing and edge antialiasing since horizontal uses rounded rects.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_horizontal.svg`
- **Purpose:** Vector source for horizontal thumb state strip.
- **Important symbols/config:** `id="bitmap:11-24"`, `width="11" height="105"`, 5 stacked rounded-rect states (`rx/ry=.52917`); state colors show neutral, hover, pressed, and neutral-like variants.
- **Dependencies:** Converted to horizontal BMP.
- **Integration role:** Master for horizontal thumb look and per-state color transitions.
- **Risks:** Subtle stroke/fill differences are easy to lose when rasterized/compressed.
- **Study notes:** Unlike left/down files, uses rect primitives heavily; good reference for state color semantics.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_19px.bmp`
- **Purpose:** Raster sprite strip for left-pointing thumb, 19px variant.
- **Important symbols/config:** 32-bit BMP with extended header/bitfields; binary atlas of multiple states.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_19px.svg`.
- **Integration role:** Small-size runtime asset for left-oriented trackbar thumbs.
- **Risks:** Small geometry is sensitive to 1px raster shifts.
- **Study notes:** Compare aliasing against 25/29px variants when adjusting shape.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_19px.svg`
- **Purpose:** Vector source for 19px left thumb states.
- **Important symbols/config:** `id="bitmap:19-32"`, `width="19" height="55"`, `viewBox="0 0 5.0271 14.552"`; 5 stacked arrow-like thumb paths; blue active state plus gray/white variants.
- **Dependencies:** Rasterized to matching BMP.
- **Integration role:** Base design for smallest left-thumb size.
- **Risks:** Tight dimensions amplify stroke-width rounding artifacts.
- **Study notes:** Keep path-tip geometry consistent with larger left-thumb families.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_25px.bmp`
- **Purpose:** Raster sprite strip for left thumb, 25px size.
- **Important symbols/config:** 32-bit BMP atlas likely produced from SVG.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_25px.svg`.
- **Integration role:** Mid-size left-thumb runtime rendering.
- **Risks:** Inconsistent state alignment against neighboring sizes if regenerated with different renderer settings.
- **Study notes:** Should remain a proportional scale step from 19px and 29px.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_25px.svg`
- **Purpose:** Vector definition for 25px left thumb strip.
- **Important symbols/config:** `id="bitmap:25-32"`, `width="25" height="75"`; grouped paths with same 5-state pattern; includes empty `<dc:title/>`.
- **Dependencies:** Converts to matching BMP.
- **Integration role:** Editable source for 25px stateful thumb.
- **Risks:** Extra metadata differences are harmless functionally but can create noisy diffs.
- **Study notes:** Keep stroke/fill palette consistent with other left sizes.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_29px.bmp`
- **Purpose:** Raster sprite strip for left thumb, 29px variant.
- **Important symbols/config:** 32-bit BMP with extended header; multi-state vertical atlas.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_29px.svg`.
- **Integration role:** Runtime asset for intermediate left-thumb size.
- **Risks:** Editing BMP directly can break only this size and create subtle per-size inconsistency.
- **Study notes:** Use SVG-first workflow and regenerate deterministically.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_29px.svg`
- **Purpose:** Vector source for 29px left thumb states.
- **Important symbols/config:** `id="bitmap:29-32"`, `width="29" height="85"`; 5 stacked state shapes, same blue/gray palette and left-pointing profile.
- **Dependencies:** Raster target is companion BMP.
- **Integration role:** Canonical editable representation for this size.
- **Risks:** Minor coordinate tweaks can break visual rhythm across full size ladder.
- **Study notes:** Useful midpoint reference when interpolating geometry between 25px and 38px.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_38px.bmp`
- **Purpose:** Raster sprite strip for left thumb, 38px variant.
- **Important symbols/config:** 32-bit BMP atlas with bitfields/BGRs metadata.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_38px.svg`.
- **Integration role:** Larger left-thumb runtime bitmap.
- **Risks:** Large binaries increase diff noise; hard to review semantic changes.
- **Study notes:** Validate this against 48px/57px to keep scaling progression smooth.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_38px.svg`
- **Purpose:** Vector source for 38px left thumb sprite strip.
- **Important symbols/config:** `id="bitmap:38-32"`, `width="38" height="110"`; top normal state, blue pressed state, plus 3 grouped variants.
- **Dependencies:** Rasterized into the companion BMP.
- **Integration role:** Maintains design intent for larger control sizing.
- **Risks:** Uses mixed stroke widths (`.52918` vs `.26458`); careless edits can blur state hierarchy.
- **Study notes:** Preserve relative stroke weight to avoid flat-looking states.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_48px.bmp`
- **Purpose:** Raster sprite strip for left thumb, 48px size.
- **Important symbols/config:** 32-bit BMP atlas, likely generated from vector.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_48px.svg`.
- **Integration role:** Runtime resource for larger UI scale.
- **Risks:** Bigger sprite makes antialias discontinuities more visible.
- **Study notes:** Check that state transition tones still match smaller assets.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_48px.svg`
- **Purpose:** Vector definition of 48px left-thumb states.
- **Important symbols/config:** `id="bitmap:48-32"`, `width="48" height="140"`; same 5-state stacked pattern, with translated group for lower states.
- **Dependencies:** Converted to paired BMP.
- **Integration role:** Source-of-truth for this size tier.
- **Risks:** Group translation (`translate(-.26464 1.5879)`) is easy to disturb and can misalign state frames.
- **Study notes:** Track frame boundaries explicitly when editing transforms.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_57px.bmp`
- **Purpose:** Raster sprite strip for left thumb, 57px variant.
- **Important symbols/config:** 32-bit BMP with extended header and color-space tag; large multi-state atlas.
- **Dependencies:** Paired with `blue_trackbar_thumb_left_57px.svg`.
- **Integration role:** Largest left-thumb runtime texture in this set.
- **Risks:** Highest maintenance cost if hand-edited; easiest place for state-boundary off-by-one mistakes after regeneration.
- **Study notes:** Use this as a final check for scaling fidelity across the left-thumb series.

## `sources/gaming/wine/dlls/aero.msstyles/blue_trackbar_thumb_left_57px.svg`
- **Purpose:** Vector source for 57px left thumb state strip.
- **Important symbols/config:** `id="bitmap:57-32"`, `width="57" height="165"`; same 5-state design language with larger geometry and thicker strokes (`.79378`).
- **Dependencies:** Rasterized to companion BMP for runtime use.
- **Integration role:** Top-end size definition for left-oriented thumb visuals.
- **Risks:** Any palette/stroke drift here will be obvious versus smaller siblings.
- **Study notes:** Treat as scale anchor for large-size theme QA; confirm state ordering and spacing remain consistent.

