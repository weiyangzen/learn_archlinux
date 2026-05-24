# Research: sources/desktop/gnome-shell/data/icons/scalable/status/keyboard-brightness-medium-symbolic.svg

Source group: `group-010212-5a5e87ee5a8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/icons/scalable/status/background-app-ghost-symbolic.svg`
- **Purpose:** Status icon for background-app indicator, drawn as a ghost-like mascot.
- **Important symbols/config:** Single `<path>` in `16x16` viewBox; hardcoded `fill="#222222"`.
- **Dependencies:** SVG renderer in GNOME Shell icon/theme pipeline; symbolic icon naming conventions.
- **Integration role:** Likely shown in quick settings/indicators when background app behavior is surfaced.
- **Risks:** Hardcoded fill can reduce automatic theme recoloring flexibility.
- **Study notes:** Geometry includes repeated rounded segments and two “eye” cutouts via path contours.

### `sources/desktop/gnome-shell/data/icons/scalable/status/check-symbolic.svg`
- **Purpose:** Generic checkmark status glyph.
- **Important symbols/config:** One path transformed via `translate(-401 -339)`; styled fill `#bebebe`; `14x14`.
- **Dependencies:** CSS-style attributes embedded inline; symbolic icon loader.
- **Integration role:** Reusable confirmation/selected-state mark in shell UI.
- **Risks:** Nonstandard coordinate offset/transform makes manual edits less intuitive.
- **Study notes:** Stroke-related style props exist but actual rendering is fill-only path.

### `sources/desktop/gnome-shell/data/icons/scalable/status/keyboard-brightness-high-symbolic.svg`
- **Purpose:** Keyboard backlight “high” level indicator.
- **Important symbols/config:** Two paths: radiating markers + keyboard bar; `16x16`.
- **Dependencies:** Semantic pairing with medium/off variants; icon lookup by `-symbolic` name.
- **Integration role:** Used in OSD/quick setting feedback for keyboard brightness.
- **Risks:** No explicit fill (inherits current color), so relies on host styling correctness.
- **Study notes:** Marker density indicates “high” intensity compared with medium/off.

### `sources/desktop/gnome-shell/data/icons/scalable/status/keyboard-brightness-medium-symbolic.svg`
- **Purpose:** Keyboard backlight “medium” level icon.
- **Important symbols/config:** Dot-style perimeter markers + keyboard base path; `16x16`.
- **Dependencies:** Shared visual language with high/off icons.
- **Integration role:** Middle state in keyboard brightness UI feedback.
- **Risks:** Subtle visual distinction from high/off can be missed at small sizes.
- **Study notes:** Uses fewer/softer surrounding markers than “high”.

### `sources/desktop/gnome-shell/data/icons/scalable/status/keyboard-brightness-off-symbolic.svg`
- **Purpose:** Keyboard backlight “off” state icon.
- **Important symbols/config:** Includes diagonal slash path and reduced-opacity elements (`fill-opacity="0.34902"`).
- **Dependencies:** State triad with high/medium; symbolic icon rendering.
- **Integration role:** Explicit disabled/off signal in brightness controls.
- **Risks:** Opacity-based semantics may look too faint on some themes/displays.
- **Study notes:** Off state is communicated by both dimming and strike-through.

### `sources/desktop/gnome-shell/data/icons/scalable/status/message-indicator-symbolic.svg`
- **Purpose:** Minimal unread/message presence indicator.
- **Important symbols/config:** Single circular path in `16x16`; fill `#241f31`.
- **Dependencies:** GNOME status icon color handling.
- **Integration role:** Dot badge style status marker.
- **Risks:** Hardcoded dark fill may clash with theme-driven recolor expectations.
- **Study notes:** Extremely simple asset; easy candidate for runtime tinting consistency checks.

