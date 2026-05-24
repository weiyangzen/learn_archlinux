# Research: sources/desktop/sddm/components/2.0/ImageButton.qml

Source group: `group-017513-8684e6cbd293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/sddm/components/2.0/Background.qml`
- **Purpose:** Thin wrapper around `Image` to act as a focusable full-surface background widget.
- **Important symbols/config:** `source`, `fillMode`, and `status` are exposed via aliases; `Image` uses `anchors.fill`, `clip`, `smooth`; `MouseArea` sets `container.focus = true` on click.
- **Dependencies:** `QtQuick 2.0` only.
- **Integration role:** Reusable theme primitive so parent QML can bind background asset and react to load status while preserving keyboard focus behavior.
- **Risks:** Click anywhere steals focus; could interfere with focused input controls if layered incorrectly.
- **Study notes:** Minimal logic; mostly an API-shaping component around built-in `Image`.

### FILE: `sources/desktop/sddm/components/2.0/Button.qml`
- **Purpose:** Custom styled button with mouse + keyboard interaction and color-state transitions.
- **Important symbols/config:** Aliases for text/font/colors and implicit size; states `disabled/active/pressed`; custom signals `pressed/released/clicked`; keyboard handling for `Space` and `Return`.
- **Dependencies:** `QtQuick 2.0`; relies on focus system (`activeFocus`) and `MouseArea`.
- **Integration role:** Shared theme button component for actions in login UI.
- **Risks:** Declares `property bool enabled` on a type (`Rectangle`) that already has `enabled`; shadowing can confuse behavior/bindings. `Return` triggers `clicked` without `pressed/released` symmetry.
- **Study notes:** State machine is straightforward; both outer and inner rectangles are color-animated for visual depth.

### FILE: `sources/desktop/sddm/components/2.0/Clock.qml`
- **Purpose:** Displays current time and date.
- **Important symbols/config:** `dateTime` updated by `Timer`; time format `"hh:mm"`; date format `Qt.DefaultLocaleLongDate`; customizable `color`, `timeFont`, `dateFont`.
- **Dependencies:** `QtQuick 2.0`, JS `Date`, Qt formatting helpers.
- **Integration role:** Read-only display widget for greeter screen.
- **Risks:** `Timer` interval is `100ms`, much more frequent than needed for minute-level display, causing unnecessary wakeups.
- **Study notes:** Can likely reduce timer to 1s (or minute boundary logic) without UX loss.

### FILE: `sources/desktop/sddm/components/2.0/ComboBox.qml`
- **Purpose:** Custom dropdown selector with keyboard/mouse/wheel navigation and animated open/close.
- **Important symbols/config:** Exposes `model`, `index`, styling colors, `rowDelegate`; emits `valueChanged(int)`; maintains `topRow.modelItem` and `listView.currentIndex`; `open/close/toggle` functions.
- **Dependencies:** `QtQuick 2.0`; assumes model items with fields used by delegate (default uses `parent.modelItem.name`).
- **Integration role:** Core selection control reused by other components (for example layout chooser).
- **Risks:** Event handling does not always set `event.accepted`; potential propagation side effects. Delegate/model shape assumptions can break with alternate models. Drop-down height scales linearly with item count (no max-height/scroll clamp at container level).
- **Study notes:** Strongly state-driven; good candidate to compare against Qt Quick Controls `ComboBox` for modernization.

### FILE: `sources/desktop/sddm/components/2.0/ImageButton.qml`
- **Purpose:** Clickable image-based button with focus/hover opacity behavior and keyboard activation.
- **Important symbols/config:** States `disabled/active/pressed`; base `opacity: 0.6` to `1.0` when active; signals `pressed/released/clicked`; `mirror: LayoutMirroring.enabled`.
- **Dependencies:** `QtQuick 2.0`; uses `MouseArea` + `Keys`.
- **Integration role:** Icon-action control (likely compact actions in greeter chrome).
- **Risks:** `enabled` shadowing risk similar to `Button.qml`; disabled state has no explicit property changes besides state name, so visual semantics depend on base opacity only.
- **Study notes:** Interaction model mirrors `Button.qml`, helpful for consistent keyboard semantics.

