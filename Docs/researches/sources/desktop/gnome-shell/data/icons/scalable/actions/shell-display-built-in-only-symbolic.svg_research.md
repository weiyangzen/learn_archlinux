# Research: sources/desktop/gnome-shell/data/icons/scalable/actions/shell-display-built-in-only-symbolic.svg

Source group: `group-010211-9bd7912d5d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `accessibility-bounce-keys-symbolic.svg`
- **Purpose/role:** Animated symbolic icon for the Accessibility “Bounce Keys” toggle in GNOME Shell action/UI surfaces.
- **Key symbols/config:** Uses `gpa:*` (Grappa/GTK path animation) with `gpa:state='1'`; `path0/1` are non-initial animated stroke variants (`fade`/`animate`), `path2` is the filled steady state (`morph` transition target).
- **Dependencies/risks/study notes:** Depends on GTK symbolic SVG + `gpa` state support; hardcoded geometry is dense and hard to hand-edit; check fallback rendering if `gpa` is unsupported.

### `accessibility-high-contrast-symbolic.svg`
- **Purpose/role:** Static accessibility icon representing high-contrast mode.
- **Key symbols/config:** Single `<path>` in `viewBox="0 0 16 16"` with `fill="#222222"`; no animation/state metadata.
- **Dependencies/risks/study notes:** Standard SVG render path only; hardcoded fill may rely on preprocessing/theme normalization for recoloring consistency.

### `accessibility-keyboard-keys-symbolic.svg`
- **Purpose/role:** Icon for keyboard accessibility features (keyboard keys visual metaphor).
- **Key symbols/config:** Multiple key-cap paths grouped under `<g fill="#222222">`; secondary group uses `fill-opacity="0.34902"` for emphasis hierarchy.
- **Dependencies/risks/study notes:** Pure static SVG; opacity-based contrast could degrade in some themes/scales.

### `accessibility-large-text-symbolic.svg`
- **Purpose/role:** Icon for large text accessibility setting.
- **Key symbols/config:** Stylized “A”-like glyph as a single path; `16x16` symbolic footprint.
- **Dependencies/risks/study notes:** Static path icon; detail in inner counter may blur at tiny rasterized sizes.

### `accessibility-menu-symbolic.svg`
- **Purpose/role:** Accessibility menu entry icon (person/figure motif).
- **Key symbols/config:** One compound path with circle head + body/arms; fixed `fill="#222222"`.
- **Dependencies/risks/study notes:** Static SVG only; hardcoded color could be inconsistent if theme recoloring pipeline is bypassed.

### `accessibility-mouse-keys-symbolic.svg`
- **Purpose/role:** Animated icon for “Mouse Keys” accessibility mode.
- **Key symbols/config:** `gpa:state='1'`, `gpa:keywords` include cursor/a11y; hidden non-initial paths (`path0/1`) animate into active variant; `path2` is detailed filled final icon.
- **Dependencies/risks/study notes:** Requires GTK `gpa` state/transition handling for intended motion; geometric complexity raises maintenance cost and regression risk in manual edits.

### `accessibility-screen-reader-symbolic.svg`
- **Purpose/role:** Icon for screen reader accessibility setting.
- **Key symbols/config:** Two paths: top speech/braille-like panel with dots, lower monitor/container shape.
- **Dependencies/risks/study notes:** Static SVG; layered semantics rely on legibility at 16px, so small changes can harm recognizability.

### `accessibility-slow-keys-symbolic.svg`
- **Purpose/role:** Animated icon for “Slow Keys” accessibility option (keyboard + clock metaphor).
- **Key symbols/config:** Multi-state `gpa` icon (`path0..4`), with staged transition delays/easing and mixed stroke widths (`gpa:stroke-width='0.25 1 2'`) for animated outline to filled final state.
- **Dependencies/risks/study notes:** Strong dependency on `gpa` transition support; many timing params make behavior sensitive to renderer differences.

### `accessibility-sticky-keys-symbolic.svg`
- **Purpose/role:** Animated icon for “Sticky Keys” setting.
- **Key symbols/config:** `gpa` stateful composition with keyboard frame + sticky modifier/key-flow path; non-initial stroke/fill paths hidden by CSS, final state consolidated in `path3`.
- **Dependencies/risks/study notes:** Requires `gpa` semantics for transitions; duplicated geometry across states can drift if only one path is updated.

### `accessibility-visual-alerts-symbolic.svg`
- **Purpose/role:** Icon for visual alerts accessibility option (bell + eye cue).
- **Key symbols/config:** Two static paths in grouped fill; first path resembles notification/bell body, second overlays “eye/alert” symbol.
- **Dependencies/risks/study notes:** Static SVG; visual density may reduce clarity at low DPI.

### `accessibility-zoom-symbolic.svg`
- **Purpose/role:** Icon for accessibility zoom/magnifier feature.
- **Key symbols/config:** Single path combining magnifier circle/handle and plus sign; symbolic `16x16`.
- **Dependencies/risks/study notes:** Static; small plus sign strokes should be checked for crisp rasterization.

### `carousel-arrow-next-symbolic.svg`
- **Purpose/role:** Next-direction chevron for carousel/navigation controls.
- **Key symbols/config:** Single right-pointing arrow path with rounded geometric proportions.
- **Dependencies/risks/study notes:** Static SVG; direction-sensitive asset must pair with RTL behavior logic elsewhere.

### `carousel-arrow-previous-symbolic.svg`
- **Purpose/role:** Previous-direction counterpart of carousel arrow.
- **Key symbols/config:** Mirror geometry of “next” icon.
- **Dependencies/risks/study notes:** Static; maintain parity with next icon (stroke weight, bounds, optical centering).

### `cog-wheel-symbolic.svg`
- **Purpose/role:** Generic settings/preferences icon.
- **Key symbols/config:** Highly detailed single path for gear + inner hub; uses dark symbolic fill.
- **Dependencies/risks/study notes:** Static but complex path; edits are error-prone and can break symmetry.

### `color-pick.svg`
- **Purpose/role:** Non-symbolic color picker marker/asset (appears design-tool authored).
- **Key symbols/config:** Inkscape metadata, `mm` dimensions, blur filter (`feGaussianBlur`), layered circles/path with explicit colors (including green sample).
- **Dependencies/risks/study notes:** Depends on SVG filter support; unlike symbolic icons, this is color-fixed and style-heavy, so theme recoloring is not expected.

### `dark-mode-symbolic.svg`
- **Purpose/role:** Dark mode toggle/icon (crescent via subtraction-like shape).
- **Key symbols/config:** Single path with outer circle and clipped/offset inner circle.
- **Dependencies/risks/study notes:** Static; meaning depends on standard moon metaphor recognition.

### `group-collapse-symbolic.svg`
- **Purpose/role:** Collapse/expand-group indicator using opposing chevrons.
- **Key symbols/config:** Nested `<g>` transforms (including matrix flip) and two arrow paths; filled with `#2e3436`.
- **Dependencies/risks/study notes:** Transform-heavy structure is less readable; edits should preserve transform stack correctness.

