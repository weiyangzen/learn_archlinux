# Research: sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_not_focused_hot.bmp

Source group: `group-018438-d7b710627d59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [blue_listview_collapse_button_60px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_60px.bmp)
- **Purpose:** Raster sprite for 60px ListView collapse button states.
- **Important symbols/config:** BMP `BM` header, 32bpp, `BI_BITFIELDS` style layout (ARGB-like); very large pixel payload.
- **Dependencies:** Paired vector source `blue_listview_collapse_button_60px.svg`; Wine msstyles bitmap loader.
- **Integration role:** Runtime texture used when themed controls request collapse glyph at 60px scale.
- **Risks / study notes:** Keep BMP and SVG in sync; state-strip ordering must remain consistent with theme part/state mapping.

### [blue_listview_collapse_button_60px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_collapse_button_60px.svg)
- **Purpose:** Vector master for 60px collapse button strip.
- **Important symbols/config:** `id="bitmap:60-32"`, canvas `60x180` (3 stacked states), white circles with blue borders (`#3096fa`, `#2979ff`), chevron paths transformed with negative Y scale.
- **Dependencies:** SVG renderer/export pipeline to BMP; theme state conventions.
- **Integration role:** Source-of-truth artwork for high-DPI/stateful collapse visuals.
- **Risks / study notes:** Negative-scale transforms can invert glyph direction unexpectedly if edited without care.

### [blue_listview_column_detail.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_column_detail.bmp)
- **Purpose:** Tiny raster strip used for ListView column detail separator/shading.
- **Important symbols/config:** 2x1, 32bpp BMP with minimal payload.
- **Dependencies:** `blue_listview_column_detail.svg`.
- **Integration role:** Pixel-level column divider tone in details view.
- **Risks / study notes:** Extremely size-sensitive; single-pixel color/alpha changes are visible.

### [blue_listview_column_detail.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_column_detail.svg)
- **Purpose:** Vector definition of 2-pixel column detail styling.
- **Important symbols/config:** `id="bitmap:2-32"`, two adjacent rects (`#282828` @0.15, `#0a0a0a` @0.1 alpha).
- **Dependencies:** Export to BMP.
- **Integration role:** Provides subtle split-tone divider for column boundaries.
- **Risks / study notes:** Alpha tuning is the core behavior; preserve exact opacities.

### [blue_listview_expand_button_15px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_15px.bmp)
- **Purpose:** Raster sprite for 15px ListView expand button states.
- **Important symbols/config:** 32bpp BMP sprite strip.
- **Dependencies:** `blue_listview_expand_button_15px.svg`.
- **Integration role:** Small-size expand affordance in ListView groups/nodes.
- **Risks / study notes:** Most aliasing-prone size; verify readability at 100% scale.

### [blue_listview_expand_button_15px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_15px.svg)
- **Purpose:** Vector master for 15px expand button.
- **Important symbols/config:** `id="bitmap:15-32"`, `15x45` strip (3 states), circle/ellipse outlines, chevron paths; state colors include `#3096fa` and `#2979ff`.
- **Dependencies:** SVG->BMP conversion.
- **Integration role:** Defines stateful iconography at smallest themed size.
- **Risks / study notes:** Fractional transforms (`.8`) require careful snapping to avoid blur.

### [blue_listview_expand_button_19px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_19px.bmp)
- **Purpose:** Raster sprite for 19px expand button.
- **Important symbols/config:** 32bpp strip with multi-state frames.
- **Dependencies:** `blue_listview_expand_button_19px.svg`.
- **Integration role:** Medium-small expand icon option.
- **Risks / study notes:** Keep frame alignment consistent with other sizes for uniform behavior.

### [blue_listview_expand_button_19px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_19px.svg)
- **Purpose:** Vector expand button at 19px family.
- **Important symbols/config:** `id="bitmap:19-32"`, `19x57` strip, top/mid/bottom state glyphs; top glyph not filled, lower states blue-filled.
- **Dependencies:** Export pipeline.
- **Integration role:** Scales expand affordance while preserving Aero color grammar.
- **Risks / study notes:** Path coordinate deltas vs 15px/23px are hand-tuned; avoid naive rescale replacement.

### [blue_listview_expand_button_23px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_23px.bmp)
- **Purpose:** Raster sprite for 23px expand button.
- **Important symbols/config:** 32bpp multi-state strip.
- **Dependencies:** `blue_listview_expand_button_23px.svg`.
- **Integration role:** Larger expand affordance for higher DPI/layout variants.
- **Risks / study notes:** State transition visuals should match 15/19/30px semantics.

