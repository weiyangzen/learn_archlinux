# Research: sources/desktop/plasma-desktop/kcms/baloo/ui/main.qml

Source group: `group-011867-6f296353ec4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/baloo/ui/main.qml`

### Purpose
Defines the Baloo File Search KDE KCM UI (`KCM.ScrollViewKCM`) for configuring indexing behavior, folder include/exclude rules, and showing indexer runtime status/progress.

### Important Symbols / Configuration
- `Baloo.Monitor monitor`
  - Tracks indexer state and exposes derived properties:
  - `currentlyIndexing`: true for active indexing phases (`FirstRun`, `NewFiles`, `ModifiedFiles`, etc.).
  - `completionPercentage`: `Math.floor(filesIndexed / totalFiles * 100)`.
- Top-level action (`Kirigami.Action`)
  - Pause/resume indexer via `monitor.toggleSuspendState()`.
  - Visible only when `kcm.balooSettings.indexingEnabled`.
- Indexing mode controls (`QQC2.RadioButton` + `QQC2.ButtonGroup`)
  - Disable indexing entirely.
  - File names only (`onlyBasicIndexing = true`).
  - File names + contents (`onlyBasicIndexing = false`).
  - Bound to config dirty-state via `KCM.SettingStateBinding`.
- Hidden file indexing toggle
  - `indexHiddenFolders` checkbox, disabled when indexing is fully disabled.
- Folder rules list (`ListView` with `kcm.filteredModel`)
  - Delegate shows icon, path, per-folder indexing combo (`Not indexed` / `Indexed`), and remove button.
  - Header actions open folder picker for include/exclude flow.
- Delete index warning banner
  - When indexing is disabled but index data exists (`kcm.rawIndexFileSize() > 0`), offers `kcm.deleteIndex()`.

### Dependencies
- Qt/QML: `QtCore`, `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `QtQuick.Dialogs`.
- KDE modules: `org.kde.kirigami`, `org.kde.kcmutils`, `org.kde.baloo.experimental`.
- Runtime objects expected from KCM backend context:
  - `kcm.balooSettings`
  - `kcm.filteredModel`
  - `kcm.rawIndexFileSize()`, `kcm.prettyIndexFileSize()`, `kcm.deleteIndex()`

### Integration Role
Acts as the presentation/control layer between user actions and Baloo/KCM backend:
- Persists setting changes through `balooSettings`.
- Mutates indexed path model through `filteredModel.addFolder/removeFolder`.
- Reflects live indexing status from Baloo monitor in footer and action button state.

### Risks / Edge Cases
- `completionPercentage` divides by `totalFiles`; if `totalFiles == 0`, result can become invalid (`NaN`/`Infinity`) unless handled by `Baloo.Monitor`.
- Radio button `onToggled` handlers write settings directly; relies on checked-state transitions being well-behaved to avoid redundant writes.
- Delegate combo maps only two states (`enableIndex` boolean); future indexing modes would require model/UI extension.
- `FolderDialog` `Component.onCompleted: open()` assumes dialog lifecycle compatibility across platforms.

### Study Notes
- Good example of Kirigami KCM composition: warning banners in header, form controls, model-backed list delegate, and dynamic footer status.
- `KCM.SettingStateBinding` is central for tracking modified settings and enabling save/apply workflow.
- Per-folder policy is driven entirely by `kcm.filteredModel` roles (`folder`, `decoration`, `enableIndex`, `deletable`).

