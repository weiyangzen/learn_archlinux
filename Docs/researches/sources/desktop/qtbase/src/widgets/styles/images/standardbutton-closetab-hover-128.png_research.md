# Research: sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-hover-128.png

Source group: `group-014854-e4ef27cb74cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes — group-014854-e4ef27cb74cc

### `sources/desktop/qtbase/src/widgets/styles/images/refresh-24.png`
- **Purpose/role:** 24px refresh action icon for Qt Widgets style assets; used where medium toolbar/action refresh glyph is needed.
- **Key config:** PNG, `24x24`, RGBA (`IHDR ... 0x18 x 0x18, type 6`).
- **Dependencies/integration:** Loaded by style/resource lookup via fixed filename; paired with other refresh sizes for DPI/scaling choices.
- **Risks/study notes:** If edited alone, visual mismatch with `refresh-32.png` is likely; keep stroke weight and spin-arrow silhouette consistent across sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/refresh-32.png`
- **Purpose/role:** 32px refresh icon variant for larger icon contexts.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Same semantic mapping as 24px asset; selected by style/icon-size policy.
- **Risks/study notes:** Cross-size drift (contrast/detail) can make UI inconsistent on mixed-DPI displays.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-apply-128.png`
- **Purpose/role:** Large “Apply” standard button icon.
- **Key config:** PNG, `128x128`, RGBA; includes color profile metadata blocks.
- **Dependencies/integration:** Part of `standardbutton-*` family expected by style code/themes.
- **Risks/study notes:** Large-source art likely feeds downscaled variants; changing palette/shape here should be mirrored in small sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-apply-16.png`
- **Purpose/role:** Small “Apply” icon for compact dialogs/toolbars.
- **Key config:** PNG, `16x16`, RGBA; has `sRGB/gAMA/cHRM/pHYs` metadata.
- **Dependencies/integration:** Used when icon size is 16 logical px.
- **Risks/study notes:** Pixel-level readability is critical; avoid anti-aliased details that blur at 1x.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-apply-32.png`
- **Purpose/role:** Medium “Apply” icon variant.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Completes apply size set (16/32/128).
- **Risks/study notes:** Keep visual language aligned with 16px and 128px (same motif, different detail density).

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-cancel-128.png`
- **Purpose/role:** Large “Cancel” standard button icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Used by standard button icon mapping for cancel/reject actions.
- **Risks/study notes:** Semantic color cues (usually red/warm) should remain consistent with smaller cancel assets.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-cancel-16.png`
- **Purpose/role:** 16px cancel icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape metadata present.
- **Dependencies/integration:** Small-dialog/caption usage.
- **Risks/study notes:** At this size, X/stop glyph thickness must be tuned to avoid disappearing on low-contrast backgrounds.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-cancel-32.png`
- **Purpose/role:** 32px cancel icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size cancel asset in standard button set.
- **Risks/study notes:** Ensure color/shape consistency with 16/128 to avoid state confusion.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-clear-128.png`
- **Purpose/role:** Large “Clear” action icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard button clear/reset mapping.
- **Risks/study notes:** “Clear” vs “Delete/Cancel” symbolism can blur; icon semantics should stay distinct.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-clear-16.png`
- **Purpose/role:** 16px clear icon for compact UI.
- **Key config:** PNG, `16x16`, RGBA; Inkscape software tag.
- **Dependencies/integration:** Selected at small icon-size policy.
- **Risks/study notes:** Fine interior details are risky; prefer bold silhouette.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-clear-32.png`
- **Purpose/role:** 32px clear icon.
- **Key config:** PNG, `32x32`, RGBA; Inkscape tag.
- **Dependencies/integration:** Standard clear icon family member.
- **Risks/study notes:** Match motif with 16/128; avoid introducing different metaphor at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-close-128.png`
- **Purpose/role:** Large “Close” standard button icon (not tab-close state asset).
- **Key config:** PNG, `128x128`, indexed/RGBA mix depending chunk; substantial embedded image data.
- **Dependencies/integration:** Mapped via standard button “Close”.
- **Risks/study notes:** Don’t conflate with `closetab*` assets; they serve different interaction contexts/states.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-close-16.png`
- **Purpose/role:** 16px close icon.
- **Key config:** PNG, `16x16`, indexed (bit-depth 8/type 4 shown in IHDR).
- **Dependencies/integration:** Compact close button visuals in dialogs.
- **Risks/study notes:** Indexed palette can shift if re-exported; verify final palette mapping and alpha.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-close-32.png`
- **Purpose/role:** 32px close icon.
- **Key config:** PNG, `32x32`, indexed/low-bit palette form.
- **Dependencies/integration:** Mid-size close symbol.
- **Risks/study notes:** Keep edge anti-aliasing stable; indexed exports can cause jagged diagonals.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-128.png`
- **Purpose/role:** Large close-tab icon (normal state).
- **Key config:** PNG, `128x128`, RGBA; embedded ICC profile.
- **Dependencies/integration:** Tab UI uses stateful closetab set (`normal/hover/down`).
- **Risks/study notes:** State-family consistency is critical; changing one state without others breaks affordance.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-16.png`
- **Purpose/role:** 16px close-tab normal state icon.
- **Key config:** PNG, `16x16`, RGBA + ICC profile.
- **Dependencies/integration:** Small tab close button.
- **Risks/study notes:** Needs crisp hit cue at tiny size; maintain legible X.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-32.png`
- **Purpose/role:** 32px close-tab normal state icon.
- **Key config:** PNG, `32x32`, RGBA + ICC profile.
- **Dependencies/integration:** Larger tab/HiDPI mapping.
- **Risks/study notes:** Must visually interpolate between 16 and 128 versions.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-down-128.png`
- **Purpose/role:** Large close-tab **pressed/down** state icon.
- **Key config:** PNG, `128x128`, RGBA + ICC profile.
- **Dependencies/integration:** Tab close button press feedback.
- **Risks/study notes:** Pressed-state contrast delta should be clear but not look disabled.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-down-16.png`
- **Purpose/role:** 16px close-tab down state.
- **Key config:** PNG, `16x16`, RGBA + ICC profile.
- **Dependencies/integration:** Tiny-state variant in tab interactions.
- **Risks/study notes:** Subtle state shifts may disappear at 16px; test against active/inactive tab backgrounds.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-down-32.png`
- **Purpose/role:** 32px close-tab down state.
- **Key config:** PNG, `32x32`, RGBA + ICC profile.
- **Dependencies/integration:** Pressed feedback for larger close-tab controls.
- **Risks/study notes:** Ensure same state logic as 16/128 assets.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-down.svg`
- **Purpose/role:** Vector source for close-tab down state.
- **Key symbols/config:** Outer rounded rect (`stroke:#ab493f`), inner fill rect (`#b17153`), white X made from two rotated rectangles.
- **Dependencies/integration:** Likely authoring/master source for rasterized `*-down-16/32/128.png`.
- **Risks/study notes:** Edit SVG first, then regenerate all raster sizes to avoid drift.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-hover-128.png`
- **Purpose/role:** Large close-tab **hover** state.
- **Key config:** PNG, `128x128`, RGBA + ICC profile.
- **Dependencies/integration:** Hover feedback in tab close controls.
- **Risks/study notes:** Hover and down colors must remain distinguishable for accessibility.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-hover-16.png`
- **Purpose/role:** 16px hover state for close-tab.
- **Key config:** PNG, `16x16`, RGBA + ICC.
- **Dependencies/integration:** Small tab hover cue.
- **Risks/study notes:** Tiny hover differentiation can be too subtle; verify with low-vision themes.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-hover-32.png`
- **Purpose/role:** 32px hover state for close-tab.
- **Key config:** PNG, `32x32`, RGBA + ICC.
- **Dependencies/integration:** Mid-size hover state in tab strips.
- **Risks/study notes:** Must align with normal/down art direction.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab-hover.svg`
- **Purpose/role:** Vector master for close-tab hover.
- **Key symbols/config:** Similar geometry to down/normal; hover palette uses `fill:#ea8f60` and stronger border `#d73727`.
- **Dependencies/integration:** Rasterization source for hover PNG sizes.
- **Risks/study notes:** Keep node structure parallel with other states to simplify maintenance.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-closetab.svg`
- **Purpose/role:** Vector master for close-tab normal state.
- **Key symbols/config:** Rounded border + warm fill + white X; style classes `.st0/.st1` unused for key geometry (inline styles dominate).
- **Dependencies/integration:** Basis for normal-state PNG outputs.
- **Risks/study notes:** Inline style-heavy SVG can be harder to theme programmatically.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-delete-128.png`
- **Purpose/role:** Large “Delete” standard button icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard delete action mapping.
- **Risks/study notes:** Distinguish from clear/cancel icons to prevent destructive-action ambiguity.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-delete-16.png`
- **Purpose/role:** 16px delete icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape tag.
- **Dependencies/integration:** Small destructive-action icon.
- **Risks/study notes:** Tiny delete glyph must remain unmistakably destructive.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-delete-32.png`
- **Purpose/role:** 32px delete icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size delete action.
- **Risks/study notes:** Ensure red/destructive cues are consistent with 16/128.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-help-128.png`
- **Purpose/role:** Large “Help” icon (likely question-mark motif).
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard help button mapping.
- **Risks/study notes:** Help icon style should remain neutral (not warning/error-like).

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-help-16.png`
- **Purpose/role:** 16px help icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape metadata.
- **Dependencies/integration:** Compact help affordance.
- **Risks/study notes:** Micro-scale punctuation (dot/stem) can collapse; verify legibility.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-help-32.png`
- **Purpose/role:** 32px help icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size help button.
- **Risks/study notes:** Avoid introducing alternate metaphor at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-no-128.png`
- **Purpose/role:** Large “No” response icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Used with yes/no dialog button semantics.
- **Risks/study notes:** Must contrast clearly with `standardbutton-yes-*`.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-no-16.png`
- **Purpose/role:** 16px “No” icon.
- **Key config:** PNG, `16x16`, RGBA.
- **Dependencies/integration:** Small yes/no dialogs.
- **Risks/study notes:** Color and glyph must remain distinct from close/cancel at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-no-32.png`
- **Purpose/role:** 32px “No” icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size no-choice icon.
- **Risks/study notes:** Pair-check against `yes-32` to preserve semantic symmetry.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-ok-128.png`
- **Purpose/role:** Large “OK/accept” icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard accept button mapping.
- **Risks/study notes:** Keep positive/confirm visual language consistent with `yes-*` but semantically separable.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-ok-16.png`
- **Purpose/role:** 16px OK icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape tag.
- **Dependencies/integration:** Small confirm buttons.
- **Risks/study notes:** Checkmark thickness at 1x is sensitive; avoid blur.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-ok-32.png`
- **Purpose/role:** 32px OK icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size accept icon.
- **Risks/study notes:** Should scale style from 16 without becoming a different symbol.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-open-128.png`
- **Purpose/role:** Large “Open” icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard open action mapping.
- **Risks/study notes:** Typically folder/document semantics; ensure consistent metaphor across sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-open-16.png`
- **Purpose/role:** 16px open icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape tag.
- **Dependencies/integration:** Compact open actions.
- **Risks/study notes:** Detail-heavy folder shapes can muddy at 16px.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-open-32.png`
- **Purpose/role:** 32px open icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size open action icon.
- **Risks/study notes:** Preserve directionality cues (opening arrow/flap) across RTL-sensitive contexts if applicable.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-save-128.png`
- **Purpose/role:** Large “Save” icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Standard save action mapping.
- **Risks/study notes:** Classic floppy metaphor may need consistency with project-wide icon language.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-save-16.png`
- **Purpose/role:** 16px save icon.
- **Key config:** PNG, `16x16`, RGBA; Inkscape tag.
- **Dependencies/integration:** Small save buttons/menu items.
- **Risks/study notes:** Tiny notch/highlight details often disappear; validate at 100% scale.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-save-32.png`
- **Purpose/role:** 32px save icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size save icon.
- **Risks/study notes:** Should remain visually close to 16/128 family.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-yes-128.png`
- **Purpose/role:** Large “Yes” response icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Paired with `standardbutton-no-*` in confirmation dialogs.
- **Risks/study notes:** Maintain clear positive/negative pair contrast.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-yes-16.png`
- **Purpose/role:** 16px yes icon.
- **Key config:** PNG, `16x16`, RGBA.
- **Dependencies/integration:** Small yes/no dialogs.
- **Risks/study notes:** Checkmark readability and contrast are key at this size.

### `sources/desktop/qtbase/src/widgets/styles/images/standardbutton-yes-32.png`
- **Purpose/role:** 32px yes icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Mid-size affirmative icon.
- **Risks/study notes:** Pair-test against `no-32` for immediate recognition.

### `sources/desktop/qtbase/src/widgets/styles/images/stop-24.png`
- **Purpose/role:** 24px stop action icon.
- **Key config:** PNG, `24x24`, RGBA.
- **Dependencies/integration:** Action/icon-set mapping for stop controls.
- **Risks/study notes:** Stop vs cancel differentiation should remain clear.

### `sources/desktop/qtbase/src/widgets/styles/images/stop-32.png`
- **Purpose/role:** 32px stop icon.
- **Key config:** PNG, `32x32`, RGBA.
- **Dependencies/integration:** Larger stop controls.
- **Risks/study notes:** Ensure same octagon/square-stop semantics as 24px.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-contexthelp-16.png`
- **Purpose/role:** 16px titlebar context-help button glyph.
- **Key config:** PNG, indexed palette (`type 3`), compact icon optimized for window chrome.
- **Dependencies/integration:** Titlebar rendering uses filename-convention assets per DPI.
- **Risks/study notes:** Palette edits can unintentionally alter many shades; test active/inactive titlebar states.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-contexthelp-32.png`
- **Purpose/role:** 32px titlebar context-help glyph.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** HiDPI titlebar icon scaling.
- **Risks/study notes:** Keep tonality aligned with max/min/shade family.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-contexthelp-48.png`
- **Purpose/role:** 48px context-help titlebar icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Larger DPI/titlebar metrics.
- **Risks/study notes:** Ensure shape remains consistent with 16/32 versions.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-max-16.png`
- **Purpose/role:** 16px titlebar maximize glyph.
- **Key config:** PNG, low-bit indexed (`bit depth 4/type 3`).
- **Dependencies/integration:** Window decoration controls.
- **Risks/study notes:** Extremely small palette-based asset; re-export tools may break exact pixel art.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-max-32.png`
- **Purpose/role:** 32px maximize titlebar glyph.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI maximize control.
- **Risks/study notes:** Verify stroke weights match min/unshade/shade family.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-max-48.png`
- **Purpose/role:** 48px maximize titlebar glyph.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Large titlebar metric support.
- **Risks/study notes:** Family consistency across 16/32/48 is expected by theme.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-min-16.png`
- **Purpose/role:** 16px minimize glyph.
- **Key config:** PNG, RGBA.
- **Dependencies/integration:** Standard window min control rendering.
- **Risks/study notes:** Ensure baseline alignment and stroke darkness with maximize glyph.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-min-32.png`
- **Purpose/role:** 32px minimize glyph.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI titlebar control.
- **Risks/study notes:** Palette/AA differences can make min icon look lighter than max icon.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-min-48.png`
- **Purpose/role:** 48px minimize glyph.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Large titlebar size support.
- **Risks/study notes:** Keep line length/proportions aligned with smaller sizes.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-shade-16.png`
- **Purpose/role:** 16px titlebar “shade” control icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Used in platforms/themes supporting shade/unshade window operations.
- **Risks/study notes:** This control is niche; easy to regress visually if not tested on target styles.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-shade-32.png`
- **Purpose/role:** 32px shade icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI shade state.
- **Risks/study notes:** Ensure it is visually distinct from minimize.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-shade-48.png`
- **Purpose/role:** 48px shade icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Large titlebar state icon.
- **Risks/study notes:** Keep semantic parity with 16/32 versions.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-unshade-16.png`
- **Purpose/role:** 16px titlebar “unshade” icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Counterpart to shade icon in window-state toggling.
- **Risks/study notes:** Must communicate reverse action clearly; avoid near-identical pixels.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-unshade-32.png`
- **Purpose/role:** 32px unshade icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI unshade state.
- **Risks/study notes:** Validate distinctness from maximize/restore-like controls.

### `sources/desktop/qtbase/src/widgets/styles/images/titlebar-unshade-48.png`
- **Purpose/role:** 48px unshade icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Large titlebar unshade asset.
- **Risks/study notes:** Maintain icon grammar with shade family.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-128.png`
- **Purpose/role:** Large horizontal toolbar extension chevrons.
- **Key config:** PNG, `128x80`, RGBA + ICC profile.
- **Dependencies/integration:** Toolbar overflow indicators in horizontal orientation.
- **Risks/study notes:** Should match vector source `toolbar-ext-h.svg` and RTL variant family.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-16.png`
- **Purpose/role:** `16x10` horizontal toolbar extension icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Low-size overflow indicator.
- **Risks/study notes:** Small double-chevron spacing is sensitive; avoid blur.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-32.png`
- **Purpose/role:** `32x20` horizontal extension icon.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI toolbar overflow indicator.
- **Risks/study notes:** Keep geometry proportional to 8/16/128 assets.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-8.png`
- **Purpose/role:** `8x5` minimal horizontal overflow glyph.
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Baseline tiny asset likely mirrored from SVG viewport.
- **Risks/study notes:** Any anti-aliasing changes can destroy readability.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-rtl-128.png`
- **Purpose/role:** Large RTL-specific horizontal toolbar extension icon.
- **Key config:** PNG, `128x80`, RGBA + ICC profile.
- **Dependencies/integration:** Selected for right-to-left UI direction.
- **Risks/study notes:** RTL/LTR parity must be maintained; wrong assignment causes directional affordance bugs.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-rtl-16.png`
- **Purpose/role:** `16x10` RTL overflow icon.
- **Key config:** PNG, grayscale/alpha minimal format (no palette chunk shown beyond tRNS).
- **Dependencies/integration:** Small RTL toolbar overflow indicator.
- **Risks/study notes:** Different encoding path from LTR assets can hide rendering differences on some backends.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-rtl-32.png`
- **Purpose/role:** `32x20` RTL overflow icon.
- **Key config:** PNG, compact grayscale encoding.
- **Dependencies/integration:** HiDPI RTL overflow indicator.
- **Risks/study notes:** Verify visual weight against LTR sibling.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h-rtl-8.png`
- **Purpose/role:** `8x5` RTL overflow micro-icon.
- **Key config:** PNG, compact grayscale encoding.
- **Dependencies/integration:** Tiny RTL toolbar overflow mapping.
- **Risks/study notes:** Easy to regress due to very small pixel budget.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-h.svg`
- **Purpose/role:** Vector source for horizontal toolbar extension indicator.
- **Key symbols/config:** `8x5` viewport, `.st0` fill `#353637`, two right-pointing chevron paths.
- **Dependencies/integration:** Authoring source for rasterized `toolbar-ext-h-*`.
- **Risks/study notes:** If RTL variants are not auto-generated from this, manual parity maintenance is required.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-macstyle.png`
- **Purpose/role:** macOS-style toolbar extension icon (`14x10`).
- **Key config:** PNG, RGBA.
- **Dependencies/integration:** Platform/style-conditional asset likely used only for Mac style path.
- **Risks/study notes:** Needs platform-specific visual conformity; avoid reusing generic Linux/Windows glyph style here.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-macstyle@2x.png`
- **Purpose/role:** Retina (`@2x`) macstyle toolbar extension icon (`28x20`).
- **Key config:** PNG, RGBA.
- **Dependencies/integration:** High-DPI counterpart for `toolbar-ext-macstyle.png`.
- **Risks/study notes:** Must be true 2x visual, not nearest-neighbor upscale.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-v-10.png`
- **Purpose/role:** Vertical toolbar extension icon (`10x16`).
- **Key config:** PNG, indexed.
- **Dependencies/integration:** Vertical toolbar overflow cue at small size.
- **Risks/study notes:** Orientation mismatch with horizontal family is a common integration bug.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-v-20.png`
- **Purpose/role:** Vertical overflow icon (`20x32`).
- **Key config:** PNG, indexed.
- **Dependencies/integration:** HiDPI vertical toolbar indicator.
- **Risks/study notes:** Keep chevron spacing proportional to `-10` and `-80`.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-v-5.png`
- **Purpose/role:** Tiny vertical overflow glyph (`5x8`).
- **Key config:** PNG, RGBA.
- **Dependencies/integration:** Baseline micro-asset for vertical ext.
- **Risks/study notes:** Pixel-perfect edits only; vector-style anti-aliasing usually harms this size.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-v-80.png`
- **Purpose/role:** Large vertical overflow icon (`80x128`).
- **Key config:** PNG, RGBA + ICC profile.
- **Dependencies/integration:** Large-scale source/asset for vertical extension.
- **Risks/study notes:** Keep tonal consistency with horizontal family and vector source.

