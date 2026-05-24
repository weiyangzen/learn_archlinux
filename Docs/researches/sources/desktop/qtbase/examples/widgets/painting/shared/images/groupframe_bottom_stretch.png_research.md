# Research: sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_bottom_stretch.png

Source group: `group-013666-06469618f87d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/bg_pattern.png`
- **Purpose/config/symbols/deps/integration:** 72x72, 1-bit colormap PNG; not listed in `shared.qrc` and no code reference found in `examples/widgets/painting`, so no active runtime integration via `:res/...`.
- **Risks/study notes:** Likely dead or external-only asset; verify before deletion by checking non-example consumers and historical commits.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_normal_cap_left.png`
- **Purpose/config/symbols/deps/integration:** 10x26 RGBA left cap for normal push button; loaded as `:res/images/button_normal_cap_left.png` in `ArthurStyle::drawPrimitive(PE_PanelButtonCommand)` and painted with `QPainter::drawPixmap`.
- **Risks/study notes:** Pixel seams can appear if cap/stretched middle heights diverge; keep height aligned with `button_normal_stretch.png` (26px).

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_normal_cap_right.png`
- **Purpose/config/symbols/deps/integration:** 10x26 RGBA right cap for normal push button; loaded in same `PE_PanelButtonCommand` branch for non-pressed state.
- **Risks/study notes:** Right-edge antialiasing must match middle tile to avoid visible join artifacts.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_normal_stretch.png`
- **Purpose/config/symbols/deps/integration:** 1x26 paletted strip used as repeatable center fill for normal button; tiled via `drawTiledPixmap` between left/right caps.
- **Risks/study notes:** Any palette/gradient change here impacts all button widths; test very narrow buttons.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_pressed_cap_left.png`
- **Purpose/config/symbols/deps/integration:** 17x25 RGBA left cap for pressed/on button state; selected when `State_Sunken` or `State_On`.
- **Risks/study notes:** Pressed set uses different width/height than normal set; verify vertical alignment and text baseline consistency.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_pressed_cap_right.png`
- **Purpose/config/symbols/deps/integration:** 17x25 RGBA right cap for pressed/on button state in `PE_PanelButtonCommand`.
- **Risks/study notes:** Asymmetric cap width changes content area feel; check hover overlay clipping with this state.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/button_pressed_stretch.png`
- **Purpose/config/symbols/deps/integration:** 15x25 paletted middle segment for pressed button, tiled horizontally.
- **Risks/study notes:** Non-1px stretch tile can show pattern periodicity; inspect long buttons for visible repetition.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/curve_thing_edit-6.png`
- **Purpose/config/symbols/deps/integration:** 682x614 RGB PNG; not in `shared.qrc` and no direct source reference found in this example tree.
- **Risks/study notes:** Large orphaned bitmap increases repo noise; confirm if used by docs/screenshots before cleanup.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_bottom.png`
- **Purpose/config/symbols/deps/integration:** 9x50 RGBA frame edge asset; present in `shared.qrc` but no runtime reference in current `arthurstyle.cpp`/`pathstroke.cpp`.
- **Risks/study notes:** Resource-bundled but unused; likely legacy frame skin set.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_bottomleft.png`
- **Purpose/config/symbols/deps/integration:** 49x50 RGBA bottom-left frame corner; in qrc only, no observed draw call.
- **Risks/study notes:** Keep with other `frame_*` files as a coherent set unless whole set is retired.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_bottomright.png`
- **Purpose/config/symbols/deps/integration:** 49x50 RGBA bottom-right frame corner; qrc-listed, not referenced by current code.
- **Risks/study notes:** Same latent/legacy risk profile as other `frame_*` assets.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_left.png`
- **Purpose/config/symbols/deps/integration:** 49x10 RGBA left frame strip; resource-listed only.
- **Risks/study notes:** If removed, verify no dynamic filename construction in other modules.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_right.png`
- **Purpose/config/symbols/deps/integration:** 49x10 RGBA right frame strip; no direct reference found.
- **Risks/study notes:** Paired with `frame_left`; update/remove together.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_top.png`
- **Purpose/config/symbols/deps/integration:** 9x49 gray+alpha top frame strip; only present in qrc.
- **Risks/study notes:** Grayscale+alpha suggests theme-neutral overlay; currently dormant.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_topleft.png`
- **Purpose/config/symbols/deps/integration:** 49x49 gray+alpha top-left frame corner; qrc-listed, no active draw path detected.
- **Risks/study notes:** Keep for backward compatibility unless audited globally.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/frame_topright.png`
- **Purpose/config/symbols/deps/integration:** 49x49 gray+alpha top-right frame corner; no current in-tree consumer found.
- **Risks/study notes:** Same as other dormant `frame_*` entries.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_bottom_left.png`
- **Purpose/config/symbols/deps/integration:** 14x14 RGBA bottom-left corner for custom group box frame; used in `PE_FrameGroupBox`.
- **Risks/study notes:** Must stay dimensionally compatible with edge stretch assets for seamless border join.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_bottom_right.png`
- **Purpose/config/symbols/deps/integration:** 14x14 RGBA bottom-right group frame corner used in `PE_FrameGroupBox`.
- **Risks/study notes:** Visual mismatch with bottom stretch is immediately noticeable on large group boxes.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_bottom_stretch.png`
- **Purpose/config/symbols/deps/integration:** 1x14 gray+alpha bottom border tile for group frame (`drawTiledPixmap`).
- **Risks/study notes:** 1px width tile is efficient but sensitive to gradient banding.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_left_stretch.png`
- **Purpose/config/symbols/deps/integration:** 14x1 4-bit colormap left border tile for group frame.
- **Risks/study notes:** Palette-based edge can quantize under color edits; validate against high-contrast themes.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_right_stretch.png`
- **Purpose/config/symbols/deps/integration:** 14x1 4-bit colormap right border tile for group frame.
- **Risks/study notes:** Should stay symmetrical with left tile to avoid uneven border weight.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_top_stretch.png`
- **Purpose/config/symbols/deps/integration:** 1x14 4-bit colormap top border tile for group frame.
- **Risks/study notes:** Top border interacts visually with title capsule; test with long titles.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_topleft.png`
- **Purpose/config/symbols/deps/integration:** 14x14 gray+alpha top-left group frame corner, used with clipping path in `PE_FrameGroupBox`.
- **Risks/study notes:** Rounded-corner anti-aliasing must align with clip path radius (14-based geometry).

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/groupframe_topright.png`
- **Purpose/config/symbols/deps/integration:** 14x14 RGBA top-right group frame corner used in `PE_FrameGroupBox`.
- **Risks/study notes:** Mixed color model vs top-left (RGBA vs gray+alpha) is acceptable but should be intentional.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/line_dash_dot.png`
- **Purpose/config/symbols/deps/integration:** 94x4, 2-bit colormap icon for dash-dot pen style selector in `PathStrokeControls`.
- **Risks/study notes:** UI icon only; does not define rendering logic (actual pen style is set in renderer slots).

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/line_dash_dot_dot.png`
- **Purpose/config/symbols/deps/integration:** 94x4, 2-bit colormap icon for dash-dot-dot style radio button.
- **Risks/study notes:** Keep visual language consistent with other line icons for accurate user expectation.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/line_dashed.png`
- **Purpose/config/symbols/deps/integration:** 92x4, 2-bit colormap icon for dashed style option.
- **Risks/study notes:** Width differs from some sibling icons (92 vs 94); check alignment in control layout if replaced.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/line_dotted.png`
- **Purpose/config/symbols/deps/integration:** 94x4, 2-bit colormap icon for dotted style option.
- **Risks/study notes:** Small-height icons can blur under scaling; avoid non-integer device scaling artifacts.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/line_solid.png`
- **Purpose/config/symbols/deps/integration:** 92x4, 1-bit colormap icon for solid style option.
- **Risks/study notes:** Minimal bit depth is compact; avoid adding anti-aliased grayscale without testing palette handling.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/radiobutton-off.png`
- **Purpose/config/symbols/deps/integration:** 12x14 RGBA asset, but not in `shared.qrc` and not referenced by `arthurstyle.cpp`.
- **Risks/study notes:** Naming overlap with `radiobutton_off.png` suggests legacy duplicate.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/radiobutton-on.png`
- **Purpose/config/symbols/deps/integration:** 12x14 RGBA radio glyph used for `State_Sunken` in `PE_IndicatorRadioButton` (`cached(":res/images/radiobutton-on.png")`).
- **Risks/study notes:** Hyphen/underscore variants coexist; easy to edit wrong file.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/radiobutton_off.png`
- **Purpose/config/symbols/deps/integration:** 12x14 RGBA radio glyph used for default/off state (`State_On` false and not sunken).
- **Risks/study notes:** Must stay visually consistent with `_on` and `-on` states for coherent interaction feedback.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/radiobutton_on.png`
- **Purpose/config/symbols/deps/integration:** 12x14 RGBA radio glyph used for checked/on state (`State_On` true).
- **Risks/study notes:** The style distinguishes checked vs sunken with separate files; retain both unless behavior is simplified.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/slider_bar.png`
- **Purpose/config/symbols/deps/integration:** 107x9 RGBA groove texture for custom slider in `CC_Slider`; drawn into groove rect with left/right inset.
- **Risks/study notes:** Groove draw uses fixed height assumptions (`subControlRect` sets 9px); size edits require code sync.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/slider_thumb_off.png`
- **Purpose/config/symbols/deps/integration:** 13x27 RGBA thumb variant not in qrc and not referenced by slider painting code.
- **Risks/study notes:** Likely unused alternate state; confirm intent before removal.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/slider_thumb_on.png`
- **Purpose/config/symbols/deps/integration:** 13x27 RGBA active thumb used in `CC_Slider` handle painting; code also hardcodes handle size to 13x27.
- **Risks/study notes:** Any dimension change must be mirrored in `subControlRect()` and `PM_SliderLength`.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/title_cap_left.png`
- **Purpose/config/symbols/deps/integration:** 4x18 gray+alpha left cap for group-box title capsule, used in `CC_GroupBox` and label `subControlRect`.
- **Risks/study notes:** Geometry is coupled to text width formula (`+20` padding) and `title_stretch` height.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/title_cap_right.png`
- **Purpose/config/symbols/deps/integration:** 4x18 gray+alpha right cap for group-box title capsule.
- **Risks/study notes:** Left/right cap mismatch causes obvious title pill asymmetry.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/shared/images/title_stretch.png`
- **Purpose/config/symbols/deps/integration:** 1x18, 2-bit colormap tiled center for title capsule; also used to compute frame top offset in `PE_FrameGroupBox`.
- **Risks/study notes:** Height is a key layout constant (affects label and frame offset), so changing it has broad UI impact.