### [blue_listview_expand_button_23px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_23px.svg)
- **Purpose:** Vector source for 23px expand button.
- **Important symbols/config:** `id="bitmap:23-32"`, `23x69`; includes standalone top chevrons plus two circled blue-state variants.
- **Dependencies:** Theme export toolchain.
- **Integration role:** Intermediate size in the expand button scale ladder.
- **Risks / study notes:** Top-state chevrons are outside circle; preserve intended visual hierarchy.

### [blue_listview_expand_button_30px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_30px.bmp)
- **Purpose:** Raster sprite for 30px expand button.
- **Important symbols/config:** 32bpp, large state strip.
- **Dependencies:** `blue_listview_expand_button_30px.svg`.
- **Integration role:** Common desktop-scale expand icon.
- **Risks / study notes:** BMP payload is large; accidental binary diffs are hard to review.

### [blue_listview_expand_button_30px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_30px.svg)
- **Purpose:** Vector expand button source at 30px.
- **Important symbols/config:** `id="bitmap:30-32"`, `30x90`, scaled chevrons via `matrix(1.6...)`; borders `#3096fa` / `#2979ff`.
- **Dependencies:** SVG rasterization.
- **Integration role:** Reference size for scaling family consistency.
- **Risks / study notes:** Slight translation differences in bottom state (`.11732`) are intentional centering tweaks.

### [blue_listview_expand_button_37px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_37px.bmp)
- **Purpose:** Raster sprite for 37px expand button.
- **Important symbols/config:** 32bpp state strip.
- **Dependencies:** `blue_listview_expand_button_37px.svg`.
- **Integration role:** High-DPI expand icon variant.
- **Risks / study notes:** Verify crispness; this size sits near common scaling breakpoints.

### [blue_listview_expand_button_37px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_37px.svg)
- **Purpose:** Vector source for 37px expand button.
- **Important symbols/config:** `id="bitmap:37-32"`, `37x111`, larger ellipse and chevrons (`2.6258` width segments), dual blue stroke colors.
- **Dependencies:** Export/render path.
- **Integration role:** Extends consistent expand states to larger controls.
- **Risks / study notes:** Mixed fill/no-fill paths indicate different states; keep ordering intact.

### [blue_listview_expand_button_45px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_45px.bmp)
- **Purpose:** Raster sprite for 45px expand button.
- **Important symbols/config:** 32bpp, very large strip.
- **Dependencies:** `blue_listview_expand_button_45px.svg`.
- **Integration role:** Larger themed control support.
- **Risks / study notes:** High pixel count makes merge conflicts painful; prefer SVG edits then regenerate.

### [blue_listview_expand_button_45px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_45px.svg)
- **Purpose:** Vector expand button at 45px.
- **Important symbols/config:** `id="bitmap:45-32"`, `45x135`, large chevrons with bottom-state blue fills.
- **Dependencies:** Raster export.
- **Integration role:** High-DPI/state strip source.
- **Risks / study notes:** Top two chevrons (unfilled) plus circled states imply 3-state atlas; document if state map changes.

### [blue_listview_expand_button_60px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_60px.bmp)
- **Purpose:** Raster sprite for 60px expand button.
- **Important symbols/config:** 32bpp sprite atlas; largest variant in this set.
- **Dependencies:** `blue_listview_expand_button_60px.svg`.
- **Integration role:** Max-size expand icon in Aero listview assets.
- **Risks / study notes:** Large binary asset; ensure deterministic regeneration to avoid noisy diffs.

### [blue_listview_expand_button_60px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_expand_button_60px.svg)
- **Purpose:** Vector master for 60px expand button.
- **Important symbols/config:** `id="bitmap:60-32"`, `60x180`, positive Y scaling (contrast with collapse version’s negative Y), state colors `#3096fa/#2979ff`.
- **Dependencies:** SVG exporter and msstyles bitmap consumer.
- **Integration role:** Canonical high-resolution expand state strip.
- **Risks / study notes:** Expand vs collapse differentiation is mostly transform direction; easy to regress by copy/paste edits.

### [blue_listview_group_header_close_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_hot.bmp)
- **Purpose:** Hot-state background tile for group-header close element.
- **Important symbols/config:** 7x7, 32bpp flat-color bitmap.
- **Dependencies:** `blue_listview_group_header_close_hot.svg`.
- **Integration role:** Hover feedback overlay.
- **Risks / study notes:** Pure flat tile; any alpha change directly affects hover intensity.

