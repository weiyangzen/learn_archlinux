# Research: sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/filechooserqmlcallback.cpp

Source group: `group-017738-a14243cb0e20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/CreateDirectorySheet.qml`
- **Purpose:** Small dialog sheet for creating a new folder from the file picker UI.
- **Important symbols/config:** `parentPath` property, `nameField` input, `onAccepted` calling `DirModelUtils.mkdir(parentPath + "/" + nameField.text)`, `onRejected` clears input.
- **Dependencies:** Kirigami `PromptDialog`, Qt Quick Controls `TextField`, `org.kde.kirigamifilepicker` (for `DirModelUtils`).
- **Integration role:** Used by `FilePicker.qml` as `createDirectorySheet`; parent path is bound to current folder.
- **Risks:** No input validation (empty/invalid names, path separators); no mkdir error handling surfaced here.
- **Study notes:** Folder creation is fire-and-forget; failures must be inferred via model refresh/error mechanisms elsewhere.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/FilePicker.qml`
- **Purpose:** Core file picker page component supporting open/save, single/multi-select, and folder selection.
- **Important symbols/config:** Properties `selectMultiple`, `selectExisting`, `nameFilters`, `mimeTypeFilters`, `folder`, `showHiddenFiles`, `currentFile`, `acceptLabel`, `selectFolder`; result `fileUrls`; signal `accepted(urls)`; action set for create/filter/hidden/select.
- **Dependencies:** `DirModel`, `DirModelUtils`, `CreateDirectorySheet`, Kirigami page/action/message components, Qt Quick Controls `ListView`, `ItemDelegate`.
- **Integration role:** Main UI and behavior engine; consumed by `FilePickerWindow.qml` and driven by callback state from C++.
- **Risks:** `nameFilters` property exists but is not wired into `DirModel` (only MIME filters applied); URL handling mixes strings/`QUrl`; minimal validation in save path construction.
- **Study notes:** Selection behavior branches heavily on `selectExisting`, `selectMultiple`, and `selectFolder`; breadcrumb navigation uses `DirModelUtils.getUrlParts/partialUrlForIndex`.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/FilePickerWindow.qml`
- **Purpose:** Application window wrapper that bridges QML picker UI and C++ callback object for portal integration.
- **Important symbols/config:** `FileChooserCallback` object (`objectName: "callback"`), `onClosing` always calls `callback.cancel()`, `Connections` handles `reloadWindow`, `pageStack.initialPage` via `filePickerComponent`.
- **Dependencies:** Kirigami `ApplicationWindow`, `PlacesGlobalDrawer`, `FilePicker`, `org.kde.kirigamifilepicker` callback type.
- **Integration role:** Entrypoint used by mobile file dialog C++ side; maps callback properties into `FilePicker` and forwards `onAccepted` back to C++.
- **Risks:** Close handling always cancels unless accepted flow is completed before close; debug `console.log(JSON.stringify(callback))` may leak state in logs.
- **Study notes:** Drawer selection sets `callback.folder` then closes window, relying on external lifecycle logic to reopen/use updated state.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/PlacesGlobalDrawer.qml`
- **Purpose:** Drawer listing common filesystem places (home, devices, bookmarks) for quick navigation.
- **Important symbols/config:** Signal `placeOpenRequested(url place)`, `FilePlacesModel` model, grouped sections by `group`, hidden entries filtered via `visible: !hidden`.
- **Dependencies:** Kirigami `OverlayDrawer`, Qt `ListView`, `KFilePlacesModel` wrapper (`FilePlacesModel`).
- **Integration role:** Mounted as `globalDrawer` in `FilePickerWindow`; emits selected place URL back to window/callback.
- **Risks:** No explicit handling of `setupNeeded`/device mount workflows despite role exposure in model.
- **Study notes:** Drawer width is responsive (`min(80% window, 20 grid units)`), icons/text entirely model-driven.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/dirmodel.cpp`
- **Purpose:** QML-facing directory listing model built on KDE dir lister/model infrastructure.
- **Important symbols/config:** `DirModel` extends `KDirSortFilterProxyModel`; custom roles (`name`, `url`, `iconName`, `isDir`, etc.); properties for `folder`, `showDotFiles`, `isLoading`, `nameFilter`, `mimeFilters`, `lastError`.
- **Dependencies:** `KDirLister`, `KDirModel`, `KFileItem`, `KIO::Job`.
- **Integration role:** Backing model for `FilePicker` `ListView`; central source for listing, filtering, loading state, and error propagation.
- **Risks:** `setFolder` emits `folderChanged` immediately after `openUrl` (before completion); `setMimeFilters` always appends `inode/directory` (good for navigation, but mutates caller intent); no deduplication for duplicate mime entries.
- **Study notes:** `isLoading` is derived (`!m_lister->isFinished()`), and `jobError` stores only last error string.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/dirmodel.h`
- **Purpose:** Interface declaration for QML-consumable directory model and role enum.
- **Important symbols/config:** Q_PROPERTY definitions mirror runtime behavior; `Roles` enum exposes metadata needed by QML delegates.
- **Dependencies:** Qt object/model types and KDE dir model classes.
- **Integration role:** Contract used by QML (`DirModel { ... }`) to bind folder, filters, loading, and errors.
- **Risks:** `Q_PROPERTY(const QUrl &folder ...)` uses reference type signature; usually works but is less common than value-based Q_PROPERTY declarations.
- **Study notes:** Signal set is granular, enabling reactive UI updates for each mutable aspect.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/dirmodelutils.cpp`
- **Purpose:** Utility QObject exposing URL/path helper functions and mkdir to QML.
- **Important symbols/config:** `getUrlParts`, `partialUrlForIndex`, `directoryOfUrl`, `fileNameOfUrl`, `mkdir`.
- **Dependencies:** Qt `QUrl`, `QStringList`; `KIO::mkdir`.
- **Integration role:** Used by `FilePicker` breadcrumbs/preselection parsing and `CreateDirectorySheet` folder creation.
- **Risks:** `directoryOfUrl`/`fileNameOfUrl` expect slash-delimited path strings; malformed or non-local URL strings may behave unexpectedly.
- **Study notes:** `mkdir` does not expose job completion/error callbacks to QML.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/dirmodelutils.h`
- **Purpose:** Header for QML-invokable directory/path utility methods.
- **Important symbols/config:** All helpers are `Q_INVOKABLE`; includes a `homePathChanged` signal that is not implemented/used in shown code.
- **Dependencies:** Qt `QObject`.
- **Integration role:** Registers utility API for QML components in this module.
- **Risks:** Dead/unused signal can mislead maintainers about available reactive behavior.
- **Study notes:** API favors convenience over strict URL typing consistency (`QString` vs `QUrl` inputs).

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/filechooserqmlcallback.cpp`
- **Purpose:** Mutable state holder and signal bridge between C++ portal logic and QML window/picker.
- **Important symbols/config:** Constructor defaults (`selectMultiple/selectExisting=true`, name filter `"*"`, `selectFolder=false`); `reset()` returns to baseline; `requestReloadWindow()` emits `reloadWindow`.
- **Dependencies:** Qt QObject/property signaling.
- **Integration role:** `FilePickerWindow.qml` binds picker inputs directly to this object and calls back `accepted/cancel`.
- **Risks:** Setters emit change signals unconditionally (even if value unchanged), potentially causing redundant UI updates/reloads.
- **Study notes:** No business logic validation here; class is a thin transport/state object.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/filechooserqmlcallback.h`
- **Purpose:** Declares callback bridge properties/signals used by portal dialog flow.
- **Important symbols/config:** Q_PROPERTY set for title, selection modes, filters, folder/current file, accept label, folder mode; signals `accepted(files)`, `cancel()`, `reloadWindow()`.
- **Dependencies:** Qt `QObject`, `QUrl`.
- **Integration role:** Serves as integration contract that C++ controls and QML observes.
- **Risks:** `accepted` expects `QList<QUrl>`; QML passes JS arrays of URLs, so type marshaling must remain correct at runtime.
- **Study notes:** `reset()`/`requestReloadWindow()` are public methods, likely invoked by owning C++ file chooser controller.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/filepicker.qrc`
- **Purpose:** Qt resource collection for bundling picker QML files under module prefix.
- **Important symbols/config:** Prefix `/org.kde.kirigamifilepicker`; includes 4 QML files.
- **Dependencies:** Qt resource system (`RCC`).
- **Integration role:** Makes declarative UI loadable from resources by module/runtime.
- **Risks:** Missing file entries or prefix mismatch would break runtime component loading.
- **Study notes:** Resource ordering is straightforward; no embedded assets besides QML.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/fileplacesmodel.cpp`
- **Purpose:** QML-friendly wrapper around `KFilePlacesModel` role names.
- **Important symbols/config:** Overrides `roleNames()` to expose `displayRole`, `url`, `hidden`, `group`, `iconName`, etc.
- **Dependencies:** `KFilePlacesModel`.
- **Integration role:** Model used by `PlacesGlobalDrawer.qml` delegates and section grouping.
- **Risks:** If upstream role IDs change, this mapping could drift; no extra behavior for roles like `setupNeeded`.
- **Study notes:** Minimal adapter class focused solely on QML role naming.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/fileplacesmodel.h`
- **Purpose:** Header declaration for the `FilePlacesModel` adapter class.
- **Important symbols/config:** Inherits `KFilePlacesModel`, overrides `roleNames`.
- **Dependencies:** KDE `KFilePlacesModel`.
- **Integration role:** Type exposed to QML for places drawer model instantiation.
- **Risks:** Thin wrapper means most behavior is inherited; any policy changes must happen upstream or via additional overrides.
- **Study notes:** Keep aligned with `PlacesGlobalDrawer` expected role keys (`group`, `displayRole`, `iconName`, `url`, `hidden`).

