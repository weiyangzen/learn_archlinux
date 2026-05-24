# Research: sources/gaming/wine/dlls/aero.msstyles/blue_menu_popup_check_background.svg

Source group: `group-018439-c8eca5d7b8b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `blue_menu_popup_check_48px.bmp`
- Purpose/symbols: Raster sprite sheet for 48px menu check/radio glyphs (enabled + disabled states), stored as BMP (`BM`, 32-bit style payload in header dump).
- Dependencies/integration/risks/study notes: Consumed by Wine `aero.msstyles` bitmap pipeline; must stay dimension/state-aligned with `blue_menu_popup_check_48px.svg` or menu check indicators can render wrong/offset.

### `blue_menu_popup_check_48px.svg`
- Purpose/symbols: Vector source for `bitmap:48-32`; contains checkmark paths and radio-dot circles, with black enabled and `#aeaeae` disabled variants stacked vertically.
- Dependencies/integration/risks/study notes: Drives generated bitmap look for popup check/radio visuals; key risks are state ordering mistakes and color/alpha drift from Windows-like disabled styling.

### `blue_menu_popup_check_64px.bmp`
- Purpose/symbols: Raster sprite for 64px popup check/radio glyphs (paired state atlas), BMP binary counterpart to SVG.
- Dependencies/integration/risks/study notes: Loaded by msstyles bitmap resources; size/state mismatch with SVG will break high-DPI/system-size consistency.

### `blue_menu_popup_check_64px.svg`
- Purpose/symbols: `bitmap:64-32` vector atlas with larger checkmarks and radio circles; top enabled (black), lower disabled (`#aeaeae`).
- Dependencies/integration/risks/study notes: Scaled variant of 48px asset for larger menu metrics; verify stroke geometry remains crisp after rasterization.

### `blue_menu_popup_check_background.bmp`
- Purpose/symbols: Raster background strip for popup check area states.
- Dependencies/integration/risks/study notes: Should mirror `blue_menu_popup_check_background.svg`; incorrect alpha/row mapping causes wrong hover/selected background in checkbox column.

### `blue_menu_popup_check_background.svg`
- Purpose/symbols: `bitmap:7-32`; two stacked rect states: top subtle tint (`fill-opacity .05`), lower bright selection blue (`#3096fa`, near-opaque).
- Dependencies/integration/risks/study notes: Used as check-column background state atlas; state order and opacity are critical for native-like menu highlight behavior.

### `blue_menu_popup_gutter.bmp`
- Purpose/symbols: Tiny raster gutter fill tile for popup menus.
- Dependencies/integration/risks/study notes: Must match `blue_menu_popup_gutter.svg` (`3x1` light gray) to avoid seams in repeated/tiled gutter rendering.

### `blue_menu_popup_gutter.svg`
- Purpose/symbols: `bitmap:3-24`; single `#f5f5f5` rect (menu gutter background tone).
- Dependencies/integration/risks/study notes: Provides flat gutter color resource; any hue shift changes whole popup left-column appearance.

### `blue_menu_popup_item.bmp`
- Purpose/symbols: Raster strip for popup item state backgrounds.
- Dependencies/integration/risks/study notes: Paired with SVG state atlas; bad state ordering can invert selected/normal visuals.

### `blue_menu_popup_item.svg`
- Purpose/symbols: `bitmap:7-32`; includes blue selected block (`#3096fa`) plus faint neutral block (`fill-opacity .05`) for another state.
- Dependencies/integration/risks/study notes: Core menu-item background state asset; check y-segmentation carefully when mapping states in msstyles.

### `blue_menu_popup_separator.bmp`
- Purpose/symbols: Raster separator line resource for popup menus.
- Dependencies/integration/risks/study notes: Should match 1px-wide SVG with centered gray bar; off-by-one rows can make separator disappear/blurry.

### `blue_menu_popup_separator.svg`
- Purpose/symbols: `bitmap:1-32`; middle row rectangle in `#a6a6a6` (thin horizontal separator motif).
- Dependencies/integration/risks/study notes: Acts as scalable separator primitive; contrast is intentionally subtle and easy to over-darken.

### `blue_menu_popup_submenu_11px.bmp`
- Purpose/symbols: Raster submenu arrow glyph atlas at 11px size (enabled/disabled).
- Dependencies/integration/risks/study notes: Counterpart to SVG chevrons; ensure anti-aliasing survives conversion for tiny sizes.

### `blue_menu_popup_submenu_11px.svg`
- Purpose/symbols: `bitmap:11-32`; two chevron/X-like right-arrow constructions, black top and `#aeaeae` disabled bottom.
- Dependencies/integration/risks/study notes: Used for submenu indicators; small geometry is sensitive to rounding during raster export.