### [blue_listview_group_header_close_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_hot.svg)
- **Purpose:** Vector for close-hot overlay.
- **Important symbols/config:** `bitmap:7-32`, full rect `#3096fa` at `0.15686` opacity.
- **Dependencies:** Raster export.
- **Integration role:** Reused translucent blue hover wash.
- **Risks / study notes:** Opacity must align with open-hot assets for visual parity.

### [blue_listview_group_header_close_mixed_selection.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_mixed_selection.bmp)
- **Purpose:** Mixed-selection close-state tile.
- **Important symbols/config:** 7x7 32bpp flat fill.
- **Dependencies:** `...close_mixed_selection.svg`.
- **Integration role:** Distinct selection-state background.
- **Risks / study notes:** Name implies semantic state difference; visual is near-identical to selected variants.

### [blue_listview_group_header_close_mixed_selection.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_mixed_selection.svg)
- **Purpose:** Vector mixed-selection close tile.
- **Important symbols/config:** Full rect `#3096fa` at opacity `0.62745`; includes duplicate `d="bitmap:7-32"` attribute (non-standard but harmless).
- **Dependencies:** Export tool.
- **Integration role:** Stronger blue highlight for selected/mixed contexts.
- **Risks / study notes:** Non-standard `d` on `<svg>` should be preserved unless cleanup is validated.

### [blue_listview_group_header_close_mixed_selection_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_mixed_selection_hot.bmp)
- **Purpose:** Hot+mixed-selection close tile.
- **Important symbols/config:** 7x7 32bpp flat fill.
- **Dependencies:** Matching SVG.
- **Integration role:** Hovered selected/mixed state.
- **Risks / study notes:** Appears visually identical to non-hot mixed-selection; confirm intended duplication.

### [blue_listview_group_header_close_mixed_selection_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_mixed_selection_hot.svg)
- **Purpose:** Vector for hot mixed-selection close tile.
- **Important symbols/config:** Same rect and opacity (`#3096fa` @ `0.62745`) as non-hot variant.
- **Dependencies:** Export path.
- **Integration role:** State slot filler for theme engine mapping.
- **Risks / study notes:** Intentional duplicate assets can be collapsed only if msstyles mapping is audited.

### [blue_listview_group_header_close_selected.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected.bmp)
- **Purpose:** Selected close tile bitmap.
- **Important symbols/config:** 7x7 32bpp uniform blue-alpha.
- **Dependencies:** `...close_selected.svg`.
- **Integration role:** Selected background state.
- **Risks / study notes:** Duplicate-looking assets increase maintenance drift risk.

### [blue_listview_group_header_close_selected.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected.svg)
- **Purpose:** Vector selected close tile.
- **Important symbols/config:** Full rect `#3096fa` opacity `0.62745`; includes extra `d` attribute on root.
- **Dependencies:** SVG tooling.
- **Integration role:** Selected-state skin block.
- **Risks / study notes:** Keep parity with mixed-selection unless intentionally diverging.

### [blue_listview_group_header_close_selected_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_hot.bmp)
- **Purpose:** Selected+hot close tile bitmap.
- **Important symbols/config:** 7x7, 32bpp; includes border effect in vector pair.
- **Dependencies:** `...close_selected_hot.svg`.
- **Integration role:** Hovered selected close-state background.
- **Risks / study notes:** Border visibility is tiny; pixel-snapping must be exact.

### [blue_listview_group_header_close_selected_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_hot.svg)
- **Purpose:** Vector selected-hot close tile with emphasis border.
- **Important symbols/config:** Base rect `#3096fa` @ `0.62745` plus inner stroked rect (`stroke-opacity .50484`, width `.26459`).
- **Dependencies:** Export pipeline.
- **Integration role:** Adds focus/hover ring cue on selected close region.
- **Risks / study notes:** Inner border depends on exact inset `.13229`; altering can clip at 7x7.

### [blue_listview_group_header_close_selected_not_focused.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_not_focused.bmp)
- **Purpose:** Not-focused selected close tile bitmap.
- **Important symbols/config:** 7x7 32bpp mostly grayscale/alpha from dump.
- **Dependencies:** `...not_focused.svg`.
- **Integration role:** De-emphasized selected state when control loses focus.
- **Risks / study notes:** Contrast may be low; accessibility/visibility depends on surrounding background.

