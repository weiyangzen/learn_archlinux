# Research: sources/desktop/plasma-desktop/applets/window-list/ConfigGeneral.qml

Source group: `group-011764-3cd9031e1007`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/window-list/CMakeLists.txt`
- **Purpose**: Registers the `org.kde.plasma.windowlist` applet and its QML/resources with Plasma build tooling.
- **Important symbols/config**: `plasma_add_applet(...)`, `QML_SOURCES` (`ConfigGeneral.qml`, `config.qml`, `main.qml`, `MenuButton.qml`), `RESOURCES` (`main.xml`), `GENERATE_APPLET_CLASS`.
- **Dependencies**: KDE Plasma CMake macros (`plasma_add_applet`), generated applet class machinery.
- **Integration role**: Build-time entrypoint that wires runtime assets into the applet package/plugin.
- **Risks**: Missing/renamed QML/XML files will fail build or package runtime assets incorrectly.
- **Study notes**: Confirm `metadata.json` + QML entrypoints align with generated plugin packaging expectations.

### `sources/desktop/plasma-desktop/applets/window-list/ConfigGeneral.qml`
- **Purpose**: Configuration UI for applet behavior (display mode, hover-open behavior, task filtering, sorting).
- **Important symbols/config**:
  - Config bindings: `cfg_showText`, `cfg_showIcon`, `cfg_openOnHover`, `cfg_hoverOpenDelay`, `cfg_sortingStrategy`, and filter toggles.
  - Display mode `ComboBox` maps 3 UI modes to `showIcon/showText` state and self-heals invalid state.
  - Hover delay `SpinBox` (0–1000 ms, step 50) with localized text conversion.
  - Sorting selector maps to `TaskManager.TasksModel.Sort*` enum values.
- **Dependencies**: `org.kde.kcmutils` (`KCM.SimpleKCM`), `Kirigami`, `QtQuick.Controls`, `org.kde.taskmanager`, `Plasmoid.configuration`.
- **Integration role**: Writes user preferences consumed directly in `main.qml` task model and compact/full UI logic.
- **Risks**:
  - Enum/default mismatch risk if `TaskManager` sort constants change.
  - `ComboBox` initialization depends on two-flag consistency (`showIcon/showText`), though fallback exists.
- **Study notes**: Verify all properties here are defined in `main.xml` and used in `main.qml`.

### `sources/desktop/plasma-desktop/applets/window-list/MenuButton.qml`
- **Purpose**: Custom compact-representation button showing active app icon/text with themed menubar visuals.
- **Important symbols/config**:
  - Extends `AbstractButton`, with `iconSource` alias workaround for `QIcon` compatibility.
  - Uses `KSvg.FrameSvgItem` states (`normal`, `hover`, `pressed`) from `widgets/menubaritem`.
  - Icon visibility gated by form factor and `Plasmoid.configuration.showIcon`; text gated by horizontal form factor + `showText`.
  - Fallback icon: `"preferences-system-windows"` when app icon invalid.
- **Dependencies**: Qt Quick Controls, `Kirigami`, `KSvg`, `PlasmaCore`, `Plasmoid.configuration`.
- **Integration role**: Used by `main.qml` as `compactRepresentation` to unify look/behavior with panel button semantics.
- **Risks**: Theme asset dependency (`widgets/menubaritem`) may affect rendering if missing/incompatible theme.
- **Study notes**: Check mnemonic/accessible text flow with dynamic label updates from `main.qml`.

### `sources/desktop/plasma-desktop/applets/window-list/Messages.sh`
- **Purpose**: Extraction script for translatable strings into POT.
- **Important symbols/config**: `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; output pot file `plasma_applet_org.kde.plasma.windowlist.pot`.
- **Dependencies**: Translation tooling environment variables (`XGETTEXT`, `podir`), shell `find`.
- **Integration role**: L10n pipeline support for applet UI text.
- **Risks**: Filename glob/find behavior can miss files if extensions or layout change.
- **Study notes**: Consistency check with actual source types in this applet (primarily QML).

### `sources/desktop/plasma-desktop/applets/window-list/config.qml`
- **Purpose**: Declares applet config dialog categories/pages.
- **Important symbols/config**: `ConfigModel` with one `ConfigCategory` named “General”, icon `preferences-desktop-plasma`, source `ConfigGeneral.qml`.
- **Dependencies**: `org.kde.plasma.configuration`, translation function `i18nc`.
- **Integration role**: Connects applet settings dialog to `ConfigGeneral.qml`.
- **Risks**: Misnamed `source` breaks config page loading.
- **Study notes**: Single-category config; easy extension point if new settings pages are added later.