### `notification-expand-symbolic.svg`
- **Purpose/role:** Expand indicator for notification rows/cards.
- **Key symbols/config:** Minimal inline SVG; one downward chevron path, `fill-rule="evenodd"`.
- **Dependencies/risks/study notes:** Very simple static icon; easy to reuse but sensitive to baseline alignment in UI.

### `ornament-check-symbolic.svg`
- **Purpose/role:** Checkmark ornament for selected items (menus/lists).
- **Key symbols/config:** Single check path with rounded/angled joins encoded in geometry.
- **Dependencies/risks/study notes:** Static; ensure consistent sizing with other selection ornaments.

### `ornament-dot-checked-symbolic.svg`
- **Purpose/role:** Radio-like checked ornament (dot + ring).
- **Key symbols/config:** Inner solid dot path plus outer ring path with `fill-opacity="0.2"`.
- **Dependencies/risks/study notes:** Static; opacity ring can be too faint in low-contrast themes.

### `ornament-dot-unchecked-symbolic.svg`
- **Purpose/role:** Radio-like unchecked ornament (ring only).
- **Key symbols/config:** Single ring path, semi-transparent fill.
- **Dependencies/risks/study notes:** Static; relies on contrast against varied backgrounds.

### `pointer-double-click-symbolic.svg`
- **Purpose/role:** Pointer gesture icon for double-click behavior setting/help.
- **Key symbols/config:** `20x20` path combining pointer silhouette and duplicated click-action cues.
- **Dependencies/risks/study notes:** Static; relatively dense path may lose readability at reduced scale.