### [blue_listview_group_header_close_selected_not_focused.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_not_focused.svg)
- **Purpose:** Vector for unfocused selected close state.
- **Important symbols/config:** Full rect with only `fill-opacity=".4"` (defaults to black fill).
- **Dependencies:** Raster export.
- **Integration role:** Neutral dim overlay for unfocused selection.
- **Risks / study notes:** Implicit black fill is easy to miss; explicit `fill` may improve maintainability.

### [blue_listview_group_header_close_selected_not_focused_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_not_focused_hot.bmp)
- **Purpose:** Unfocused-selected hot close tile bitmap.
- **Important symbols/config:** 7x7 32bpp with highlighted style.
- **Dependencies:** SVG pair.
- **Integration role:** Hovered state while overall control unfocused.
- **Risks / study notes:** May intentionally match focused-hot to preserve hover discoverability.

### [blue_listview_group_header_close_selected_not_focused_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_close_selected_not_focused_hot.svg)
- **Purpose:** Vector for unfocused-selected hot close tile.
- **Important symbols/config:** Same as selected-hot: blue fill + inner blue stroke.
- **Dependencies:** Export tooling.
- **Integration role:** Maintains interactive feedback even when not focused.
- **Risks / study notes:** Duplicate with focused-hot; verify this is by design, not copy artifact.

### [blue_listview_group_header_line.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_line.bmp)
- **Purpose:** 1px-wide vertical line texture for group headers.
- **Important symbols/config:** 1x16, 32bpp with varying alpha bands.
- **Dependencies:** `blue_listview_group_header_line.svg`.
- **Integration role:** Separator/emboss effect in header area.
- **Risks / study notes:** Single-column texture often tiled/stretched; band order is critical.

### [blue_listview_group_header_line.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_line.svg)
- **Purpose:** Vector source for header separator strip.
- **Important symbols/config:** `bitmap:1-32`, four stacked rect bands with alpha `0.6/0.3/0.6/0.3` pattern.
- **Dependencies:** Rasterization.
- **Integration role:** Creates subtle light/dark rhythm in vertical line.
- **Risks / study notes:** Changing band heights affects perceived bevel depth.

### [blue_listview_group_header_open_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_hot.bmp)
- **Purpose:** Hot-state tile for group-header open element.
- **Important symbols/config:** 7x7 32bpp flat alpha-blue.
- **Dependencies:** Matching SVG.
- **Integration role:** Hover feedback for “open” state.
- **Risks / study notes:** Should visually match close-hot counterpart for consistency.

### [blue_listview_group_header_open_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_hot.svg)
- **Purpose:** Vector open-hot overlay.
- **Important symbols/config:** Rect `#3096fa` opacity `0.15686`.
- **Dependencies:** SVG->BMP export.
- **Integration role:** Shared translucent hover effect.
- **Risks / study notes:** Exact opacity parity across hot assets prevents flicker between open/close visuals.

### [blue_listview_group_header_open_mixed_selection_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_mixed_selection_hot.bmp)
- **Purpose:** Open + mixed-selection + hot state tile.
- **Important symbols/config:** 7x7 32bpp flat fill.
- **Dependencies:** SVG pair.
- **Integration role:** Dedicated state slot in theme matrix.
- **Risks / study notes:** Appears identical to open-hot; maintain semantic mapping even if visuals duplicate.

### [blue_listview_group_header_open_mixed_selection_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_mixed_selection_hot.svg)
- **Purpose:** Vector for open mixed-selection hot tile.
- **Important symbols/config:** Same as open-hot (`#3096fa`, 0.15686).
- **Dependencies:** Export path.
- **Integration role:** Fills explicit mixed-selection-hot slot.
- **Risks / study notes:** Potential dedup candidate only after checking msstyles state indexing.

### [blue_listview_group_header_open_selected_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_selected_hot.bmp)
- **Purpose:** Open selected hot tile bitmap.
- **Important symbols/config:** 7x7 32bpp.
- **Dependencies:** SVG pair.
- **Integration role:** Hover state for selected open header.
- **Risks / study notes:** Another duplicate-visual candidate; semantics still matter.

### [blue_listview_group_header_open_selected_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_selected_hot.svg)
- **Purpose:** Vector selected-open hot overlay.
- **Important symbols/config:** Full rect `#3096fa` @ `0.15686`.
- **Dependencies:** Raster conversion.
- **Integration role:** Selected/open hover background.
- **Risks / study notes:** Keep naming-to-state mapping documented since visuals are shared.

