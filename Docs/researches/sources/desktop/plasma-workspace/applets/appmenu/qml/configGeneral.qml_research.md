# Research: sources/desktop/plasma-workspace/applets/appmenu/qml/configGeneral.qml

Source group: `group-012428-77ab80f3ea19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/appmenu/qml/MenuDelegate.qml`

- **Purpose**: Defines one top-level app menu button delegate (e.g., per menu title) with KDE-themed visuals and activation behavior aligned with native `QMenu` press-to-open semantics.
- **Important symbols/configuration**:
  - `property bool menuIsOpen`: external state hint used to adjust hover behavior.
  - `signal activated()`: unified event emitted on press and some hover transitions.
  - `enum State { Rest, Hover, Down }` + `menuState`: drives background prefix (`normal`/`hover`/`pressed`).
  - `onPressed: activated()` and `onHoveredChanged`: input handling with explicit workaround notes for X11 hover delivery issues while menu grabs pointer.
  - `Kirigami.MnemonicData.*`: mnemonic/accelerator support on label text.
- **Dependencies**:
  - Qt Quick Controls `AbstractButton`.
  - KDE UI modules: `KSvg.FrameSvgItem`, `PC3.Label`, `Kirigami` theme/mnemonics.
  - Uses `i18nc` for accessibility description.
- **Integration role**: Instantiated by `main.qml` `Repeater` as `MenuDelegate`; its `activated` triggers `Plasmoid.trigger(this, index)`.
- **Risks/edge cases**:
  - Hover logic is intentionally unreliable during open menu grab and depends on external `requestActivateIndex` routing.
  - State correctness depends on `menuIsOpen` and `down` being synchronized by parent.
- **Study notes**:
  - This file is primarily interaction polish and theme mapping; behavioral correctness mostly depends on parent signal wiring in `main.qml`.

---

### `sources/desktop/plasma-workspace/applets/appmenu/qml/config.qml`

- **Purpose**: Declares plasmoid configuration categories; currently a single “Appearance” category.
- **Important symbols/configuration**:
  - `ConfigModel` with one `ConfigCategory`.
  - `source: "configGeneral.qml"` links category UI.
- **Dependencies**:
  - `org.kde.plasma.configuration` config framework.
  - Translation helper `i18n(...)`.
- **Integration role**: Entry point for applet settings dialog structure.
- **Risks/edge cases**:
  - Minimal logic; main risk is stale `source` path/name mismatch if UI file changes.
- **Study notes**:
  - This is a thin registry layer; real options live in `configGeneral.qml`.

---

### `sources/desktop/plasma-workspace/applets/appmenu/qml/configGeneral.qml`

- **Purpose**: Implements appearance-related settings UI for appmenu plasmoid behavior.
- **Important symbols/configuration**:
  - `property alias cfg_compactView`: bound to first radio button checked state.
  - `property alias cfg_allScreens`: bound to checkbox checked state.
  - Two radio buttons represent compact single-button vs full menu strip.
  - `fullViewRadioButton.checked: !compactViewRadioButton.checked` enforces mutual exclusivity.
- **Dependencies**:
  - `KCM.SimpleKCM` container from `org.kde.kcmutils`.
  - Kirigami form layout + QtQuick controls.
  - `org.kde.plasma.plasmoid` for config key naming conventions (`cfg_*`).
- **Integration role**: Provides persisted config keys consumed by `main.qml` (`Plasmoid.configuration.compactView`, `allScreens`).
- **Risks/edge cases**:
  - Inverse binding for full view depends on compact view as source of truth; acceptable but asymmetric.
- **Study notes**:
  - Config key names align directly with runtime properties; good place to trace behavior toggles.

---

### `sources/desktop/plasma-workspace/applets/appmenu/qml/main.qml`

- **Purpose**: Primary applet implementation selecting compact/full representations, binding to app menu model, and routing activation events.
- **Important symbols/configuration**:
  - `readonly property bool view: Plasmoid.configuration.compactView` and `onViewChanged => Plasmoid.view = view`.
  - `preferredRepresentation`: switches between compact icon button and full menu strip.
  - `compactRepresentation`: custom `ToolButton` workaround to expose disabled-icon behavior.
  - `fullRepresentation` `GridLayout`:
    - Computes `Plasmoid.status` (active/hidden/needs-attention).
    - Exposes `buttonGrid` via `Binding` on `Plasmoid`.
    - `Connections` handle `Plasmoid.requestActivateIndex(index)` and generic `Plasmoid.activated()`.
    - `Repeater` over `appMenuModel` creates `MenuDelegate` per menu entry.
  - `AppMenuModel`:
    - Configured with containment status, screen geometry, `allScreens`.
    - Forwards `onRequestActivateIndex` to `Plasmoid.requestActivateIndex(index)`.
    - Registers itself as `Plasmoid.model` on completion.
- **Dependencies**:
  - Qt Quick, Layouts, QtQml `Binding`.
  - KDE Plasma/Kirigami components and keyboard indicator module.
  - Local plugin import `plasma.applet.org.kde.plasma.appmenu` (for `AppMenuModel`).
  - Local `MenuDelegate.qml`.
- **Integration role**:
  - Central orchestrator between Plasma shell (`Plasmoid` API), model (`AppMenuModel`), and view delegates.
  - Implements keyboard mnemonic visibility (`Alt` state) and interaction forwarding to underlying menu system via `Plasmoid.trigger`.
- **Risks/edge cases**:
  - Multiple cross-object signals (`requestActivateIndex`, `activated`, `trigger`) create coupling; regressions likely if naming/contracts change in C++ side.
  - Status logic can hide the applet when no buttons unless compact mode is enabled; behavior is intentional but easy to misread.
  - Uses Qt6 import-order workaround comment for `Binding.restoreMode`; fragile if framework behavior changes.
- **Study notes**:
  - Best trace path for interaction bugs: `MenuDelegate.onActivated` -> `Plasmoid.trigger` and model callback `onRequestActivateIndex`.
  - Best trace path for visibility/config bugs: `cfg_*` in `configGeneral.qml` -> `Plasmoid.configuration.*` in this file -> representation/status branches.

