# Research: sources/desktop/plasma-desktop/kcms/runners/krunner/ui/main.qml

Source group: `group-011906-f9ddc1e704e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/runners/krunner/ui/main.qml`

### Purpose
Defines the KRunner KCM UI (`KCM.SimpleKCM`) for user-facing behavior settings:
- KRunner position (`Top` vs `Center`)
- History behavior (`Disabled`, `Enable suggestions`, `Enable auto-complete`)
- Clearing history (global or per activity)
- Entry point to plugin configuration (`Configure Enabled Search Plugins…`)

### Important Symbols / Configuration
- `kcm.krunnerSettings.freeFloating`: toggled by position radio buttons.
- `kcm.krunnerSettings.historyBehavior`: compared/assigned against `KRunnerSettings.Disabled`, `.CompletionSuggestion`, `.ImmediateCompletion`.
- `KCM.SettingStateBinding` on `freeFloating`: wires setting state tracking into KCM change handling.
- `clearHistoryButton.enabled`: requires history not disabled and `kcm.historyKeys.length > 0`.
- `activityMenu` + `Repeater activityList`: per-activity clear actions.
- Lazy model creation in button handler:
  - `Qt.createQmlObject("import org.kde.activities 0.1; ActivityModel {}", root)`
- Plugin button is conditional:
  - `kcm.doesShowPluginButton`
  - `KConfig.KAuthorized.authorizeControlModule("kcm_krunnersettings")`
  - launches `kcm_plasmasearch` via `KCM.KCMLauncher.openSystemSettings(...)`

### Dependencies
- Qt/QML UI stack: `QtQuick`, `QtQuick.Controls`.
- KDE UI/framework modules: `Kirigami`, `KCM`, `KConfig`.
- Domain import: `org.kde.plasma.runners.kcm` (provides `kcm`, `KRunnerSettings`, and backend methods like `deleteAllHistory`, `deleteHistoryGroup`).
- Runtime lazy dependency on `org.kde.activities 0.1` (`ActivityModel`).

### Integration Role
This QML is the front-end for KRunner settings editing and history maintenance, bound directly to backend-exposed settings/actions (`kcm.*`). It also bridges to another System Settings module for search plugin management.

### Risks / Edge Cases
- `onToggled` handlers write values on toggle events; since `toggled` fires both directions, redundant assignments can occur (likely harmless but worth noting).
- `Qt.createQmlObject(...)` uses a runtime string import; failures are runtime-only and harder to catch statically.
- Menu open/close logic relies on `onReleased` to avoid race condition (already documented in-code); changing event type may reintroduce UI timing bugs.
- Per-activity menu items are disabled via `kcm.historyKeys.includes(model.id)`; correctness depends on ID format consistency between activity model and history keys.

### Study Notes
- Check corresponding backend class for:
  - meaning and persistence of `historyBehavior` enum values,
  - shape/population of `historyKeys`,
  - implementation of `deleteAllHistory()` / `deleteHistoryGroup(id)`.
- Verify why only one of the position radio buttons has explicit `SettingStateBinding`; confirm KCM dirty-state behavior is still correct for both choices.