### [blue_listview_group_header_open_selected_not_focused_hot.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_selected_not_focused_hot.bmp)
- **Purpose:** Open selected-not-focused hot tile bitmap.
- **Important symbols/config:** 7x7, 32bpp.
- **Dependencies:** SVG pair.
- **Integration role:** Hover feedback in unfocused selected-open state.
- **Risks / study notes:** If all open-hot variants are equal, regression risk shifts to incorrect resource binding.

### [blue_listview_group_header_open_selected_not_focused_hot.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_listview_group_header_open_selected_not_focused_hot.svg)
- **Purpose:** Vector overlay for unfocused selected-open hot state.
- **Important symbols/config:** Same `#3096fa` @ `0.15686` full rect.
- **Dependencies:** Export pipeline.
- **Integration role:** Completes exhaustive state coverage in theme tables.
- **Risks / study notes:** Candidate for generated/templated asset handling to reduce manual duplication.

### [blue_menu_bar_background.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_bar_background.bmp)
- **Purpose:** Raster texture for menu bar background.
- **Important symbols/config:** 3x50, 24bpp BMP (`bitmap:3-24` family), no alpha channel.
- **Dependencies:** `blue_menu_bar_background.svg`.
- **Integration role:** Tiled/stretched backdrop for menu bar.
- **Risks / study notes:** 24bpp assets can behave differently in alpha-compositing paths than 32bpp assets.

### [blue_menu_bar_background.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_bar_background.svg)
- **Purpose:** Vector definition of menu bar background strip.
- **Important symbols/config:** `id="bitmap:3-24"`, white main areas with `#f5f5f5` 1px-like separators at top/middle/bottom.
- **Dependencies:** 24bpp raster export.
- **Integration role:** Establishes subtle horizontal segmentation in menu bar.
- **Risks / study notes:** Band positions (`6.35`, `6.6146`) encode slice boundaries; preserve them.

### [blue_menu_bar_item.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_bar_item.bmp)
- **Purpose:** Menu bar item state atlas bitmap.
- **Important symbols/config:** 9x54, 32bpp; sparse payload with border lines for specific rows.
- **Dependencies:** `blue_menu_bar_item.svg`.
- **Integration role:** Hover/selected outlines for individual menu items.
- **Risks / study notes:** Mostly transparent atlas; accidental fill introduction would break rendering.

### [blue_menu_bar_item.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_bar_item.svg)
- **Purpose:** Vector source for menu item outlines.
- **Important symbols/config:** `bitmap:9-32`, two stroked rects (`#3096fa`, `#2979ff`) at different Y offsets; includes metadata blocks.
- **Dependencies:** SVG renderer/exporter.
- **Integration role:** Encodes at least two interaction states (likely hover/pressed).
- **Risks / study notes:** No fill, stroke-only design; stroke width changes alter effective padding.

### [blue_menu_popup_background.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_background.bmp)
- **Purpose:** Base fill color tile for popup menus.
- **Important symbols/config:** 1x1, 24bpp BMP.
- **Dependencies:** `blue_menu_popup_background.svg`.
- **Integration role:** Uniform popup background color (`#f5f5f5`).
- **Risks / study notes:** Single-pixel canonical color; any change cascades across all popups.

### [blue_menu_popup_background.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_background.svg)
- **Purpose:** Vector source for popup background tile.
- **Important symbols/config:** `bitmap:1-24`, one rect fill `#f5f5f5`.
- **Dependencies:** 24bpp export.
- **Integration role:** Simplest background source used by popup container painting.
- **Risks / study notes:** Keep this in lockstep with menu border center fill to avoid seams.

### [blue_menu_popup_borders.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_borders.bmp)
- **Purpose:** Raster 3x3 border/corner tile for popup menus.
- **Important symbols/config:** 3x3, 24bpp.
- **Dependencies:** `blue_menu_popup_borders.svg`.
- **Integration role:** Border stroke + center fill for popup frame.
- **Risks / study notes:** 3x3 assets are often 9-sliced; corner pixels must remain clean.

### [blue_menu_popup_borders.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_borders.svg)
- **Purpose:** Vector border tile for menu popup frame.
- **Important symbols/config:** `bitmap:3-24`, centered rect fill `#f5f5f5` with stroke `#aeaeae`, metadata included.
- **Dependencies:** Rasterization to 24bpp.
- **Integration role:** Defines popup edge contrast against content.
- **Risks / study notes:** Border color links visually to disabled glyph tone (`#aeaeae`); changes affect entire theme balance.

