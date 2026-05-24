# Research: sources/desktop/plasma-workspace/kcms/icons/ui/main.qml

Source group: `group-012568-96dcfc7a5755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/icons/ui/main.qml`

**Purpose**
Defines the KDE System Settings Icons KCM UI as a `KCM.GridViewKCM`: browse icon themes, preview icons, select active theme, install new themes (file or Get New Stuff), and mark removable themes for deletion.

**Important symbols / configuration**
- `root: KCM.GridViewKCM`
  - `view.model: kcm.iconsModel`
  - `view.currentIndex: kcm.pluginIndex(kcm.iconsSettings.theme)`
  - `enabled: !kcm.downloadingFile` (global lock during install/download)
- `KCM.SettingStateBinding`
  - Binds `iconsSettings.Theme` for change tracking/apply/reset behavior.
- Header `Kirigami.InlineMessage` (`infoLabel`)
  - Shows success/error via `kcm` signals `onShowSuccessMessage` / `onShowErrorMessage`.
- `DropArea`
  - Accepts URL drops and calls `kcm.installThemeFromFile(drop.urls[0])`.
- Top-level actions
  - `Install from File…` opens lazy-loaded `QtDialogs.FileDialog`.
  - `NewStuff.Action` with `configFile: "icons.knsrc"`; reacts to entry events by calling `kcm.ghnsEntriesChanged()` and `kcm.reloadConfig()`.
- Delegate `KCM.GridDelegate`
  - Uses model fields: `display`, `description`, `themeName`, `removable`, `pendingDeletion`.
  - Thumbnail preview grid (`Flow` + `Repeater`) with paged animation and lazy loading from `kcm.previewIcons(...)`.
  - Click: set `kcm.iconsSettings.theme` unless pending deletion.
  - Double click: `kcm.save()`.
  - Per-item actions: delete/undo delete using `pendingDeletion`.
- Footer progress row
  - BusyIndicator + label controlled by `kcm` signals `onShowProgress` / `onHideProgress`.
- `Loader` + `FileDialog`
  - Open theme archive (`*.tar.gz`, `*.tar.bz2`) and pass `selectedFile` to install.

**Dependencies**
- Qt modules: `QtCore`, `QtQuick`, `QtQuick.Layouts`, `QtQuick.Window`, `QtQuick.Dialogs`, `QtQuick.Controls`.
- KDE modules: `Kirigami`, `KQCAddons`, `NewStuff`, `KCM`.
- Strong runtime dependency on backend `kcm` object API/signals (`iconsModel`, `iconsSettings`, install/save/reload/preview/progress/message methods).

**Integration role**
- Presentation/controller layer for icon theme management.
- Bridges user interactions (select/install/delete-intent) to backend `kcm`.
- Integrates GHNS (`icons.knsrc`) and local archive installation paths into one workflow.

**Risks / edge cases**
- Property name typo appears intentional but brittle: `allPreviesLoaded` (misspelling repeated consistently). Future refactors may break if corrected in only one place.
- `thumbnailAvailable` checks `thumbFlow.previews` undefined/length; depends on backend returning array-like values.
- Drag-and-drop uses first URL only; multi-file drops are ignored.
- `selectedFile` type/format handling is backend-dependent; UI does minimal validation beyond extension filter.
- Deletion is staged in model (`pendingDeletion`) only here; actual commit semantics are external.

**Study notes**
- Good example of lazy preview loading optimization:
  - Initial limited fetch (`loadPreviews(6)`) then full fetch on hover timer.
- Signal-driven UI feedback pattern is centralized via `Connections` blocks.
- Uses `GridDelegate` actions for reversible deletion intent before save/apply, aligning with KCM transactional settings UX.

