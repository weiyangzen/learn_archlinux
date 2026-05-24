# Research: sources/desktop/plasma-workspace/applets/manage-inputmethod/qml/main.qml

Source group: `group-012451-b45668cf69bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/manage-inputmethod/qml/main.qml`

### Purpose
QML `PlasmoidItem` implementing the system tray/plasmoid control for KDE virtual keyboard behavior. It exposes a single icon-button UI, updates icon/status/tooltip via QML states, and toggles virtual keyboard behavior on activation.

### Important symbols and configuration
- `Plasmoid.onActivated`: core click/activate behavior:
  - If virtual keyboard unavailable: open settings.
  - If current client lacks text-input support (`unsupportedState.when`): force keyboard activation.
  - If keyboard visible: hide it (`active = false`).
  - Else: cycle mode with `(mode + 1) % 3`.
- `settingsAction` (`PlasmaCore.Action`): opens `kcm_virtualkeyboard` via `KCMLauncher.openSystemSettings(...)`; registered as plasmoid internal `"configure"` action in `Component.onCompleted`.
- `inEmbeddedContainment`: checks containment type; used to hide status when embedded and unavailable.
- `fullRepresentation`: `Kirigami.Icon` acting as accessible button (`Accessible.*`), keyboard activation keys (`Space/Enter/Return/Select`), and mouse activation (`MouseArea`).
- Overlay emblem icon shown only in `"unavailable"` state.

### State machine
Defined `states` map backend conditions to icon/status/tooltip:
- `unavailable`
- `disabled` (`mode === Never`)
- `unsupported` (active client does not support text input)
- `visible`
- `touchOnly` (`mode === NonMouseInput` and not visible)
- `alwaysOn` (`mode === AnyInput` and not visible)

Each state sets:
- `root.Plasmoid.icon`
- `root.Plasmoid.status` (active/passive/hidden, partly influenced by `Kirigami.Settings.tabletMode`/`hasTransientTouchInput`)
- `root.toolTipSubText` (localized strings)

### Dependencies
- Qt/QML: `QtQuick`, state/property system, input handlers.
- KDE Plasma APIs:
  - `org.kde.plasma.plasmoid`
  - `org.kde.plasma.core` (`PlasmaCore.Types`, `Containment`)
  - `org.kde.plasma.workspace.keyboardlayout` (`Keyboards.KWinVirtualKeyboard`)
  - `org.kde.kcmutils` (`KCMLauncher`)
  - `org.kde.kirigami` (`Kirigami.Icon`, `Kirigami.Settings`, units)

### Integration role
Bridges Plasma UI interaction and KWin virtual keyboard backend state/mode control, while exposing configuration entry-point to System Settings. It is the user-facing toggle/cycle surface for input method behavior in panel/containment contexts.

### Risks and edge considerations
- `mode` cycling via `% 3` assumes exactly three contiguous mode values; backend enum changes could break behavior.
- Logic relies on `unsupportedState.when` from a `State` object for runtime branching; coupling behavior to state predicate can be less explicit than checking backend property directly.
- UI state depends on multiple dynamic signals (`available`, `visible`, `activeClientSupportsTextInput`, tablet/touch flags); racey transitions could cause brief icon/status mismatch.
- Embedded containment hidden/passive behavior may reduce discoverability when unavailable.

### Study notes
- Verify enum definitions (`Never`, `NonMouseInput`, `AnyInput`) and numeric ordering in `KWinVirtualKeyboard`.
- Trace `forceActivate()` and `active=false` semantics in backend to confirm expected hide/show behavior.
- Check localization domain consistency: `i18nd`/`i18ndc` use `plasma_applet_org.kde.plasma.manageinputmethod`.