### [blue_menu_popup_check_16px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_16px.bmp)
- **Purpose:** 16px check/radio state glyph atlas bitmap.
- **Important symbols/config:** 16x64, 32bpp multi-row sprite.
- **Dependencies:** `blue_menu_popup_check_16px.svg`.
- **Integration role:** Menu item checkmarks and radio dots (enabled/disabled variants).
- **Risks / study notes:** State order mismatch would show wrong glyph (check vs radio or enabled vs disabled).

### [blue_menu_popup_check_16px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_16px.svg)
- **Purpose:** Vector master for 16px check/radio atlas.
- **Important symbols/config:** `bitmap:16-32`; 4 symbols vertically: enabled check, disabled check (`#aeaeae`), disabled radio dot (`#aeaeae`), enabled radio dot.
- **Dependencies:** Export to BMP and menu state mapping.
- **Integration role:** Core selection glyphs for popup menus at 16px size.
- **Risks / study notes:** Verify row ordering against menu part-state table before edits.

### [blue_menu_popup_check_18px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_18px.bmp)
- **Purpose:** 18px check/radio atlas bitmap.
- **Important symbols/config:** 18x72, 32bpp.
- **Dependencies:** `blue_menu_popup_check_18px.svg`.
- **Integration role:** Slightly larger DPI menu glyph set.
- **Risks / study notes:** Similar structure to 16px; consistency checks can be automated.

### [blue_menu_popup_check_18px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_18px.svg)
- **Purpose:** Vector check/radio atlas at 18px.
- **Important symbols/config:** `bitmap:18-32`; same 4-row semantic pattern as 16px.
- **Dependencies:** SVG export.
- **Integration role:** Scaled iconography while preserving state semantics.
- **Risks / study notes:** Path proportions differ from pure scale; avoid replacing with naive transform.

### [blue_menu_popup_check_25px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_25px.bmp)
- **Purpose:** 25px check/radio atlas bitmap.
- **Important symbols/config:** 25x100, 32bpp.
- **Dependencies:** `blue_menu_popup_check_25px.svg`.
- **Integration role:** High-DPI menu glyph pack.
- **Risks / study notes:** Larger glyphs make antialias differences more noticeable.

### [blue_menu_popup_check_25px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_25px.svg)
- **Purpose:** Vector check/radio atlas at 25px.
- **Important symbols/config:** `bitmap:25-32`; two check paths + two circular radio markers, disabled versions in `#aeaeae`.
- **Dependencies:** Raster pipeline.
- **Integration role:** Mid-large menu selection visuals.
- **Risks / study notes:** Ensure dot centers and check baselines line up with text metrics at this size.

### [blue_menu_popup_check_32px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_32px.bmp)
- **Purpose:** 32px check/radio atlas bitmap.
- **Important symbols/config:** 32x128, 32bpp state strip.
- **Dependencies:** `blue_menu_popup_check_32px.svg`.
- **Integration role:** Large menu icon size for high scaling scenarios.
- **Risks / study notes:** Binary file is large; prefer editing SVG source only.

### [blue_menu_popup_check_32px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_32px.svg)
- **Purpose:** Vector master at 32px.
- **Important symbols/config:** `bitmap:32-32`; consistent 4-row state pattern with disabled gray fill.
- **Dependencies:** Export tooling.
- **Integration role:** Maintains uniform check/radio behavior across DPI tiers.
- **Risks / study notes:** Any row reordering here likely breaks all larger sizes if copied downstream.

### [blue_menu_popup_check_40px.bmp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_40px.bmp)
- **Purpose:** 40px check/radio atlas bitmap.
- **Important symbols/config:** 40x160, 32bpp, biggest check icon set in this group.
- **Dependencies:** `blue_menu_popup_check_40px.svg`.
- **Integration role:** Very large UI scale support.
- **Risks / study notes:** Highest risk of misalignment with menu row height assumptions.

### [blue_menu_popup_check_40px.svg](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_40px.svg)
- **Purpose:** Vector check/radio atlas at 40px.
- **Important symbols/config:** `bitmap:40-32`; enlarged check strokes and radio circles, same enabled/disabled row semantics.
- **Dependencies:** SVG rasterization and menu-state mapper.
- **Integration role:** Final/highest DPI member of menu check/radio asset family.
- **Risks / study notes:** Confirm this size is actually referenced; unused large assets can drift silently.