### `sources/desktop/qtbase/src/widgets/styles/images/toolbar-ext-v.svg`
- **Purpose/role:** Vector source for vertical toolbar extension indicator.
- **Key symbols/config:** `5x8` viewport, `.st0` fill `#353637`, two downward chevrons.
- **Dependencies/integration:** Likely source for rasterized `toolbar-ext-v-*`.
- **Risks/study notes:** If raster assets diverge from SVG, regeneration strategy should be documented.

### `sources/desktop/qtbase/src/widgets/styles/images/trash-128.png`
- **Purpose/role:** Large trash/delete-bin icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Used in delete/trash action contexts distinct from standardbutton-delete family.
- **Risks/study notes:** Ambiguity between “delete item” and “move to trash” semantics should be checked in UI usage sites.

### `sources/desktop/qtbase/src/widgets/styles/images/trash-16.png`
- **Purpose/role:** 16px trash icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Small trash action affordance.
- **Risks/study notes:** High palette complexity in tiny icon may produce noisy edges when theme composited.

### `sources/desktop/qtbase/src/widgets/styles/images/trash-32.png`
- **Purpose/role:** 32px trash icon.
- **Key config:** PNG, `32x32`, RGBA; Inkscape metadata.
- **Dependencies/integration:** Mid-size trash/delete representation.
- **Risks/study notes:** Should visually align with 16/128 trash family.

