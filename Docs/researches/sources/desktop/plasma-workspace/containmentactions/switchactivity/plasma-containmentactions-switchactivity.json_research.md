# Research: sources/desktop/plasma-workspace/containmentactions/switchactivity/plasma-containmentactions-switchactivity.json

Source group: `group-012513-a63884c06209`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchactivity/CMakeLists.txt`

- **Purpose**: Builds and installs a Plasma containment action plugin named `plasma_containmentactions_switchactivity`.
- **Important symbols/config**:
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "plasma/containmentactions")` registers it in Plasma’s containment-actions plugin namespace.
  - `OUTPUT_NAME switchactivity` controls produced plugin artifact name.
  - `SOURCES switch.cpp switch.h` defines implementation units.
- **Dependencies**:
  - `Qt::Widgets` (QAction/UI objects)
  - `Plasma::Plasma` (ContainmentActions base/plugin integration)
  - `KF6::KIOCore`
  - `Plasma::Activities` (activity consumer/controller APIs)
  - `PW::KWorkspace`
- **Integration role**: Connects this module into Plasma’s plugin loading path so containment context actions can discover “Switch Activity.”
- **Risks**:
  - Link-time/runtime mismatch if Plasma Activities or KWorkspace ABI changes.
  - Plugin namespace/output naming must stay aligned with metadata/loader expectations.
- **Study notes**: This file defines module boundaries and runtime discoverability more than behavior.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchactivity/Messages.sh`

- **Purpose**: Extracts translatable strings from `*.cpp` into a POT template.
- **Important symbols/config**:
  - `$XGETTEXT *.cpp -o $podir/plasma_containmentactions_switchactivity.pot`
- **Dependencies**:
  - Translation tooling environment (`XGETTEXT`, `podir`) from KDE i18n pipeline.
- **Integration role**: Feeds localization workflow so UI text in this plugin is translatable.
- **Risks**:
  - Only scans `.cpp`; strings in JSON metadata use separate KDE metadata localization flows.
  - Environment-variable dependence can break extraction in non-standard build envs.
- **Study notes**: Minimal but important for keeping plugin text synchronized with l10n updates.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchactivity/plasma-containmentactions-switchactivity.json`

- **Purpose**: KPlugin metadata for the plugin, especially user-visible localized name.
- **Important symbols/config**:
  - Top-level `KPlugin.Name` with many locale keys (`Name[xx]`).
  - Canonical English name: `"Switch Activity"`.
- **Dependencies**:
  - KDE plugin metadata parser (`KPlugin` ecosystem).
- **Integration role**: Supplies display name shown by plugin consumers/config UIs and supports broad localization.
- **Risks**:
  - Metadata/file-name mismatch would break discovery or display.
  - Translation drift can create inconsistent naming across locales.
- **Study notes**: No behavior here; purely identity/localization contract for runtime/plugin UI.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchactivity/switch.cpp`

- **Purpose**: Implements activity-switching containment actions and context menu generation.
- **Important symbols/config**:
  - `SwitchActivity::makeMenu()` rebuilds `QAction` list from `m_consumer.activities()`.
  - `KActivities::Info` provides per-activity icon/name.
  - Current activity action gets bold font.
  - `switchTo(QAction*)` sets current activity via `m_controller.setCurrentActivity(...)`.
  - `performNextAction()` / `performPreviousAction()` cycle through activity list.
  - `K_PLUGIN_CLASS_WITH_JSON(...)` registers class with plugin metadata file.
- **Dependencies**:
  - Qt actions/signals/lambdas (`QAction`, `connect`, `QFont`).
  - Plasma containment action framework.
  - KActivities consumer/controller/info APIs.
- **Integration role**: Core runtime behavior used when user invokes containment action menu or next/previous shortcuts.
- **Risks**:
  - `performNextAction()` and `performPreviousAction()` do modulo by `activities.size()` without empty-list guard; empty activity list would be unsafe.
  - Uses captured `action` pointer in lambda; safe under QObject ownership in normal flow, but lifecycle coupling should remain stable.
  - Includes both `switch.moc` and `moc_switch.cpp`; build-system expectations must stay consistent.
- **Study notes**:
  - Menu is regenerated each `contextualActions()` call, avoiding stale action state.
  - Visual current-activity indicator is implemented purely via bold font, not checkable state.

## FILE: `sources/desktop/plasma-workspace/containmentactions/switchactivity/switch.h`

- **Purpose**: Declares `SwitchActivity` plugin class interface and state.
- **Important symbols/config**:
  - Inherits `Plasma::ContainmentActions`.
  - Overrides:
    - `contextualActions()`
    - `performNextAction()`
    - `performPreviousAction()`
  - Private slots:
    - `switchTo(QAction*)`
    - `makeMenu()`
  - Members:
    - `QList<QAction*> m_actions`
    - `KActivities::Consumer m_consumer`
    - `KActivities::Controller m_controller`
- **Dependencies**:
  - Plasma containment action API.
  - Plasma Activities consumer/controller headers.
- **Integration role**: Defines plugin contract expected by Plasma containment action framework.
- **Risks**:
  - Raw `QAction*` list management relies on QObject parenting and explicit cleanup patterns in `.cpp`.
- **Study notes**: Header shows a small, focused adapter: query activities, present actions, delegate switching to controller.