### `pointer-drag-symbolic.svg`
- **Purpose/role:** Pointer drag gesture icon.
- **Key symbols/config:** Complex 20px path encoding hand/pointer + drag-state visual markers.
- **Dependencies/risks/study notes:** Static but intricate; regression risk from manual coordinate edits is high.

### `pointer-primary-click-symbolic.svg`
- **Purpose/role:** Primary-click pointer action icon.
- **Key symbols/config:** 20px pointer form with click-region emphasis.
- **Dependencies/risks/study notes:** Static; should stay visually paired with secondary-click variant.

### `pointer-secondary-click-symbolic.svg`
- **Purpose/role:** Secondary-click pointer action icon.
- **Key symbols/config:** Mirrored layout vs primary-click, preserving the same visual vocabulary.
- **Dependencies/risks/study notes:** Static; directionality mismatch is a common maintenance bug.

### `preview-close-symbolic.svg`
- **Purpose/role:** Close action for preview surfaces (larger 24px asset).
- **Key symbols/config:** Single “X” path with geometric constraints tuned for 24px.
- **Dependencies/risks/study notes:** Static; ensure this 24px asset is not accidentally substituted with 16px close icon.

### `record-screen-symbolic.svg`
- **Purpose/role:** Screen recording icon (camera + recording target).
- **Key symbols/config:** Multi-path composition: camera body/lens, side projection shape, divider bar, lower recording panel.
- **Dependencies/risks/study notes:** Static; combines two metaphors (camera + screen) so spacing consistency is important.

### `screencast-recorded-symbolic.svg`
- **Purpose/role:** Indicates completed screencast recording.
- **Key symbols/config:** Upper path group suggests existing recording content; lower/right camera-cast module indicates screencast.
- **Dependencies/risks/study notes:** Static; semantic distinction from “record-screen” and “screencast-stop” depends on subtle shape differences.

### `screencast-stop-symbolic.svg`
- **Purpose/role:** Stop button/state for screencast recording.
- **Key symbols/config:** Minimal rounded-square stop glyph inside 16x16 canvas.
- **Dependencies/risks/study notes:** Static and robust; should remain visually consistent with recording-state controls.

### `screenshooter-symbolic.svg`
- **Purpose/role:** Screenshot tool action icon.
- **Key symbols/config:** Camera-like capture box + corner guide paths (suggesting screen bounds/cropping context).
- **Dependencies/risks/study notes:** Static; icon meaning depends on relation to sibling screenshot-mode icons.

### `screenshot-recorded-symbolic.svg`
- **Purpose/role:** Indicates a screenshot has been captured/saved.
- **Key symbols/config:** Similar base camera module to `screenshooter` with additional top-state marker path and container framing.
- **Dependencies/risks/study notes:** Static; maintain consistent visual grammar across screenshot family assets.

### `screenshot-ui-area-symbolic.svg`
- **Purpose/role:** UI-mode icon for area selection screenshot.
- **Key symbols/config:** `32x32` path with corner handles and guide bars, emphasizing rectangular area cropping.
- **Dependencies/risks/study notes:** Static; larger canvas suggests use in screenshot mode picker rather than small menu rows.

### `screenshot-ui-display-symbolic.svg`
- **Purpose/role:** UI-mode icon for full-display screenshot.
- **Key symbols/config:** Monitor silhouette with stand/base, 32px viewBox.
- **Dependencies/risks/study notes:** Static; must remain distinct from window-specific capture icon.

### `screenshot-ui-show-pointer-symbolic.svg`
- **Purpose/role:** Toggle icon for “include mouse pointer” in screenshots.
- **Key symbols/config:** Pointer arrow with click/selection accent in compact 16px.
- **Dependencies/risks/study notes:** Static; thin triangular geometry can alias at non-integer scaling.

### `screenshot-ui-window-symbolic.svg`
- **Purpose/role:** UI-mode icon for window-only screenshot capture.
- **Key symbols/config:** Overlapping/stacked window frames in 32px canvas.
- **Dependencies/risks/study notes:** Static; overlap depth cue is critical for meaning.