### `sources/desktop/gnome-shell/data/icons/scalable/status/no-notifications-symbolic.svg`
- **Purpose:** “No notifications” bell-like indicator.
- **Important symbols/config:** Large `48x48` canvas; single complex path; `fill-opacity="0.8"`.
- **Dependencies:** Scaling down in shell contexts; symbolic naming.
- **Integration role:** Empty-notification state visualization.
- **Risks:** 48px source may lose detail when rendered at small panel sizes.
- **Study notes:** Contains bell body plus clapper/base cue in one path.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-caps-lock-symbolic.svg`
- **Purpose:** On-screen keyboard Caps Lock key icon.
- **Important symbols/config:** Arrow-up + bottom bar, single path, `24x24`.
- **Dependencies:** OSK key action mapping in GNOME Shell.
- **Integration role:** Label/icon on virtual keyboard modifier key.
- **Risks:** Minimal styling; state differentiation (active/inactive) must come from host UI, not asset.
- **Study notes:** Distinct from Shift icon by extra bottom rectangle.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-delete-symbolic.svg`
- **Purpose:** On-screen keyboard Delete/Backspace icon.
- **Important symbols/config:** Keycap outline with internal “X”; single detailed path, `24x24`.
- **Dependencies:** OSK layout/action assignment.
- **Integration role:** Visual affordance for delete action key.
- **Risks:** Dense path complexity raises edit risk for small shape regressions.
- **Study notes:** Encodes both key shape and delete mark without separate layers.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-emoji-picker-symbolic.svg`
- **Purpose:** OSK emoji picker launcher icon.
- **Important symbols/config:** Circular face with eyes/smile; single path, `24x24`.
- **Dependencies:** OSK extended panel controls.
- **Integration role:** Entry point to emoji selection in virtual keyboard.
- **Risks:** Fine facial details may blur at low DPI.
- **Study notes:** Uses concentric outline + facial primitives in one path.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-enter-symbolic.svg`
- **Purpose:** On-screen keyboard Enter/Return icon.
- **Important symbols/config:** U-turn/left arrow integrated with line-end block semantics; `24x24`.
- **Dependencies:** OSK key semantics, layout engine.
- **Integration role:** Return key representation.
- **Risks:** Directionality assumptions (LTR) could be ambiguous in some locales if not mirrored by UI logic.
- **Study notes:** Encodes both key boundary logic and arrow motion in one path.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-hide-symbolic.svg`
- **Purpose:** Hide/minimize on-screen keyboard icon.
- **Important symbols/config:** Three-path composition: key grid, keyboard frame, downward chevron; `24x24`.
- **Dependencies:** OSK controls and symbolic icon loading.
- **Integration role:** Action button to dismiss virtual keyboard.
- **Risks:** Highest path complexity in this group; prone to accidental breakage during manual edits.
- **Study notes:** Grid detail communicates “keyboard,” arrow communicates “hide.”

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-layout-symbolic.svg`
- **Purpose:** Keyboard layout/language selector icon.
- **Important symbols/config:** Globe-like meridian/parallels, single long path, `24x24`.
- **Dependencies:** OSK layout switching feature.
- **Integration role:** Indicates available keyboard layouts/input methods.
- **Risks:** Complex geometry may alias on tiny render targets.
- **Study notes:** Constructed from subdivided globe cells to imply internationalization.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-shift-symbolic.svg`
- **Purpose:** On-screen keyboard Shift key icon.
- **Important symbols/config:** Up arrow only (no bar), single path, `24x24`.
- **Dependencies:** OSK modifier key rendering.
- **Integration role:** Shift modifier representation.
- **Risks:** Could be visually close to Caps variant without contextual state styling.
- **Study notes:** Simpler than caps-lock icon by omission of lower block.

### `sources/desktop/gnome-shell/data/icons/scalable/status/osk-zwnj-symbolic.svg`
- **Purpose:** OSK key for ZWNJ (Zero Width Non-Joiner) or related script-specific separator control.
- **Important symbols/config:** Top chevron/diamond-like head plus vertical dot sequence; `24x24`.
- **Dependencies:** Locale/script-specific OSK layouts (likely complex-script input).
- **Integration role:** Specialized input key icon for non-Latin text workflows.
- **Risks:** Semantic meaning is non-obvious without localization/contextual label.
- **Study notes:** Dot chain suggests invisible-character insertion rather than printable glyph.

### `sources/desktop/gnome-shell/data/icons/scalable/status/screen-privacy-disabled-symbolic.svg`
- **Purpose:** Screen privacy feature disabled indicator.
- **Important symbols/config:** Slashed overlay plus screen outline; single path with `fill-rule="evenodd"`; `16x16`.
- **Dependencies:** Screen privacy feature toggles; paired enabled icon.
- **Integration role:** Negative state icon in panel/quick settings.
- **Risks:** Dense overlap + slash can reduce clarity at 16px.
- **Study notes:** Built as “enabled icon + strike-through” pattern.

### `sources/desktop/gnome-shell/data/icons/scalable/status/screen-privacy-symbolic.svg`
- **Purpose:** Screen privacy enabled indicator.
- **Important symbols/config:** Screen frame and masked interior diagonals; single path; `16x16`.
- **Dependencies:** Same feature toggle path as disabled variant.
- **Integration role:** Positive/privacy-active state icon.
- **Risks:** Abstract interior geometry may not be self-explanatory for new users.
- **Study notes:** Visual language matches disabled variant minus slash.

### `sources/desktop/gnome-shell/data/icons/scalable/status/switch-off-symbolic.svg`
- **Purpose:** “Power/switch off” symbolic glyph (ring form).
- **Important symbols/config:** One heavily styled path with large style payload; transform from y-offset coordinate system.
- **Dependencies:** UI that pairs on/off icons.
- **Integration role:** Represents off state in toggles or status rows.
- **Risks:** Verbose Inkscape-style metadata in `style` is noisy and harder to maintain.
- **Study notes:** Essentially concentric ring geometry; could be simplified without visual change.

### `sources/desktop/gnome-shell/data/icons/scalable/status/switch-on-symbolic.svg`
- **Purpose:** “Power/switch on” symbolic glyph (vertical bar).
- **Important symbols/config:** Full Inkscape document metadata; actual visible shape is one `<rect>` in translated layer.
- **Dependencies:** Pair with `switch-off-symbolic.svg`.
- **Integration role:** On-state complement in switch semantics.
- **Risks:** Excess editor metadata increases diff noise; easier to drift from repository style conventions.
- **Study notes:** Functional content is tiny; most file size is tooling metadata.

### `sources/desktop/gnome-shell/data/icons/scalable/status/wellbeing-symbolic.svg`
- **Purpose:** Wellbeing feature status icon (heart-like symbol + circular head marker).
- **Important symbols/config:** SPDX headers present (CC0-1.0, 2024 author); grouped paths with `fill="#222222"`; `16x16`.
- **Dependencies:** Wellbeing feature surfaces in GNOME Shell.
- **Integration role:** Branded semantic icon for digital wellbeing/time-health functionality.
- **Risks:** Hardcoded fill may limit theme-driven recolor consistency.
- **Study notes:** Only file here with explicit licensing metadata; newer asset quality and provenance are clearer.