### `sources/desktop/qtbase/src/widgets/styles/images/viewdetailed-128.png`
- **Purpose/role:** Large “detailed view” mode icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** View mode toggles (list vs detailed).
- **Risks/study notes:** Must be semantically distinct from `viewlist-*`.

### `sources/desktop/qtbase/src/widgets/styles/images/viewdetailed-16.png`
- **Purpose/role:** 16px detailed-view icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Compact view-mode selector.
- **Risks/study notes:** Dense tiny-detail icons are brittle; verify recognizability.

### `sources/desktop/qtbase/src/widgets/styles/images/viewdetailed-32.png`
- **Purpose/role:** 32px detailed-view icon.
- **Key config:** PNG, indexed palette; Inkscape software chunk.
- **Dependencies/integration:** Mid-size view selector.
- **Risks/study notes:** Keep visual language synchronized with `viewlist-32`.

### `sources/desktop/qtbase/src/widgets/styles/images/viewlist-128.png`
- **Purpose/role:** Large “list view” mode icon.
- **Key config:** PNG, `128x128`, RGBA.
- **Dependencies/integration:** Paired with detailed-view icon in mode toggles.
- **Risks/study notes:** Needs clear contrast with detailed icon even in monochrome themes.

### `sources/desktop/qtbase/src/widgets/styles/images/viewlist-16.png`
- **Purpose/role:** 16px list-view icon.
- **Key config:** PNG, indexed palette.
- **Dependencies/integration:** Small view-mode controls.
- **Risks/study notes:** Grid/list line spacing may collapse at 16px; test on scaled displays.