### `shell-display-built-in-only-symbolic.svg`
- **Purpose/role:** Display configuration mode: built-in display only.
- **Key symbols/config:** Two-monitor metaphor with one emphasized and one faded (`fill-opacity="0.2"`) to indicate disabled/secondary display.
- **Dependencies/risks/study notes:** Static; semantic relies on contrast layering, so theme/background interplay matters.

### `shell-display-extend-all-symbolic.svg`
- **Purpose/role:** Display mode: extend across all displays.
- **Key symbols/config:** Two monitor blocks both rendered as active (no faded-disabled counterpart).
- **Dependencies/risks/study notes:** Static; maintain parity with other `shell-display-*` icons for quick mode differentiation.

### `shell-display-external-only-symbolic.svg`
- **Purpose/role:** Display mode: external monitor only.
- **Key symbols/config:** Inverse emphasis vs built-in-only: external display drawn strongly, built-in device is faded via low-opacity path.
- **Dependencies/risks/study notes:** Static; easy to confuse with built-in-only if opacity levels are modified.

### `shell-display-mirror-symbolic.svg`
- **Purpose/role:** Display mode: mirrored displays.
- **Key symbols/config:** Large shared display frame + centered triangular marker implying mirrored output/state indicator.
- **Dependencies/risks/study notes:** Static; atypical marker shape should be validated for user comprehension.

### `shell-focus-app-grid-symbolic.svg`
- **Purpose/role:** Focus/navigation icon for app grid in shell overview/tutorial contexts.
- **Key symbols/config:** 3x3 circle matrix in 32px canvas.
- **Dependencies/risks/study notes:** Static; very clear metaphor, low maintenance risk.

### `shell-focus-dash-symbolic-rtl.svg`
- **Purpose/role:** RTL-specific focus hint for Dash area.
- **Key symbols/config:** Frame path mirrored for RTL layout; shaded focus region on right side (`fill-opacity="0.2"`).
- **Dependencies/risks/study notes:** Static; must stay synchronized with LTR counterpart geometry and semantics.

### `shell-focus-dash-symbolic.svg`
- **Purpose/role:** LTR focus hint for Dash area.
- **Key symbols/config:** Same structure as RTL variant, with shaded dash region on left.
- **Dependencies/risks/study notes:** Static; drift between LTR/RTL files is a key localization maintenance risk.

### `shell-focus-desktop-symbolic-rtl.svg`
- **Purpose/role:** RTL desktop-focus guidance icon.
- **Key symbols/config:** Desktop frame plus right-side column indicators (three small rounded squares) in low-opacity group.
- **Dependencies/risks/study notes:** Static; right-side marker placement is direction-sensitive and must match UX text direction.

### `shell-focus-desktop-symbolic.svg`
- **Purpose/role:** LTR desktop-focus guidance icon.
- **Key symbols/config:** Same as RTL but with left-side indicator column.
- **Dependencies/risks/study notes:** Static; ensure parity with RTL to avoid inconsistent onboarding visuals.

### `shell-focus-search-symbolic.svg`
- **Purpose/role:** Focus icon for search entry/area in shell overview.
- **Key symbols/config:** Large magnifier shape and diagonal handle in 32px canvas.
- **Dependencies/risks/study notes:** Static; includes tiny path quirk around handle join, so edits should preserve smooth contour.

### `shell-focus-top-bar-symbolic-rtl.svg`
- **Purpose/role:** RTL focus hint for top bar.
- **Key symbols/config:** Top-bar frame with status widgets mirrored; subtle low-opacity subpath for one indicator segment.
- **Dependencies/risks/study notes:** Static; directionality and spacing should mirror LTR counterpart exactly.

### `shell-focus-top-bar-symbolic.svg`
- **Purpose/role:** LTR focus hint for top bar.
- **Key symbols/config:** Matching structure to RTL with widgets positioned for LTR interpretation.
- **Dependencies/risks/study notes:** Static; paired-asset maintenance (LTR/RTL) is the primary integration risk.

### `shell-focus-windows-symbolic.svg`
- **Purpose/role:** Focus icon for window selection/management area.
- **Key symbols/config:** Two overlapping window frames (foreground/background) encoded in one path.
- **Dependencies/risks/study notes:** Static; distinction between active and background windows depends on proportion/offset, so small coordinate changes can reduce clarity.

