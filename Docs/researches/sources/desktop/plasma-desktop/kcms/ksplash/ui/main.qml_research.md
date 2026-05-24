# Research: sources/desktop/plasma-desktop/kcms/ksplash/ui/main.qml

Source group: `group-011888-d3fe51c7cee0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/ksplash/ui/main.qml`

### Purpose
QML UI for the Splash Screen KCM grid page. It lists available splash themes, allows selecting/applying one, previewing it, deleting user-installed themes, and fetching new themes via KNewStuff.

### Important symbols and configuration
- `KCM.GridViewKCM` (`id: root`): Main KCM container with grid view behavior.
- `KCM.SettingStateBinding`:
  - `configObject: kcm.splashScreenSettings`
  - `settingName: "theme"`
  - `extraEnabledConditions: !kcm.testing`
  Tracks dirty state for theme changes, disabled while preview testing is running.
- `view.model: kcm.splashSortedModel`: Data source for theme entries.
- `view.currentIndex: kcm.sortModelPluginIndex(kcm.splashScreenSettings.theme)`:
  Critical binding (explicit warning comment) to keep selection synced with stored theme.
- `actions: NewStuff.Action`:
  - `configFile: "ksplash.knsrc"`
  - `viewMode: Preview`
  - For entry status changes, calls `kcm.ghnsEntryChanged(entry)` to refresh/update backend state.
- Header error surface: `Kirigami.InlineMessage` with `Connections` to backend signals:
  - `onTestingFailed(processErrorOutput)`
  - `onError(text)`
- Delegate: `KCM.GridDelegate`:
  - Display fields: `model.display`, `model.description`, `model.screenshot`.
  - Preview action: `kcm.test(model.pluginName)`.
  - Delete/undo action toggles `model.pendingDeletion`, guarded by:
    - `model.uninstallable`
    - not current selected item.
  - Click sets `kcm.splashScreenSettings.theme`.
  - Double-click triggers immediate `kcm.save()`.

### Dependencies
- Qt/QML imports: `QtQuick`, `QtQuick.Window`, `QtQuick.Layouts`.
- KDE modules: `org.kde.kirigami`, `org.kde.newstuff`, `org.kde.kcmutils`.
- Backend contract (provided as `kcm` context object): models, settings object, methods (`test`, `save`, `ghnsEntryChanged`, sorting helper), and signals (`testingFailed`, `error`).

### Integration role
Bridges backend theme-management logic to interactive UI:
- Reads model data and settings from backend.
- Writes selected theme back to config object.
- Invokes backend operations for preview/test/save and GHNS updates.
- Reflects asynchronous backend failures in inline error messaging.

### Risks and edge cases
- Binding fragility: overwriting `view.currentIndex` imperatively elsewhere could desync selection vs stored theme.
- Deletion UX depends on model semantics (`uninstallable`, `pendingDeletion`) being accurate; wrong flags could allow/deny invalid actions.
- Error output concatenation into message is raw; long process output may degrade readability.
- `onDoubleClicked: kcm.save()` bypasses extra confirmation and may persist accidental selections quickly.

### Study notes
- Confirm where `kcm.splashSortedModel` and `sortModelPluginIndex()` are implemented to verify index stability under sorting/filtering.
- Trace delete flow for `pendingDeletion` to see when backend commit occurs (likely on save/apply).
- Check how `kcm.testing` lifecycle is set/reset to ensure state binding behavior is correct during preview runs.