### `sources/desktop/qtbase/src/widgets/styles/images/viewlist-32.png`
- **Purpose/role:** 32px list-view icon.
- **Key config:** PNG, indexed palette; Inkscape metadata.
- **Dependencies/integration:** Mid-size list mode indicator.
- **Risks/study notes:** Must remain stylistically parallel with `viewdetailed-32`.

### `sources/desktop/qtbase/src/widgets/styles/images/warning-128.png`
- **Purpose/role:** Large warning/alert icon.
- **Key config:** PNG, `128x128`, RGBA + ICC profile.
- **Dependencies/integration:** Generic warning visual in dialogs/messages.
- **Risks/study notes:** Color and symbol should remain consistent with vector source to avoid semantic drift.

### `sources/desktop/qtbase/src/widgets/styles/images/warning-16.png`
- **Purpose/role:** 16px warning icon.
- **Key config:** PNG, `16x16`, RGBA + ICC profile.
- **Dependencies/integration:** Small warning contexts.
- **Risks/study notes:** Exclamation mark legibility and triangle silhouette are critical at tiny size.

### `sources/desktop/qtbase/src/widgets/styles/images/warning-32.png`
- **Purpose/role:** 32px warning icon.
- **Key config:** PNG, `32x32`, RGBA + ICC profile.
- **Dependencies/integration:** Mid-size warning contexts.
- **Risks/study notes:** Keep it visually consistent with 16/128 and SVG fallback.

### `sources/desktop/qtbase/src/widgets/styles/images/warning.svg`
- **Purpose/role:** Vector master warning icon.
- **Key symbols/config:** Yellow triangle (`.st0 { fill:#FACE20; }`) with exclamation mark and circular dot; `32x32` viewBox.
- **Dependencies/integration:** Authoring source for raster warning variants; potentially used directly where SVG supported.
- **Risks/study notes:** If raster outputs differ from SVG geometry/colors, warning appearance will vary by backend/theme path.

---

## Cross-file study takeaways
- This directory is a **state/size matrix** for Qt Widgets style imagery; filename conventions are effectively API.
- Many PNGs are likely **derived artifacts** from a smaller set of SVG masters (`closetab*`, `toolbar-ext-*`, `warning.svg`), so edits should start from vector where available.
- Major risk areas are **state drift** (normal/hover/down), **size drift** (16/32/128), and **LTR/RTL mismatch** in toolbar extension assets.

