# Research: sources/desktop/qtbase/tests/manual/examples/widgets/widgets/stylesheet/images/radiobutton_unchecked_pressed.png

Source group: `group-017176-1086f70170ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `checkbox_checked.png`
- **Purpose:** Checked-state checkbox indicator asset for the Qt stylesheet manual example.
- **Important symbols/config:** PNG, ~13×13 (`IHDR`), grayscale+alpha (`color type 4`), `sBIT 8`; includes Inkscape `tEXtSoftware` metadata.
- **Dependencies / integration role:** Consumed via stylesheet image URLs (typically `QCheckBox::indicator:checked` / menu-item indicator rules) in the example bundle.
- **Risks / study notes:** Tiny raster icon; visual quality and contrast depend on DPI scaling and theme background.

### `checkbox_checked_hover.png`
- **Purpose:** Hover variant of checked checkbox indicator.
- **Important symbols/config:** PNG, ~13×13, grayscale+alpha; Inkscape metadata present.
- **Dependencies / integration role:** Paired with hover selectors (e.g., `:checked:hover`) to demonstrate state-specific styling.
- **Risks / study notes:** Must remain visually distinct from normal checked state; fragile if CSS selector precedence changes.

### `checkbox_checked_pressed.png`
- **Purpose:** Pressed/clicked variant of checked checkbox indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA (`color type 6`) instead of grayscale+alpha.
- **Dependencies / integration role:** Bound to pressed selectors (`:checked:pressed`) in stylesheet-driven state machine.
- **Risks / study notes:** Different color type from sibling files can slightly change blending behavior across render paths.

### `checkbox_unchecked.png`
- **Purpose:** Default unchecked checkbox indicator.
- **Important symbols/config:** PNG, ~13×13, grayscale+alpha.
- **Dependencies / integration role:** Baseline indicator image for unchecked state in the stylesheet example.
- **Risks / study notes:** If missing, Qt falls back to style-engine defaults, masking stylesheet regressions.

### `checkbox_unchecked_hover.png`
- **Purpose:** Hover variant of unchecked checkbox.
- **Important symbols/config:** PNG, ~13×13, grayscale+alpha.
- **Dependencies / integration role:** Used by hover selector for unchecked indicator.
- **Risks / study notes:** Hover-state deltas are subtle; accessibility contrast checks are important.

### `checkbox_unchecked_pressed.png`
- **Purpose:** Pressed variant of unchecked checkbox indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA.
- **Dependencies / integration role:** Drives pressed feedback for unchecked checkbox.
- **Risks / study notes:** State-triplet consistency (`normal/hover/pressed`) is key; mismatch causes “sticky” feel.

### `down_arrow.png`
- **Purpose:** Enabled down-arrow glyph (e.g., combo/spin controls).
- **Important symbols/config:** PNG, 7×5, low-color image with alpha.
- **Dependencies / integration role:** Referenced by stylesheet rules targeting down-arrow subcontrols.
- **Risks / study notes:** Very small size can blur under scaling; pixel alignment matters.

### `down_arrow_disabled.png`
- **Purpose:** Disabled-state down-arrow glyph.
- **Important symbols/config:** PNG, 7×5; likely dimmed palette relative to enabled arrow.
- **Dependencies / integration role:** Used by `:disabled` selectors for arrow subcontrols.
- **Risks / study notes:** Disabled cue depends on sufficient luminance difference from enabled icon.

### `frame.png`
- **Purpose:** Decorative frame/strip asset for example UI theming.
- **Important symbols/config:** PNG, 97×21, indexed color (`color type 3`) with palette (`PLTE`) and transparency table (`tRNS`).
- **Dependencies / integration role:** Likely used as border/background image in stylesheet rules.
- **Risks / study notes:** Palette-based image is compact but less flexible for recoloring than RGBA assets.

### `pagefold.png`
- **Purpose:** Main illustrative “page fold” graphic used by the style-sheet demo.
- **Important symbols/config:** PNG, 50×45, RGBA; includes Inkscape metadata.
- **Dependencies / integration role:** Supports the sample’s visual identity/screenshot composition rather than control micro-states.
- **Risks / study notes:** Larger binary asset compared with icon set; check packaging/resource paths in manual test harness.

### `pushbutton.png`
- **Purpose:** Default push-button skin.
- **Important symbols/config:** PNG, 48×19, RGBA.
- **Dependencies / integration role:** Used with button stylesheet selectors (often `border-image` with slice/stretch behavior).
- **Risks / study notes:** If slicing parameters in stylesheet and source image geometry diverge, button corners distort.

### `pushbutton_hover.png`
- **Purpose:** Hover-state push-button skin.
- **Important symbols/config:** PNG, 48×19, RGBA.
- **Dependencies / integration role:** Mapped to hover selector for interactive button feedback.
- **Risks / study notes:** Must preserve text legibility and not shift apparent button size across states.

### `pushbutton_pressed.png`
- **Purpose:** Pressed-state push-button skin.
- **Important symbols/config:** PNG, 48×19, RGBA.
- **Dependencies / integration role:** Mapped to pressed selector to show click affordance.
- **Risks / study notes:** Pressed shading should pair with content offset behavior (if any) to avoid inconsistent UX.

### `radiobutton_checked.png`
- **Purpose:** Checked-state radio indicator.
- **Important symbols/config:** PNG, ~13×13, indexed color (`PLTE` + `tRNS`).
- **Dependencies / integration role:** Used by radio indicator checked selectors in stylesheet example.
- **Risks / study notes:** Palette-based transparency edges can show halos on non-matching backgrounds.

### `radiobutton_checked_hover.png`
- **Purpose:** Hover variant of checked radio indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA.
- **Dependencies / integration role:** Drives `:checked:hover` visual state for radio controls.
- **Risks / study notes:** Mixed format family (indexed vs RGBA across states) may produce subtle anti-alias differences.

### `radiobutton_checked_pressed.png`
- **Purpose:** Pressed variant of checked radio indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA.
- **Dependencies / integration role:** Bound to pressed selector path for checked radios.
- **Risks / study notes:** Ensure consistent center-dot alignment across state assets to avoid jitter.

### `radiobutton_unchecked.png`
- **Purpose:** Default unchecked radio indicator.
- **Important symbols/config:** PNG, ~13×13, indexed color with transparency.
- **Dependencies / integration role:** Baseline radio state asset in stylesheet rules.
- **Risks / study notes:** Missing/incorrect asset can collapse visible difference between checked and unchecked states.

### `radiobutton_unchecked_hover.png`
- **Purpose:** Hover variant of unchecked radio indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA.
- **Dependencies / integration role:** Used for hover feedback on unchecked radio.
- **Risks / study notes:** Hover contrast should remain clear without looking checked.

### `radiobutton_unchecked_pressed.png`
- **Purpose:** Pressed variant of unchecked radio indicator.
- **Important symbols/config:** PNG, ~13×13, RGBA.
- **Dependencies / integration role:** Press interaction visual for unchecked radio.
- **Risks / study notes:** If selector ordering is wrong, pressed image can be shadowed by hover/default rules.

### `sizegrip.png`
- **Purpose:** Size-grip corner icon (window/dock resizing affordance).
- **Important symbols/config:** PNG, 16×16, 1-bit indexed (`bit depth 1`, `color type 3`) with minimal palette.
- **Dependencies / integration role:** Used by style rules for size-grip-like subcontrols.
- **Risks / study notes:** Extremely low color depth may look harsh on high-DPI or non-native themes.

### `spindown.png`
- **Purpose:** Default down-button image for spin controls.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Referenced by spinbox down-button/down-arrow stylesheet selectors.
- **Risks / study notes:** Must coordinate with `spinup.png` to keep vertical pair visually balanced.

### `spindown_hover.png`
- **Purpose:** Hover-state spin down-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Hover selector asset for spin down control.
- **Risks / study notes:** Hover feedback should remain subtle to avoid overwhelming tiny control area.

### `spindown_off.png`
- **Purpose:** Disabled/inactive spin down-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Applied under disabled/off-state selectors.
- **Risks / study notes:** Naming uses `off` (not `disabled`), so rule names must match file naming convention exactly.

### `spindown_pressed.png`
- **Purpose:** Pressed-state spin down-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Used during click press on spin down region.
- **Risks / study notes:** Pressed state timing is brief; visual change must be strong enough to perceive.

### `spinup.png`
- **Purpose:** Default up-button image for spin controls.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Paired with spinbox up-button selectors.
- **Risks / study notes:** Geometry should mirror down-button to avoid asymmetric control chrome.

### `spinup_hover.png`
- **Purpose:** Hover-state spin up-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Hover feedback for spin up region.
- **Risks / study notes:** Small hit target means users rely on clear hover cues for precision.

### `spinup_off.png`
- **Purpose:** Disabled/inactive spin up-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Bound to disabled/off selectors for spin up control.
- **Risks / study notes:** `off` naming again requires exact stylesheet path mapping; easy to miswire.

### `spinup_pressed.png`
- **Purpose:** Pressed-state spin up-button image.
- **Important symbols/config:** PNG, 15×11, RGBA.
- **Dependencies / integration role:** Active press feedback for increment action.
- **Risks / study notes:** Should match pressed intensity and style of `spindown_pressed.png`.

### `up_arrow.png`
- **Purpose:** Enabled up-arrow glyph.
- **Important symbols/config:** PNG, 7×5, indexed color with palette and transparency.
- **Dependencies / integration role:** Used by arrow-related selectors where an upward glyph is required.
- **Risks / study notes:** Palette-based tiny glyph can alias differently than RGBA arrow assets.

### `up_arrow_disabled.png`
- **Purpose:** Disabled-state up-arrow glyph.
- **Important symbols/config:** PNG, 7×5, low-color+alpha variant with Inkscape metadata.
- **Dependencies / integration role:** Mapped to `:disabled` arrow selector path.
- **Risks / study notes:** Disabled icon visibility can disappear on low-contrast backgrounds; verify against actual example theme.