### `blue_menu_popup_submenu_14px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 14px.
- Dependencies/integration/risks/study notes: Must stay in sync with SVG stroke placement to avoid uneven arrow thickness.

### `blue_menu_popup_submenu_14px.svg`
- Purpose/symbols: `bitmap:14-32`; scaled submenu chevrons with enabled/disabled rows.
- Dependencies/integration/risks/study notes: Intermediate DPI size; verify proportions against 11/18/23/27/36px family for consistency.

### `blue_menu_popup_submenu_18px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 18px.
- Dependencies/integration/risks/study notes: Bitmap output for larger menus; anti-aliasing and center alignment are main quality risks.

### `blue_menu_popup_submenu_18px.svg`
- Purpose/symbols: `bitmap:18-32`; larger chevron pair, disabled row in `#aeaeae`.
- Dependencies/integration/risks/study notes: Continues same icon language; check family-wide stroke scaling behavior.

### `blue_menu_popup_submenu_23px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 23px.
- Dependencies/integration/risks/study notes: Should reflect SVG geometry exactly; mismatch gives inconsistent submenu affordance at specific menu font/metric sets.

### `blue_menu_popup_submenu_23px.svg`
- Purpose/symbols: `bitmap:23-32`; scaled chevron pair with top enabled, bottom disabled.
- Dependencies/integration/risks/study notes: Non-round size can expose rounding artifacts; inspect rasterized diagonals.

### `blue_menu_popup_submenu_27px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 27px.
- Dependencies/integration/risks/study notes: Used in larger scale menus; ensure consistent visual weight with neighboring sizes.

### `blue_menu_popup_submenu_27px.svg`
- Purpose/symbols: `bitmap:27-32`; chevron geometry scaled with disabled duplicate in gray.
- Dependencies/integration/risks/study notes: Verify vertical spacing between state rows to avoid clipping.

### `blue_menu_popup_submenu_36px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 36px.
- Dependencies/integration/risks/study notes: Largest submenu indicator in this set; raster quality and edge smoothness are key.

### `blue_menu_popup_submenu_36px.svg`
- Purpose/symbols: `bitmap:36-32`; large chevrons, enabled black and disabled gray rows.
- Dependencies/integration/risks/study notes: Reference for high-size scaling; compare with 27px to catch proportional drift.

### `blue_menu_popup_submenu_9px.bmp`
- Purpose/symbols: Raster submenu-arrow atlas at 9px (smallest variant).
- Dependencies/integration/risks/study notes: Most fragile to aliasing; must stay tightly aligned with SVG tiny-pixel geometry.

### `blue_menu_popup_submenu_9px.svg`
- Purpose/symbols: `bitmap:9-32`; compact chevrons for enabled/disabled states.
- Dependencies/integration/risks/study notes: Tiny diagonal steps are deliberate; avoid auto-smoothing that blurs intent.

### `blue_menu_system_close_11px.bmp`
- Purpose/symbols: Raster system-menu “Close” icon atlas (11px), two states stacked.
- Dependencies/integration/risks/study notes: Must match SVG `X` geometry; state inversion would show disabled icon in active context.

### `blue_menu_system_close_11px.svg`
- Purpose/symbols: `bitmap:11-32`; top black close “X”, lower `#aeaeae` disabled “X”.
- Dependencies/integration/risks/study notes: Used in system menu command glyphs; line crossing must remain centered for legibility.

### `blue_menu_system_close_14px.bmp`
- Purpose/symbols: Raster close atlas at 14px.
- Dependencies/integration/risks/study notes: Scaled variant for larger metrics; maintain identical style language to 11/17/22/28/34/44 series.

### `blue_menu_system_close_14px.svg`
- Purpose/symbols: `bitmap:14-32`; larger two-row close “X” glyphs.
- Dependencies/integration/risks/study notes: Ensure stroke scaling does not produce overweight disabled variant.

### `blue_menu_system_close_17px.bmp`
- Purpose/symbols: Raster close atlas at 17px.
- Dependencies/integration/risks/study notes: Mid-size command icon; conversion artifacts can make diagonals uneven.

### `blue_menu_system_close_17px.svg`
- Purpose/symbols: `bitmap:17-32`; two close glyphs (black + gray).
- Dependencies/integration/risks/study notes: Keep center point stable across size family for visual consistency.

### `blue_menu_system_close_22px.bmp`
- Purpose/symbols: Raster close atlas at 22px.
- Dependencies/integration/risks/study notes: Used when system menu/icon size increases; verify per-size pixel snapping.

