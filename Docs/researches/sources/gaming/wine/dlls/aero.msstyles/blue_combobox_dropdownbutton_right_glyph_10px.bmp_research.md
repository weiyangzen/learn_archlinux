# Research: sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_10px.bmp

Source group: `group-018433-4455ecbbb83a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_52px.bmp`
- **Purpose:** Raster sprite sheet for 52px Aero-style checkbox states.
- **Key symbols/config:** BMP header indicates `52x1040`, `24bpp` (no alpha channel), matching a tall multi-state atlas layout.
- **Dependencies/integration:** Paired with `blue_checkbox_52px.svg`; likely consumed by Wine theme/resource tooling for `aero.msstyles`.
- **Risks/study notes:** 24-bit BMP means edge/transparency quality depends on background compositing; state-row ordering must stay aligned with theme indices.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_52px.svg`
- **Purpose:** Source vector atlas defining checkbox visuals for multiple interaction states.
- **Key symbols/config:** `id="bitmap:52-24"`, `width=52`, `height=1040`; repeated rounded-rect outlines in `#aeaeae`, `#3096fa`, `#2979ff`; includes checkmark, minus, and X glyph paths.
- **Dependencies/integration:** Authoritative editable source for the BMP export; naming/id pattern ties it to msstyles bitmap slots.
- **Risks/study notes:** Many repeated transformed paths make manual edits error-prone; tiny coordinate shifts can break pixel snapping in exported BMPs.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_border.bmp`
- **Purpose:** Raster border strip for combobox state framing.
- **Key symbols/config:** BMP dimensions `5x20`, `24bpp`; likely 4 stacked 5x5 state cells.
- **Dependencies/integration:** Raster counterpart of `blue_combobox_border.svg`.
- **Risks/study notes:** Very small asset; one-pixel mistakes are visually significant.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_border.svg`
- **Purpose:** Vector definition of combobox border state colors.
- **Key symbols/config:** `id="bitmap:5-24"`; four stacked stroked rects: neutral `#aeaeae`, hover `#3096fa`, active `#2979ff`, disabled/neutral `#aeaeae`.
- **Dependencies/integration:** State-strip source used to generate BMP; shared palette with other blue Aero controls.
- **Risks/study notes:** Keep state order stable; consumer likely indexes rows positionally.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton.bmp`
- **Purpose:** Raster background for dropdown button body.
- **Key symbols/config:** BMP `7x84`, `24bpp`; appears as stacked rounded-rect states.
- **Dependencies/integration:** Export target for `blue_combobox_dropdownbutton.svg`.
- **Risks/study notes:** Without alpha, rounded corners rely on baked pixels; mismatched background assumptions can halo.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton.svg`
- **Purpose:** Vector state atlas for combobox dropdown button background.
- **Key symbols/config:** `id="bitmap:7-24"`, size `7x84`; four vertical rounded rectangles, with one filled active state `#2979ff` and outline-only neutral/hover/disabled states.
- **Dependencies/integration:** Works with separate glyph sprites (`*_glyph_*`) to compose full button visuals.
- **Risks/study notes:** Fill/stroke combination differs by state; keep consistent with expected theme semantics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_10px.bmp`
- **Purpose:** Raster arrow glyph atlas for 10px variant.
- **Key symbols/config:** BMP `10x76`, `32bpp` with alpha; contains small chevron strokes across state rows.
- **Dependencies/integration:** Paired with `..._10px.svg`; used over dropdown button background.
- **Risks/study notes:** Alpha-channel preservation is critical for crisp subpixel edges.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_10px.svg`
- **Purpose:** Vector arrow glyphs for 10px combobox dropdown states.
- **Key symbols/config:** `id="bitmap:10-32"`; base black glyph plus state colors `#3096fa` (hover), `#fff` (pressed/selected), `#aeaeae` (disabled).
- **Dependencies/integration:** Color/state vocabulary matches button/border assets.
- **Risks/study notes:** Uses thin diagonal segments; snapping and stroke width changes can blur at rasterization.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_11px.bmp`
- **Purpose:** Raster 11px arrow glyph atlas.
- **Key symbols/config:** BMP `11x24`, `32bpp` alpha.
- **Dependencies/integration:** Generated from matching SVG; likely DPI/size bucket variant.
- **Risks/study notes:** Small vertical atlas means each row likely tightly packed; off-by-one exports can shift all states.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_11px.svg`
- **Purpose:** Vector 11px chevron glyph states.
- **Key symbols/config:** `id="bitmap:11-32"`; same 4-state color scheme as 10px variant, with slightly larger geometry.
- **Dependencies/integration:** Parallel asset family across sizes keeps consistent UI scaling.
- **Risks/study notes:** Must stay geometrically centered relative to 11px button metrics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_14px.bmp`
- **Purpose:** Raster 14px dropdown glyph atlas.
- **Key symbols/config:** BMP `14x40`, `32bpp` alpha.
- **Dependencies/integration:** Paired with 14px SVG state geometry.
- **Risks/study notes:** Larger size increases anti-aliasing variability; validate across light/dark backgrounds.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_14px.svg`
- **Purpose:** Vector 14px chevron glyph states.
- **Key symbols/config:** `id="bitmap:14-32"`; scaled transforms, same color-state mapping (`#3096fa`, `#fff`, `#aeaeae`).
- **Dependencies/integration:** Used when combobox metrics select 14px glyph bucket.
- **Risks/study notes:** Multiple transforms and non-integer coordinates can introduce raster drift.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_17px.bmp`
- **Purpose:** Raster 17px dropdown glyph atlas.
- **Key symbols/config:** BMP `17x52`, `32bpp`.
- **Dependencies/integration:** Size-specific counterpart to 17px SVG.
- **Risks/study notes:** Maintain consistent stroke weight progression versus smaller/larger glyph sets.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_17px.svg`
- **Purpose:** Vector 17px chevron states.
- **Key symbols/config:** `id="bitmap:17-32"`; larger diagonal segments with same 4-state palette logic.
- **Dependencies/integration:** Shared semantics with all dropdown glyph variants.
- **Risks/study notes:** Verify baseline alignment in composed control; larger glyphs expose centering errors.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_21px.bmp`
- **Purpose:** Raster 21px dropdown glyph atlas.
- **Key symbols/config:** BMP `21x60`, `32bpp`.
- **Dependencies/integration:** Output of 21px SVG; likely used at higher control sizes/DPI.
- **Risks/study notes:** State-row mapping must remain identical to smaller variants for runtime swapping.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_21px.svg`
- **Purpose:** Vector 21px chevron glyph set.
- **Key symbols/config:** `id="bitmap:21-32"`; increased scale factor with same hover/pressed/disabled colors.
- **Dependencies/integration:** Works with dropdownbutton background state strips.
- **Risks/study notes:** Larger diagonal lengths may require manual hinting if exported blur appears.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_27px.bmp`
- **Purpose:** Raster 27px dropdown glyph atlas.
- **Key symbols/config:** BMP `27x80`, `32bpp`.
- **Dependencies/integration:** Largest provided glyph-size bucket in this manifest.
- **Risks/study notes:** Most sensitive to scaling mismatches if UI requests non-bucket sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_27px.svg`
- **Purpose:** Vector 27px chevron glyph states.
- **Key symbols/config:** `id="bitmap:27-32"`; largest geometric chevron plus 3 colored state rows.
- **Dependencies/integration:** Completes size ladder (9/10/11/14/17/21/27).
- **Risks/study notes:** Keep geometry proportional with smaller assets to avoid inconsistent visual language.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_9px.bmp`
- **Purpose:** Raster 9px dropdown glyph atlas.
- **Key symbols/config:** BMP `9x20`, `32bpp`.
- **Dependencies/integration:** Smallest glyph variant; paired with 9px SVG.
- **Risks/study notes:** At this size, anti-aliasing and alpha quantization strongly affect readability.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_glyph_9px.svg`
- **Purpose:** Vector 9px chevron states.
- **Key symbols/config:** `id="bitmap:9-32"`; compact geometry, same state-color pattern as other glyph files.
- **Dependencies/integration:** Intended for tight combobox metrics.
- **Risks/study notes:** Tiny diagonals can collapse if rasterized with inconsistent sampling settings.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left.bmp`
- **Purpose:** Raster left-side segment for split dropdown button background.
- **Key symbols/config:** BMP `6x92`, `32bpp`; state strip with rounded left-edge treatment.
- **Dependencies/integration:** Pairs with `..._left.svg` and likely combined with middle/right pieces in theme rendering.
- **Risks/study notes:** Seam artifacts can appear where left segment joins center/right assets.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left.svg`
- **Purpose:** Vector left edge state strip for dropdown button.
- **Key symbols/config:** `id="bitmap:6-32"`; explicit hover (`#3096fa`) and active (`#2979ff`) rows, rounded geometry via `rx/ry`.
- **Dependencies/integration:** Complementary to `..._right` asset; both define edge behavior of split button.
- **Risks/study notes:** Asymmetric transform (`matrix(1.2501...)`) means mirroring assumptions can be wrong if edited naively.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_10px.bmp`
- **Purpose:** Raster 10px glyph atlas for left-segment variant.
- **Key symbols/config:** BMP `10x76`, `32bpp`; appears content-equivalent to non-`left` glyph.
- **Dependencies/integration:** Naming suggests dedicated mapping slot for left split-button state.
- **Risks/study notes:** Duplication risk: left/non-left glyph files may drift independently despite identical intent.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_10px.svg`
- **Purpose:** Vector 10px left-variant glyph set.
- **Key symbols/config:** Geometry and colors match `blue_combobox_dropdownbutton_glyph_10px.svg`.
- **Dependencies/integration:** Separate filename likely required by msstyles part/state IDs even when artwork is shared.
- **Risks/study notes:** Consider deduplication in source workflow (not in final assets) to reduce maintenance mistakes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_11px.bmp`
- **Purpose:** Raster 11px left-variant glyph atlas.
- **Key symbols/config:** BMP `11x24`, `32bpp`; same pattern as non-left 11px glyph.
- **Dependencies/integration:** Distinct resource slot keyed by filename.
- **Risks/study notes:** Synchronization risk across parallel asset trees.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_11px.svg`
- **Purpose:** Vector 11px left-variant glyphs.
- **Key symbols/config:** Same chevron paths/colors as non-left 11px SVG.
- **Dependencies/integration:** Maintains consistent appearance across split and regular dropdown buttons.
- **Risks/study notes:** If one variant is updated, mirror changes to counterpart files.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_14px.bmp`
- **Purpose:** Raster 14px left-variant glyph atlas.
- **Key symbols/config:** BMP `14x40`, `32bpp`; likely identical art to non-left version.
- **Dependencies/integration:** Separate mapping for left-side control part.
- **Risks/study notes:** High duplication burden.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_14px.svg`
- **Purpose:** Vector 14px left-variant glyphs.
- **Key symbols/config:** Same transformed chevrons and state colors as non-left 14px file.
- **Dependencies/integration:** Slot compatibility for split-button themes.
- **Risks/study notes:** Duplicate sources can diverge silently during manual edits.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_17px.bmp`
- **Purpose:** Raster 17px left-variant glyph atlas.
- **Key symbols/config:** BMP `17x52`, `32bpp`.
- **Dependencies/integration:** One of several size-specific left-glyph resources.
- **Risks/study notes:** Validate all size buckets after any palette or geometry change.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_17px.svg`
- **Purpose:** Vector 17px left-variant glyphs.
- **Key symbols/config:** Matches non-left 17px chevron construction and colors.
- **Dependencies/integration:** Enables consistent glyph scaling in split-button contexts.
- **Risks/study notes:** Transform-heavy structure remains susceptible to raster inconsistencies.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_21px.bmp`
- **Purpose:** Raster 21px left-variant glyph atlas.
- **Key symbols/config:** BMP `21x60`, `32bpp`.
- **Dependencies/integration:** Size bucket for larger split-button controls.
- **Risks/study notes:** Same maintenance/sync concerns as other left-glyph duplicates.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_21px.svg`
- **Purpose:** Vector 21px left-variant glyphs.
- **Key symbols/config:** Same geometry/state colors as non-left 21px file.
- **Dependencies/integration:** Resource-name split likely dictated by msstyles part indexing.
- **Risks/study notes:** Keep naming and dimensions exact; consumer likely hardcodes both.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_27px.bmp`
- **Purpose:** Raster 27px left-variant glyph atlas.
- **Key symbols/config:** BMP `27x80`, `32bpp`.
- **Dependencies/integration:** Largest left-glyph size bucket.
- **Risks/study notes:** Any mismatch vs non-left 27px may be obvious in high-DPI UI.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_27px.svg`
- **Purpose:** Vector 27px left-variant glyphs.
- **Key symbols/config:** Same scaled chevron and color-state rows as non-left 27px.
- **Dependencies/integration:** Split-button-specific resource mapping.
- **Risks/study notes:** Duplicate-content refactors should preserve file identity expected by build/theme scripts.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_9px.bmp`
- **Purpose:** Raster 9px left-variant glyph atlas.
- **Key symbols/config:** BMP `9x20`, `32bpp`.
- **Dependencies/integration:** Smallest split-button glyph variant.
- **Risks/study notes:** Pixel-level QA needed; tiny assets degrade quickly with export setting changes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_left_glyph_9px.svg`
- **Purpose:** Vector 9px left-variant glyphs.
- **Key symbols/config:** Same minimal chevron paths and state colors as non-left 9px.
- **Dependencies/integration:** Maintains size parity across split/non-split controls.
- **Risks/study notes:** Ensure identical offsets if both variants should render the same.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right.bmp`
- **Purpose:** Raster right-side segment for split dropdown button background.
- **Key symbols/config:** BMP `5x92`, `32bpp`; narrow vertical strip with state rows.
- **Dependencies/integration:** Pairs with `..._right.svg` and likely center/left segments.
- **Risks/study notes:** Join/seam and border continuity with adjacent segments are critical.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right.svg`
- **Purpose:** Vector right edge state strip for dropdown button.
- **Key symbols/config:** `id="bitmap:5-32"`; hover row outlined `#3096fa`, active row filled/stroked `#2979ff`.
- **Dependencies/integration:** Complements left strip and main button background.
- **Risks/study notes:** Slightly different width/radius from left strip; avoid accidental homogenization.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_10px.bmp`
- **Purpose:** Raster 10px right-variant glyph atlas.
- **Key symbols/config:** BMP `10x76`, `32bpp`; appears same artwork as non-right 10px glyph.
- **Dependencies/integration:** Separate right-part resource slot.
- **Risks/study notes:** Duplicate asset families increase sync overhead.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_10px.svg`
- **Purpose:** Vector 10px right-variant glyphs.
- **Key symbols/config:** Same chevron geometry and state colors as other 10px glyph SVGs.
- **Dependencies/integration:** Filename-level distinction likely required by style part mapping.
- **Risks/study notes:** Keep dimensions/id stable even if art is shared.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_11px.bmp`
- **Purpose:** Raster 11px right-variant glyph atlas.
- **Key symbols/config:** BMP `11x24`, `32bpp`.
- **Dependencies/integration:** Right-side resource mirror of other 11px glyphs.
- **Risks/study notes:** If only one variant changes color tuning, UI inconsistency follows.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_11px.svg`
- **Purpose:** Vector 11px right-variant glyphs.
- **Key symbols/config:** Same path set/colors (`#3096fa`, `#fff`, `#aeaeae`) as corresponding glyph siblings.
- **Dependencies/integration:** Completes split-button right-side glyph size set.
- **Risks/study notes:** High redundancy suggests generating these from a common template would reduce errors.

