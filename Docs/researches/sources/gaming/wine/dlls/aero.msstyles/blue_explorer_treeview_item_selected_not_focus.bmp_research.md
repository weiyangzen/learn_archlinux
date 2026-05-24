# Research: sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_selected_not_focus.bmp

Source group: `group-018437-240f6dd31439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_48px.bmp`
- **Purpose/config:** Binary bitmap sprite for 48px treeview “hot” glyph state (paired with same-name SVG).
- **Dependencies/integration:** Consumed as a themed image asset under `aero.msstyles`; integrated by filename/resource mapping.
- **Risks/study notes:** Opaque binary; easy to desync from SVG source and lose crisp alpha edges.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_48px.svg`
- **Purpose/config:** Vector source for 48px hot treeview glyph; `id="bitmap:48-32"` with four blue (`#3096fa`) paths forming paired chevrons.
- **Dependencies/integration:** Source-of-truth style asset for generating/validating BMP counterpart.
- **Risks/study notes:** Small coordinate tweaks can shift pixel snapping and blur when rasterized.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_64px.bmp`
- **Purpose/config:** 64px raster version of treeview hot glyph sprite.
- **Dependencies/integration:** Runtime bitmap asset aligned to 64px scaling bucket.
- **Risks/study notes:** High-DPI appearance depends on matching geometry with SVG variant.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_64px.svg`
- **Purpose/config:** 64px vector hot glyph (`id="bitmap:64-32"`), same motif as 48px with scaled path geometry.
- **Dependencies/integration:** Provides scalable source for the 64px BMP resource.
- **Risks/study notes:** If only one size is updated, size buckets diverge visually.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_hot.bmp`
- **Purpose/config:** 7x7 raster fill used for treeview item hover background.
- **Dependencies/integration:** Paired with `.svg`; used as tiny tiled/patchable state asset.
- **Risks/study notes:** Minor alpha mismatch is very noticeable on hover transitions.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_hot.svg`
- **Purpose/config:** 7x7 rectangle (`#3096fa`, opacity `.15686`) for item-hot state.
- **Dependencies/integration:** Defines hover tint used by treeview item theming.
- **Risks/study notes:** Opacity is key semantic config; changing it alters perceived focus strength.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_hot_selected.bmp`
- **Purpose/config:** Raster for “hot + selected” treeview item state.
- **Dependencies/integration:** State-specific companion to other 7x7 item state assets.
- **Risks/study notes:** Must remain darker than plain hot but distinct from fully selected.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_hot_selected.svg`
- **Purpose/config:** 7x7 `#3096fa` fill with higher opacity `.62745` for hot-selected.
- **Dependencies/integration:** Encodes combined hover/selection visual priority.
- **Risks/study notes:** Over-opaque values can reduce text contrast in themed controls.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_selected.bmp`
- **Purpose/config:** Raster for selected treeview item background.
- **Dependencies/integration:** Baseline selected-state bitmap for treeview row rendering.
- **Risks/study notes:** Needs consistent contrast against hot-selected and unfocused-selected variants.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_selected.svg`
- **Purpose/config:** 7x7 `#3096fa` fill at opacity `.31373` for selected state.
- **Dependencies/integration:** Intermediate emphasis between hover and hot-selected levels.
- **Risks/study notes:** Selection readability depends on this alpha on varied backgrounds.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_selected_not_focus.bmp`
- **Purpose/config:** Raster for selected-but-not-focused treeview rows.
- **Dependencies/integration:** Distinct inactive-selection resource in the treeview state set.
- **Risks/study notes:** If too close to focused selection, keyboard focus cues degrade.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_item_selected_not_focus.svg`
- **Purpose/config:** 7x7 gray (`#aeaeae`) fill with opacity `.15686` for unfocused selection.
- **Dependencies/integration:** Encodes inactive selection semantics separate from blue active selection.
- **Risks/study notes:** Gray tone should track overall neutral palette for visual coherence.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_groupbox.bmp`
- **Purpose/config:** Raster frame for blue-theme group box border.
- **Dependencies/integration:** Companion bitmap for rounded group container visuals.
- **Risks/study notes:** Border anti-alias quality can degrade if rasterized at wrong scale.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_groupbox.svg`
- **Purpose/config:** Rounded rect stroke (`#aeaeae`, `stroke-width=.26458`, no fill), `bitmap:22-32`.
- **Dependencies/integration:** Defines group-box chrome geometry and corner radius.
- **Risks/study notes:** Stroke width and radii are key compatibility parameters for native-like spacing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header.bmp`
- **Purpose/config:** Small raster header strip asset (3x48) for header styling.
- **Dependencies/integration:** Matches `blue_header.svg`; likely used as repeated separator texture.
- **Risks/study notes:** This BMP is 24bpp-style data; no alpha channel behavior should be assumed.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header.svg`
- **Purpose/config:** 3x48 strip with white fill and dashed blue stroke (`#0091ea`).
- **Dependencies/integration:** Encodes subtle vertical header delimiter motif.
- **Risks/study notes:** Dashed stroke spacing is fragile under resampling.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown.bmp`
- **Purpose/config:** Raster asset for header dropdown background/overlay strip.
- **Dependencies/integration:** Paired with dropdown SVG; used in header dropdown state rendering.
- **Risks/study notes:** Very low-opacity shading can disappear with incorrect color-space handling.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown.svg`
- **Purpose/config:** Narrow vertical path (`fill-opacity .12529`) in lower segment of a 3x72 sprite.
- **Dependencies/integration:** Encodes subtle pressed/edge shading for dropdown region.
- **Risks/study notes:** Extremely subtle alpha demands precise raster export settings.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter.bmp`
- **Purpose/config:** Raster for filtered-dropdown header background variant.
- **Dependencies/integration:** State-specific companion to regular header dropdown visuals.
- **Risks/study notes:** Multi-tone edge cues can band if alpha premultiplication differs.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter.svg`
- **Purpose/config:** Layered paths using `#aeaeae`, `#e1f5fe`, and `#fff` for filter-marked dropdown chrome.
- **Dependencies/integration:** Provides highlighted edge treatment indicating active filter context.
- **Risks/study notes:** Ordering of white/blue-gray strips is semantically important (depth cue).

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_10px.bmp`
- **Purpose/config:** 10px raster glyph sprite for header filter indicator.
- **Dependencies/integration:** Size bucket used in smaller UI scale.
- **Risks/study notes:** Repeated rows imply multi-state sprite; row alignment must match resource indexing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_10px.svg`
- **Purpose/config:** Three stacked check-like marks in a 10x27 sprite (`bitmap:10-32`).
- **Dependencies/integration:** Encodes per-state/filter glyph at small scale.
- **Risks/study notes:** Thin strokes are sensitive to pixel-grid offsets.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_12px.bmp`
- **Purpose/config:** 12px raster filter glyph sprite.
- **Dependencies/integration:** Mid-size counterpart of 10px/15px/19px/23px assets.
- **Risks/study notes:** Must preserve proportional stroke weight across size ladder.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_12px.svg`
- **Purpose/config:** 12x30 triple-check glyph; x-axis scale transform (`matrix(1.2222 0 0 1 ...)`).
- **Dependencies/integration:** Establishes geometric scaling strategy for this size.
- **Risks/study notes:** Non-uniform transform can create inconsistent perceived thickness.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_15px.bmp`
- **Purpose/config:** 15px raster filter glyph sprite.
- **Dependencies/integration:** Larger DPI bucket for filter iconography.
- **Risks/study notes:** Antialias tuning should track neighboring sizes to avoid jumpy transitions.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_15px.svg`
- **Purpose/config:** 15x42 triple-check glyph, scaled transform and larger path spans.
- **Dependencies/integration:** Continuation of the same symbol family for bigger headers.
- **Risks/study notes:** Maintain path proportions to keep checkmark identity stable.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_19px.bmp`
- **Purpose/config:** 19px raster filter glyph sprite.
- **Dependencies/integration:** High-size variant for larger text/header scales.
- **Risks/study notes:** Multi-row sprite indexing errors are common in large generated BMPs.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_19px.svg`
- **Purpose/config:** 19x54 triple-check glyph with same transformed construction.
- **Dependencies/integration:** Matches size-specific resource name expected by theme lookup.
- **Risks/study notes:** Needs visual parity with other sizes despite different absolute coordinates.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_23px.bmp`
- **Purpose/config:** 23px raster filter glyph sprite.
- **Dependencies/integration:** Largest listed filter glyph bucket in this set.
- **Risks/study notes:** Large sprite files are more error-prone to manual binary edits.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_filter_glyph_23px.svg`
- **Purpose/config:** 23x66 triple-check glyph; largest vector in filter-glyph family.
- **Dependencies/integration:** Used for high-scale UI with same semantic icon.
- **Risks/study notes:** Confirm stem thickness progression remains monotonic across sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_10px.bmp`
- **Purpose/config:** 10px raster dropdown glyph sprite (non-filter).
- **Dependencies/integration:** Companion to size ladder (7/9/10/13/17/21/29).
- **Risks/study notes:** Shared symbol must remain distinguishable from sort-arrow assets.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_10px.svg`
- **Purpose/config:** 10x18 sprite with paired chevrons built from four paths under x-scale transform.
- **Dependencies/integration:** Encodes dropdown indicator states at small size.
- **Risks/study notes:** Transformation (`scale(1.4231 1)`) can cause uneven diagonal rendering.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_13px.bmp`
- **Purpose/config:** 13px raster dropdown glyph sprite.
- **Dependencies/integration:** Mid-size dropdown icon bucket.
- **Risks/study notes:** Ensure row/state packing remains identical to 10px variant semantics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_13px.svg`
- **Purpose/config:** 13x23 dropdown glyph with stronger horizontal scale (`1.8501`).
- **Dependencies/integration:** Keeps same motif while widening for larger pixel grid.
- **Risks/study notes:** Strong anisotropic scaling may need manual hinting if blurry.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_17px.bmp`
- **Purpose/config:** 17px raster dropdown glyph sprite.
- **Dependencies/integration:** Higher DPI dropdown symbol.
- **Risks/study notes:** Binary sprite appears multi-state; keep ordering synchronized with engine expectations.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_17px.svg`
- **Purpose/config:** 17x27 glyph with x-scale `2.4194`, same four-path chevron structure.
- **Dependencies/integration:** Larger state icon for dropdown controls.
- **Risks/study notes:** Large x-scale can exaggerate corner aliasing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_21px.bmp`
- **Purpose/config:** 21px raster dropdown glyph sprite.
- **Dependencies/integration:** Size bucket aligned to larger header row heights.
- **Risks/study notes:** Shape identity should remain consistent relative to sort-arrow family.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_21px.svg`
- **Purpose/config:** 21x36 glyph with x-scale `2.9887`, four diagonal paths.
- **Dependencies/integration:** Supplies vector source for 21px raster generation.
- **Risks/study notes:** Very wide transform can create perceptual “flattening” of chevrons.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_29px.bmp`
- **Purpose/config:** 29px raster dropdown glyph sprite.
- **Dependencies/integration:** Largest dropdown glyph in this subset.
- **Risks/study notes:** Large sprites magnify any row misalignment bug.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_29px.svg`
- **Purpose/config:** 29x48 sprite; transformed group (`matrix(3.5444 0 0 1 ...)`) with repeated chevrons.
- **Dependencies/integration:** High-scale dropdown indicator definition.
- **Risks/study notes:** Verify translation term keeps paths inside expected atlas bounds.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_7px.bmp`
- **Purpose/config:** 7px raster dropdown glyph sprite.
- **Dependencies/integration:** Smallest dropdown icon bucket.
- **Risks/study notes:** At this size, any anti-alias change can alter recognizability.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_7px.svg`
- **Purpose/config:** 7x12 four-path chevron/diamond-like glyph in two rows.
- **Dependencies/integration:** Baseline geometry for very small header dropdown indicators.
- **Risks/study notes:** Requires strict pixel snapping for legibility.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_9px.bmp`
- **Purpose/config:** 9px raster dropdown glyph sprite.
- **Dependencies/integration:** Intermediate between 7px and 10px versions.
- **Risks/study notes:** Smooth scale step is important to avoid visual jumps across DPI.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_dropdown_glyph_9px.svg`
- **Purpose/config:** 9x15 glyph with x-scale `1.2808`; same four-path pattern.
- **Dependencies/integration:** Size-specific source in dropdown glyph ladder.
- **Risks/study notes:** Keep path proportions compatible with adjacent sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_item.bmp`
- **Purpose/config:** Large 6x288 raster sprite for header item states.
- **Dependencies/integration:** Multi-state strip likely mapped by vertical slicing.
- **Risks/study notes:** Appears 24bpp-style; no alpha safety net for compositing artifacts.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_item.svg`
- **Purpose/config:** `bitmap:6-24` multi-block strip with repeated white panels and right-edge accents (`#aeaeae`, `#e3f2fd`, `#bbdefb`).
- **Dependencies/integration:** Encodes many header item states in one vertical atlas.
- **Risks/study notes:** State ordering is critical; reordering blocks can silently remap UI states.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow.bmp`
- **Purpose/config:** Raster asset for header overflow button/container.
- **Dependencies/integration:** Paired with overflow SVG; used where header content overflows.
- **Risks/study notes:** Border and fill must remain subtle to avoid overpowering header text.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow.svg`
- **Purpose/config:** 8x42 shape: white-ish rect (`#fffffe`) with light blue border (`#b3e5fc`) plus horizontal cap.
- **Dependencies/integration:** Defines overflow slot chrome before glyph overlay.
- **Risks/study notes:** Slight off-white/blue values are easy to regress in color normalization.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_10px.bmp`
- **Purpose/config:** 10px raster overflow glyph sprite.
- **Dependencies/integration:** Companion icon for overflow control in small scale.
- **Risks/study notes:** Repeated motif must align with hit-target and background padding.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_10px.svg`
- **Purpose/config:** 10x18, eight paths forming two “X/chevron cluster” rows.
- **Dependencies/integration:** Symbol layer atop overflow background.
- **Risks/study notes:** Dense tiny diagonals can become noisy on non-integer scaling.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_12px.bmp`
- **Purpose/config:** 12px raster overflow glyph sprite.
- **Dependencies/integration:** Intermediate scale variant in overflow glyph set.
- **Risks/study notes:** Must preserve inter-row spacing for consistent state slicing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_12px.svg`
- **Purpose/config:** 12x22, same 8-path cluster pattern with expanded geometry.
- **Dependencies/integration:** Vector source for 12px overflow glyph raster.
- **Risks/study notes:** Diagonal endpoint placement affects perceived symmetry.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_16px.bmp`
- **Purpose/config:** 16px raster overflow glyph sprite.
- **Dependencies/integration:** High-DPI overflow icon bucket.
- **Risks/study notes:** Larger bitmaps increase chance of accidental binary corruption in manual edits.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_16px.svg`
- **Purpose/config:** 16x28, 8-path overflow motif with thicker geometry.
- **Dependencies/integration:** Maintains visual language with 10/12/20/24/32 variants.
- **Risks/study notes:** Ensure stroke-like thickness progression matches neighboring sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_20px.bmp`
- **Purpose/config:** 20px raster overflow glyph sprite.
- **Dependencies/integration:** Used for larger header UI scales.
- **Risks/study notes:** State-row mapping should be validated after regeneration.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_20px.svg`
- **Purpose/config:** 20x40, explicit 8 paths (no wrapper `<g>`), same dual-row motif.
- **Dependencies/integration:** Larger overflow glyph source.
- **Risks/study notes:** Direct path list is straightforward but easy to mis-edit without grouping.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_24px.bmp`
- **Purpose/config:** 24px raster overflow glyph sprite.
- **Dependencies/integration:** Next size step in overflow icon ladder.
- **Risks/study notes:** Large file has heavy repeated data; automated generation preferred.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_24px.svg`
- **Purpose/config:** 24x42, 8-path motif with larger diagonal spans.
- **Dependencies/integration:** Source for high-scale overflow glyph rendering.
- **Risks/study notes:** Keep center alignment stable with background overflow frame.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_32px.bmp`
- **Purpose/config:** 32px raster overflow glyph sprite.
- **Dependencies/integration:** Largest overflow glyph bucket here.
- **Risks/study notes:** Visual balance vs. 32px background frame is critical at this size.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_32px.svg`
- **Purpose/config:** 32x56 dual-row, 8-path motif with wide geometry.
- **Dependencies/integration:** Vector master for largest overflow glyph.
- **Risks/study notes:** Check bbox and padding to prevent clipping in atlas extraction.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_8px.bmp`
- **Purpose/config:** 8px raster overflow glyph sprite.
- **Dependencies/integration:** Smallest overflow icon size in this family.
- **Risks/study notes:** Tiny diagonals are sensitive to rasterizer differences.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_overflow_glyph_8px.svg`
- **Purpose/config:** 8x14, compact 8-path dual-row motif.
- **Dependencies/integration:** Baseline small-scale overflow glyph source.
- **Risks/study notes:** Pixel snapping and anti-alias policy dominate final sharpness.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_13px.bmp`
- **Purpose/config:** 13px raster sort-arrow glyph sprite.
- **Dependencies/integration:** Header sort indicator asset (up/down chevrons).
- **Risks/study notes:** Must stay visually distinct from dropdown glyph family.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_13px.svg`
- **Purpose/config:** 13x10, four paths forming top and bottom chevrons.
- **Dependencies/integration:** Defines compact sort direction iconography.
- **Risks/study notes:** Vertical spacing between upper/lower marks encodes direction clarity.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_16px.bmp`
- **Purpose/config:** 16px raster sort-arrow sprite.
- **Dependencies/integration:** Mid-size sort glyph for larger headers.
- **Risks/study notes:** Row/state slicing must stay consistent with 13px semantics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_16px.svg`
- **Purpose/config:** 16x13 chevron pair using four paths with larger span.
- **Dependencies/integration:** Vector source for 16px sort indicators.
- **Risks/study notes:** Diagonal thickness should scale smoothly from 13px version.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_17px.bmp`
- **Purpose/config:** 17px raster sort-arrow sprite.
- **Dependencies/integration:** Additional size bucket for nuanced DPI tiers.
- **Risks/study notes:** Dense binary data suggests many rows/states; verify indexing tables.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_17px.svg`
- **Purpose/config:** 17x32 sprite, transformed group (`1.6667` x-scale) with four paths.
- **Dependencies/integration:** Encodes multi-row sort arrow variant.
- **Risks/study notes:** Transform + tall sprite implies row-based state packing; keep row heights exact.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_20px.bmp`
- **Purpose/config:** 20px raster sort-arrow sprite.
- **Dependencies/integration:** Larger sort icon bucket.
- **Risks/study notes:** Different aspect compared to dropdown glyphs can be lost if reused incorrectly.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_20px.svg`
- **Purpose/config:** 20x15, transformed group (`1.2222`) with four chevron paths.
- **Dependencies/integration:** Source for 20px sort-state rendering.
- **Risks/study notes:** Non-uniform scaling may need careful raster QA.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_26px.bmp`
- **Purpose/config:** 26px raster sort-arrow sprite.
- **Dependencies/integration:** High-scale sort indicator asset.
- **Risks/study notes:** Bitmap/SVG drift likely if only one size is hand-tuned.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_26px.svg`
- **Purpose/config:** 26x18 with `matrix(1.4445 0 0 1 ...)` and four chevron paths.
- **Dependencies/integration:** Scaled sort icon source for bigger headers.
- **Risks/study notes:** Translation/scale terms must preserve center alignment.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_39px.bmp`
- **Purpose/config:** 39px raster sort-arrow sprite.
- **Dependencies/integration:** Very large sort glyph bucket.
- **Risks/study notes:** Large glyphs expose anti-alias inconsistencies quickly.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_39px.svg`
- **Purpose/config:** 39x30 sprite, transformed (`1.6667` x-scale) with four large chevron paths.
- **Dependencies/integration:** High-resolution sort indicator geometry.
- **Risks/study notes:** Ensure arrow weight does not become visually heavy vs. header text.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_52px.bmp`
- **Purpose/config:** 52px raster sort-arrow sprite.
- **Dependencies/integration:** Largest sort indicator in this set.
- **Risks/study notes:** File is large and state-dense; generation reproducibility is important.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_header_sort_arrow_52px.svg`
- **Purpose/config:** 52x40, transformed group (`2.0176`) and four broad chevron paths.
- **Dependencies/integration:** Top-end DPI source for sort arrows.
- **Risks/study notes:** Large transformed diagonals should be checked for edge stair-stepping.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_15px.bmp`
- **Purpose/config:** 15px raster listview collapse/expand button sprite (multi-state).
- **Dependencies/integration:** Used in list/tree style controls for disclosure toggles.
- **Risks/study notes:** Multi-state circular assets are hard to hand-edit without state leakage.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_15px.svg`
- **Purpose/config:** 15x45 sprite with circle outlines (`#3096fa`/`#2979ff`) and chevrons; includes neutral and highlighted rows.
- **Dependencies/integration:** Defines normal/active/alternate state visuals for collapse button.
- **Risks/study notes:** Row order and color coding carry state semantics; preserve exactly.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_19px.bmp`
- **Purpose/config:** 19px raster collapse-button sprite.
- **Dependencies/integration:** Next size bucket for disclosure controls.
- **Risks/study notes:** State transitions depend on consistent border/glyph contrast across sizes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_19px.svg`
- **Purpose/config:** 19x57 sprite with two ellipses and chevrons; top row includes non-blue glyph variant, lower rows blue-accented.
- **Dependencies/integration:** Encodes multi-state disclosure visuals at 19px scale.
- **Risks/study notes:** Mixed fill/no-fill glyph rows imply distinct interaction states; don’t flatten them.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_23px.bmp`
- **Purpose/config:** 23px raster collapse-button sprite.
- **Dependencies/integration:** Larger listview disclosure asset.
- **Risks/study notes:** Large binary can hide subtle state regressions without visual diffing.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_23px.svg`
- **Purpose/config:** 23x69 sprite: top standalone chevrons + two circular button states (`#3096fa`, `#2979ff` strokes).
- **Dependencies/integration:** Multi-row source for 23px disclosure control.
- **Risks/study notes:** Presence of top non-circled glyph row suggests dedicated extra state; keep mapping documented.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_30px.bmp`
- **Purpose/config:** 30px raster collapse-button sprite.
- **Dependencies/integration:** High-DPI disclosure icon set member.
- **Risks/study notes:** Very large sprite likely contains multiple rows; indexing mistakes can misstate hover/pressed visuals.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_30px.svg`
- **Purpose/config:** 30x90 sprite with large circles and chevrons; uses `matrix(1.6 ... -1.6 ...)` transformed glyph groups.
- **Dependencies/integration:** Vector source for 30px collapse-button states.
- **Risks/study notes:** Negative y-scale transform can confuse manual edits; verify orientation after changes.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_37px.bmp`
- **Purpose/config:** 37px raster collapse-button sprite.
- **Dependencies/integration:** Larger control variant for accessibility/high-scale contexts.
- **Risks/study notes:** High pixel count increases visual QA cost; automate comparisons.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_37px.svg`
- **Purpose/config:** 37x111 sprite with two large ellipses and chevrons (inactive/active blue schemes).
- **Dependencies/integration:** State atlas for 37px disclosure buttons.
- **Risks/study notes:** Keep ellipse radii and chevron centering consistent with smaller families.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_45px.bmp`
- **Purpose/config:** 45px raster collapse-button sprite (largest in this set).
- **Dependencies/integration:** Top-end DPI asset for listview collapse controls.
- **Risks/study notes:** Biggest risk is inconsistent state palette across size tiers due to manual overrides.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_45px.svg`
- **Purpose/config:** 45x135 sprite: top standalone chevrons plus two large circular states with `#3096fa` and `#2979ff`.
- **Dependencies/integration:** Master vector geometry for largest collapse-button resource.
- **Risks/study notes:** Validate row slicing and state sequence; this file likely drives multiple runtime states from one atlas.

