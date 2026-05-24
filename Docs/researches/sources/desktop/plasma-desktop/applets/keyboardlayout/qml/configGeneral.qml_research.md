# Research: sources/desktop/plasma-desktop/applets/keyboardlayout/qml/configGeneral.qml

Source group: `group-011740-b64d0cee2e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/qml/config.qml`

- **Purpose:** Declares the applet configuration model and exposes a single config page category.
- **Important symbols/config:**
  - `ConfigModel` root for the config dialog page list.
  - One `ConfigCategory`:
    - `name`: localized `"General"`.
    - `icon`: `"configure"`.
    - `source`: `"configGeneral.qml"`.
- **Dependencies:** `QtQuick`, `org.kde.plasma.configuration`.
- **Integration role:** Entry point wiring for Plasma’s config UI; routes user to the actual settings UI implemented in `configGeneral.qml`.
- **Risks:** Very low; primary risk is broken config navigation if `source` path changes or is missing.
- **Study notes:** This file is structural metadata, not behavior-heavy logic.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/qml/configGeneral.qml`

- **Purpose:** Implements the “General” settings UI for keyboard layout applet display style and links to full keyboard layout system settings.
- **Important symbols/config:**
  - `SimpleKCM` root with persisted `property int cfg_displayStyle`.
  - `KeyboardLayout { id: keyboardLayout }` provides current layout and `layoutsList`.
  - Derived readonly properties:
    - `layoutShortName` and `displayName` from `keyboardLayout.layoutsList[keyboardLayout.layout]`.
  - Three display-style radio options mapped to integer values:
    - `0`: label/text (`showLabel`).
    - `1`: flag icon (`showFlag`).
    - `2`: label over flag badge (`showLabelOverFlag`).
  - Flag resolution via `KCMKeyboard.Flags.getIcon(...)`.
  - Fallback UX when flag missing: warning emblem + “No flag available”.
  - Button launches system settings: `KCMLauncher.openSystemSettings("kcm_keyboard", "--tab=layouts")`.
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `Kirigami`, `org.kde.plasma.workspace.keyboardlayout`, `org.kde.plasma.workspace.components`, `org.kde.plasma.private.kcm_keyboard`, `org.kde.kcmutils`.
- **Integration role:** Configuration surface controlling `Plasmoid.configuration.displayStyle`, consumed by runtime UI in `main.qml`.
- **Risks:**
  - `onToggled` handlers set values unconditionally; behavior assumes `cfg_displayStyle` persistence and mutual exclusivity from `RadioButton`.
  - Runtime icon validity depends on flag availability from KCM data; fallback handles missing icons but localized text length could affect compact layouts.
  - Indexing `layoutsList[keyboardLayout.layout]` is guarded by length checks, reducing out-of-range risk.
- **Study notes:** This file encodes the display-style contract (`0/1/2`) that must stay consistent with rendering logic in `main.qml`.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/qml/main.qml`

- **Purpose:** Runtime plasmoid UI for keyboard layout switching, tooltip/context actions, and display rendering (text/flag/badge) based on configuration.
- **Important symbols/config:**
  - `PlasmoidItem` root with `signal layoutSelected(int layoutIndex)`.
  - `preferredRepresentation: fullRepresentation` and tooltip wiring.
  - `inEmbeddedContainment` computed from containment type; affects status visibility.
  - `KeyboardLayoutSwitcher` (full representation) drives layout state and names.
  - `Plasmoid.status` logic:
    - active when multiple layouts,
    - hidden in embedded containment,
    - otherwise passive.
  - `Instantiator` creates contextual actions per layout (`longName`, `shortName`, `index`), with flag icons.
  - `Connections`:
    - `layoutSelected` sets `switcher.keyboardLayout.layout`.
    - `Plasmoid.onActivated` cycles to next layout.
  - Rendering by `Plasmoid.configuration.displayStyle`:
    - `1`/`2`: flag icon visible.
    - `2`: `BadgeOverlay` text over flag (only when base text label hidden).
    - `0` or invalid flag: centered text label (`displayName || shortName`).
  - `actionTriggered(actionName)` parses numeric action IDs and emits `layoutSelected`.
- **Dependencies:** `QtQuick`, `org.kde.plasma.plasmoid`, `org.kde.plasma.core`, `org.kde.plasma.components`, `org.kde.plasma.workspace.components`, `org.kde.plasma.private.kcm_keyboard`, `Kirigami`.
- **Integration role:** Primary applet behavior and UI; consumes config from `configGeneral.qml` and keyboard data/services from workspace/KCM modules.
- **Risks:**
  - Context action cleanup uses `indexOf(object)` then `splice`; assumes object is present.
  - `parseInt(actionName)` accepts prefix-numeric strings; current NaN guard avoids obvious failure but may still parse unintended prefixes.
  - Display correctness depends on consistent meaning of `displayStyle` enum values with config UI.
- **Study notes:** Key coupling points are `displayStyle` semantics and `KCMKeyboard.Flags` icon validity; these govern fallback behavior and user-visible layout state.