### `blue_menu_system_close_22px.svg`
- Purpose/symbols: `bitmap:22-32`; scaled “X” glyph pair, active and disabled.
- Dependencies/integration/risks/study notes: Stroke width is larger; oversharpening can look too heavy.

### `blue_menu_system_close_28px.bmp`
- Purpose/symbols: Raster close atlas at 28px.
- Dependencies/integration/risks/study notes: Requires strict parity with SVG; spacing errors are visually obvious at this size.

### `blue_menu_system_close_28px.svg`
- Purpose/symbols: `bitmap:28-32`; two large close icons.
- Dependencies/integration/risks/study notes: Check edge anti-aliasing and state vertical separation in generated bitmaps.

### `blue_menu_system_close_34px.bmp`
- Purpose/symbols: Raster close atlas at 34px.
- Dependencies/integration/risks/study notes: Large-format icon for high scale factors; file size and render cache impact rise with these big BMPs.

### `blue_menu_system_close_34px.svg`
- Purpose/symbols: `bitmap:34-32`; extra-large close icons, enabled/disabled.
- Dependencies/integration/risks/study notes: Should remain visually matched to maximize/minimize/restore family thickness.

### `blue_menu_system_close_44px.bmp`
- Purpose/symbols: Raster close atlas at 44px (largest in set).
- Dependencies/integration/risks/study notes: High-DPI critical asset; any mismatch with vector source is very noticeable.

### `blue_menu_system_close_44px.svg`
- Purpose/symbols: `bitmap:44-32`; largest close glyph pair.
- Dependencies/integration/risks/study notes: Serves as top-end scalability reference; confirm disabled color remains readable but subdued.

### `blue_menu_system_maximize_11px.bmp`
- Purpose/symbols: Raster maximize icon atlas (11px), two states.
- Dependencies/integration/risks/study notes: Mirrors stroked square frames from SVG; line thickness must not collapse at tiny size.

### `blue_menu_system_maximize_11px.svg`
- Purpose/symbols: `bitmap:11-32`; outlined square (`stroke #000`) and disabled square (`stroke #aeaeae`) in stacked rows.
- Dependencies/integration/risks/study notes: Used for system menu “Maximize”; ensure fill stays `none` to preserve hollow look.

### `blue_menu_system_maximize_14px.bmp`
- Purpose/symbols: Raster maximize atlas at 14px.
- Dependencies/integration/risks/study notes: Must stay synchronized with vector stroke widths for crisp edges.

### `blue_menu_system_maximize_14px.svg`
- Purpose/symbols: `bitmap:14-32`; scaled outlined squares for active/disabled states.
- Dependencies/integration/risks/study notes: Mid-size template for maximize family consistency.

### `blue_menu_system_maximize_17px.bmp`
- Purpose/symbols: Raster maximize atlas at 17px.
- Dependencies/integration/risks/study notes: Sensitive to off-by-one border placement in raster output.

### `blue_menu_system_maximize_17px.svg`
- Purpose/symbols: `bitmap:17-32`; larger hollow-square maximize glyph pair.
- Dependencies/integration/risks/study notes: Check stroke joins and border uniformity across all four sides.

### `blue_menu_system_maximize_22px.bmp`
- Purpose/symbols: Raster maximize atlas at 22px.
- Dependencies/integration/risks/study notes: High-visibility at larger scales; keep border weight matched to close/minimize set.

### `blue_menu_system_maximize_22px.svg`
- Purpose/symbols: `bitmap:22-32`; active black and disabled gray outlined squares.
- Dependencies/integration/risks/study notes: Straight-edge quality depends on integer-aligned stroke conversion.

### `blue_menu_system_maximize_28px.bmp`
- Purpose/symbols: Raster maximize atlas at 28px.
- Dependencies/integration/risks/study notes: Bigger assets increase memory footprint; ensure only intended sizes are shipped.

### `blue_menu_system_maximize_28px.svg`
- Purpose/symbols: `bitmap:28-32`; large hollow-square maximize glyph pair.
- Dependencies/integration/risks/study notes: Preserve consistent inner/outer padding relative to other sizes.

### `blue_menu_system_maximize_34px.bmp`
- Purpose/symbols: Raster maximize atlas at 34px.
- Dependencies/integration/risks/study notes: Must remain geometrically centered to avoid perceived wobble in menus.

### `blue_menu_system_maximize_34px.svg`
- Purpose/symbols: `bitmap:34-32`; very large outlined square pair.
- Dependencies/integration/risks/study notes: Family reference for large-DPI maximize icon styling.

### `blue_menu_system_maximize_44px.bmp`
- Purpose/symbols: Raster maximize atlas at 44px (largest).
- Dependencies/integration/risks/study notes: Critical for highest scaling; mismatched stroke width is easy to spot.