### `sources/desktop/plasma-desktop/applets/window-list/main.qml`
- **Purpose**: Core applet runtime UI/logic: task listing popup + compact button behavior.
- **Important symbols/config**:
  - `PlasmoidItem` with `compactRepresentation` (`MenuButton`) and `fullRepresentation` (`ListView` component).
  - `TaskManager.TasksModel` configured by `Plasmoid.configuration`:
    - `sortMode`, desktop/screen/activity/minimized filters.
  - Dynamic width logic: `updateLongestWindowTitle()` computes `fullRepresentationDynamicWidth` from `TextMetrics`.
  - Popup list behavior: keyboard activation (`Enter/Return`), navigation wrap, highlight, section headers for sort-by-desktop/activity.
  - `windowListButton`: remembers `lastActiveTaskName/Icon`, toggles expanded state, hover-open timer (`hoverOpenDelay`, `openOnHover`).
  - Empty-state handling:
    - In panel: synthetic `noWindowModel`.
    - On desktop: `Kirigami.PlaceholderMessage`.
- **Dependencies**: `TaskManager` models/info (`TasksModel`, `VirtualDesktopInfo`, `ActivityInfo`), `Kirigami`, Plasma components/extras, `Plasmoid.configuration`, `MenuButton.qml`.
- **Integration role**: Central integration point connecting config, task backend, compact/full UI, accessibility/interaction.
- **Risks**:
  - `filterNotMinimized` paired with config name `showOnlyMinimized` is semantically easy to misread; verify intended polarity.
  - Width calculation tied to current model contents; frequent resets/large models may affect responsiveness.
  - Section header role names (`"VirtualDesktops"`, `"Activities"`) are stringly-typed expectations.
- **Study notes**: High-value area for behavior tests: sorting/filter combinations, hover-open timing, and panel-vs-desktop mode differences.

### `sources/desktop/plasma-desktop/applets/window-list/main.xml`
- **Purpose**: KConfig schema for persistent applet settings.
- **Important symbols/config**:
  - Boolean entries for scope filters (`showOnlyCurrentScreen/Desktop/Activity`, `showOnlyMinimized`).
  - Display/interaction entries: `showText`, `showIcon`, `openOnHover`, `hoverOpenDelay`.
  - Enum `sortingStrategy` with `TaskManager.TasksModel` choices (`SortDisabled`, `SortManual`, `SortAlpha`, `SortVirtualDesktop`, `SortActivity`, `SortLastActivated`, `SortWindowPositionHorizontal`), default `SortVirtualDesktop`.
- **Dependencies**: KDE `kcfg` schema and runtime config binding into `Plasmoid.configuration`.
- **Integration role**: Source of truth for settings consumed in `ConfigGeneral.qml` and `main.qml`.
- **Risks**:
  - Typo in label text (“minmized”) indicates minor quality issue in translatable string context.
  - Enum list includes `SortManual`, but config UI model in `ConfigGeneral.qml` does not expose it.
- **Study notes**: Validate default sort behavior matches UI expectations and migration compatibility across versions.

### `sources/desktop/plasma-desktop/applets/window-list/metadata.json`
- **Purpose**: Plasma plugin metadata (identity, i18n name/description, category, API constraints).
- **Important symbols/config**:
  - Plugin identity: `"Name": "Window List"`, category `"Windows and Tasks"`, icon `"preferences-system-windows"`.
  - API compatibility: `"X-Plasma-API-Minimum-Version": "6.0"`.
  - Capability declaration: `"X-Plasma-Provides": ["org.kde.plasma.multitasking"]`.
  - Support links: `BugReportUrl`, `Website`; license and localized strings.
- **Dependencies**: Plasma plugin loader expects this metadata shape/keys.
- **Integration role**: Discovery/install-time metadata used by Plasma shell and widget browser.
- **Risks**: Metadata drift (IDs/capabilities/version) can break discoverability or compatibility gating.
- **Study notes**: Ensure plugin ID in build/packaging paths (`org.kde.plasma.windowlist`) remains consistent with metadata and install layout.