### FILE: `sources/desktop/sddm/components/2.0/LayoutBox.qml`
- **Purpose:** Specialized `ComboBox` for keyboard layout selection with flag + short code rendering.
- **Important symbols/config:** `model: keyboard.layouts`, `index: keyboard.currentLayout`; updates backend via `onValueChanged`; listens via `Connections` to sync UI when backend changes; custom `rowDelegate` shows flag and `shortName`.
- **Dependencies:** Inherits `ComboBox`; external `keyboard` context object; `${DATA_INSTALL_DIR}/flags/...` asset path.
- **Integration role:** Bridge between generic combobox UI and SDDM keyboard layout backend.
- **Risks:** Assumes `keyboard` object availability and model schema (`modelData.shortName`); missing flag files fall back poorly (uses `"zz"` image path).
- **Study notes:** Bidirectional sync pattern is explicit and clear for backend-driven updates.

### FILE: `sources/desktop/sddm/components/2.0/Menu.qml`
- **Purpose:** Simple animated vertical menu/list with hover highlight and selection.
- **Important symbols/config:** Aliases `model` and `index`; state `"visible"` expands height to `itemHeight * count`; `ListView` with delegate-based mouse selection.
- **Dependencies:** `QtQuick 2.0`.
- **Integration role:** Generic popup/list selector primitive.
- **Risks:** Delegate `Keys.onReturnPressed: { itemClicked(index); ... }` references `itemClicked` not declared in this file, implying runtime dependency on outer scope or potential error.
- **Study notes:** Menu visibility is controlled purely by state string, matching style used in other components.

### FILE: `sources/desktop/sddm/components/2.0/PasswordBox.qml`
- **Purpose:** Password entry wrapper over `TextBox` with Caps Lock warning icon and tooltip.
- **Important symbols/config:** Proxies styling/text aliases to inner `TextBox`; `echoMode: TextInput.Password`; `img.state` bound to `keyboard.capsLock`; fade timings `imageFadeIn/imageFadeOut`; tooltip text from `TextConstants.capslockWarning`.
- **Dependencies:** `QtQuick 2.0`; local `TextBox`, `TextConstants`; external `keyboard` object.
- **Integration role:** Login credential input component with safety hint for common password entry issue.
- **Risks:** Tooltip positioning uses `mouseX/mouseY` from local hover area and adds `img.x`; may misalign in complex transformed parents. Hard dependency on `keyboard.capsLock`.
- **Study notes:** Good example of composition: behavior is layered over a generic textbox instead of duplicating text-input styling logic.

### FILE: `sources/desktop/sddm/components/2.0/PictureBox.qml`
- **Purpose:** User tile/card showing avatar, username, optional password box, and “Press to login” affordance.
- **Important symbols/config:** Aliases `name`, `icon`, `password`; `showPassword` toggles password field visibility/height; `login()` signal fired on Enter in password box; states adjust card height (`185`/`225`).
- **Dependencies:** `QtQuick 2.0`; local `PasswordBox`.
- **Integration role:** Likely used in user chooser area of greeter.
- **Risks:** State `"active"` exists but this file doesn’t define transitions into it; parent must drive state externally. License header email appears malformed (`<...com` missing `>`), non-functional but notable.
- **Study notes:** Encapsulates per-user login UX and keeps keyboard submit close to input.

### FILE: `sources/desktop/sddm/components/2.0/TextBox.qml`
- **Purpose:** Styled single-line text input with hover/focus border feedback.
- **Important symbols/config:** Exposes colors, radius, font, text, `echoMode`; border state changes on hover/focus; click-to-focus mouse area; `TextInput.passwordCharacter` set to `●`.
- **Dependencies:** `QtQuick 2.0`.
- **Integration role:** Base input primitive reused by `PasswordBox` and potentially username fields.
- **Risks:** Both `FocusScope` and inner `TextInput` set `focus: true`; focus ownership may be surprising in complex forms. No explicit validation/input method hooks.
- **Study notes:** Clean foundational component; most higher-level input behaviors are intended to be added by wrappers like `PasswordBox`.