### `blue_menu_system_maximize_44px.svg`
- Purpose/symbols: `bitmap:44-32`; largest hollow-square maximize glyphs, black and gray.
- Dependencies/integration/risks/study notes: Validate line thickness harmony with 44px close/minimize assets.

### `blue_menu_system_minimize_11px.bmp`
- Purpose/symbols: Raster minimize icon atlas (11px), two rows.
- Dependencies/integration/risks/study notes: Mirrors simple horizontal-bar SVG; tiny height bars can blur if rasterized with subpixel offsets.

### `blue_menu_system_minimize_11px.svg`
- Purpose/symbols: `bitmap:11-32`; top black horizontal bar, lower gray disabled bar.
- Dependencies/integration/risks/study notes: Minimal geometry but state placement must remain exact.

### `blue_menu_system_minimize_14px.bmp`
- Purpose/symbols: Raster minimize atlas at 14px.
- Dependencies/integration/risks/study notes: Should be faithful to vector bar widths/positions.

### `blue_menu_system_minimize_14px.svg`
- Purpose/symbols: `bitmap:14-32`; two horizontal bars (active + disabled).
- Dependencies/integration/risks/study notes: Used in larger system menu metrics; contrast tuning affects disabled discoverability.

### `blue_menu_system_minimize_17px.bmp`
- Purpose/symbols: Raster minimize atlas at 17px.
- Dependencies/integration/risks/study notes: Mid-size line thickness can appear too bold if raster export rounds up.

### `blue_menu_system_minimize_17px.svg`
- Purpose/symbols: `bitmap:17-32`; longer bars with stacked state rows.
- Dependencies/integration/risks/study notes: Keep baseline alignment consistent with maximize/restore icons.

### `blue_menu_system_minimize_22px.bmp`
- Purpose/symbols: Raster minimize atlas at 22px.
- Dependencies/integration/risks/study notes: Must remain synchronized with SVG for consistent high-scale rendering.

### `blue_menu_system_minimize_22px.svg`
- Purpose/symbols: `bitmap:22-32`; wider active/disabled bar pair.
- Dependencies/integration/risks/study notes: Straight-line asset is simple but alignment errors are immediately visible.

### `blue_menu_system_minimize_28px.bmp`
- Purpose/symbols: Raster minimize atlas at 28px.
- Dependencies/integration/risks/study notes: Larger size used at high DPI; ensure bar centering within each state slice.

### `blue_menu_system_minimize_28px.svg`
- Purpose/symbols: `bitmap:28-32`; two thick horizontal bars, black and gray.
- Dependencies/integration/risks/study notes: Maintain proportional bar thickness relative to close/maximize icons.

### `blue_menu_system_minimize_34px.bmp`
- Purpose/symbols: Raster minimize atlas at 34px.
- Dependencies/integration/risks/study notes: Large bar glyph can dominate if stroke mapping drifts from designed height.

### `blue_menu_system_minimize_34px.svg`
- Purpose/symbols: `bitmap:34-32`; large minimize bars in active/disabled rows.
- Dependencies/integration/risks/study notes: Check inter-row spacing and clipping bounds after conversion.

### `blue_menu_system_minimize_44px.bmp`
- Purpose/symbols: Raster minimize atlas at 44px (largest).
- Dependencies/integration/risks/study notes: High-DPI asset; verify antialiasing does not soften bar edges too much.

### `blue_menu_system_minimize_44px.svg`
- Purpose/symbols: `bitmap:44-32`; largest active/disabled minimize bars.
- Dependencies/integration/risks/study notes: Serves as top-scale reference for line-weight consistency in system command icons.

### `blue_menu_system_restore_11px.bmp`
- Purpose/symbols: Raster restore icon atlas at 11px (overlapping-window motif, enabled/disabled).
- Dependencies/integration/risks/study notes: More complex than maximize/minimize; easy to lose small corner/edge details in BMP conversion.

### `blue_menu_system_restore_11px.svg`
- Purpose/symbols: `bitmap:11-32`; composed of outlined small window plus top and right edge strokes, duplicated in gray for disabled state.
- Dependencies/integration/risks/study notes: Encodes “Restore” semantics (overlapped windows); keep path layering order intact to avoid broken silhouette.

### `blue_menu_system_restore_14px.bmp`
- Purpose/symbols: Raster restore icon atlas at 14px; binary counterpart of a likely same-pattern vector source (not included in this chunk).
- Dependencies/integration/risks/study notes: Integration depends on consistent two-state row layout used across system icons; key risk is verifying geometry without the matching SVG in this work item (follow-up: cross-check adjacent repository files for `blue_menu_system_restore_14px.svg`).

