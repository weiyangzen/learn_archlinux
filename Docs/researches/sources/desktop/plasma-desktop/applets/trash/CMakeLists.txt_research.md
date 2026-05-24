# Research: sources/desktop/plasma-desktop/applets/trash/CMakeLists.txt

Source group: `group-011763-c6fad018e409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/trash/CMakeLists.txt`
- **Purpose**: Builds Plasma applet plugin `org.kde.plasma.trash` with QML UI (`main.qml`) and C++ backend (`DirModel`, `Trash`).
- **Important symbols/configuration**:
  - `plasma_add_applet(org.kde.plasma.trash ...)`
  - `GENERATE_APPLET_CLASS` indicates Plasma-generated applet entry class wiring.
- **Dependencies**:
  - Qt: `Core`, `Qml`, `DBus`
  - KF6: `KIOCore`, `KIOWidgets`, `CoreAddons`, `GuiAddons`, `Notifications`
  - Comment notes `KF6::CoreAddons` is needed for `KSharedDataCache` used via `KImageCache`.
- **Integration role**: Defines the binary/module boundary and links required KDE/Qt runtime services for file operations, previews, notifications, and QML exposure.
- **Risks**:
  - Link dependency drift (e.g., transitive dependency assumptions) could break at build/runtime.
  - `KIOWidgets`/notification behavior may vary if runtime components are missing.
- **Study notes**:
  - This file is the authoritative dependency map; align any API additions here first.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/Messages.sh`
- **Purpose**: Extracts translatable strings into POT for this applet.
- **Important symbols/configuration**:
  - Uses `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`.
  - Output: `$podir/plasma_applet_org.kde.plasma.trash.pot`.
- **Dependencies**: KDE i18n extraction environment (`XGETTEXT`, `podir`, shell, `find`).
- **Integration role**: Connects source strings in QML/C++ to localization pipeline.
- **Risks**:
  - No explicit `set -e`; failures may be less visible in larger scripts.
  - Only scans listed extensions; strings in other file types are ignored.
- **Study notes**:
  - Naming matches applet plugin id convention, useful when tracing translation artifacts.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/dirmodel.cpp`
- **Purpose**: QML-facing directory model for `trash:/`, with item metadata and async thumbnail preview caching.
- **Important symbols/configuration**:
  - Inherits `KDirModel`; custom roles: `UrlRole`, `MimeTypeRole`, `Thumbnail`.
  - `setUrl()` opens/updates KIO URL and emits `urlChanged`.
  - `data(..., Thumbnail)` checks `KImageCache`, otherwise schedules preview via `QTimer` (100 ms debounce).
  - Preview pipeline: `delayedPreview()` -> `KIO::filePreview()` -> `showPreview()` / `previewFailed()`.
  - Cache namespace: `"org.kde.dirmodel-qml"`, size `10485760` bytes.
  - `emptyTrash()` calls `KIO::emptyTrash()` directly.
- **Dependencies**:
  - `KDirModel`, `KDirLister`, `KFileItem`
  - KIO preview/empty-trash APIs
  - `KImageCache`, Qt model/signals/timer/image classes
- **Integration role**: Supplies live item count and per-item URL/MIME/thumbnail to QML; bridges file listing and preview rendering for Trash UI.
- **Risks**:
  - `beginResetModel()/endResetModel()` around async `openUrl()` may not perfectly represent eventual model state timing.
  - Preview queue maps by URL; repeated requests during churn may cause redundant jobs.
  - Uses `const_cast` in `data()` to mutate preview queue from const context; typical for lazy models but easy to misuse.
- **Study notes**:
  - `m_mimeTypes` logic is currently disabled (`#if 0`), so no MIME filtering is active.
  - Thumbnail role falls through to base data until preview becomes available, then emits `dataChanged`.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/dirmodel.h`
- **Purpose**: Declares `DirModel` as a QML element wrapping `KDirModel` for filesystem/trash browsing.
- **Important symbols/configuration**:
  - `QML_ELEMENT`
  - Q_PROPERTY:
    - `url` (read/write, `urlChanged`)
    - `count` (read-only from `rowCount()`, `countChanged`)
  - Q_INVOKABLE API: `indexForUrl`, `get`, `emptyTrash`.
  - Preview internals: timer, pending-preview map, active-job map, image cache.
- **Dependencies**:
  - KDE classes: `KDirModel`, `KSharedDataCache`, `KImageCache`
  - Qt QML/object/model types
- **Integration role**: Public contract consumed by `main.qml`; exposes both model roles and utility methods for UI actions.
- **Risks**:
  - Raw pointer `KImageCache*` managed manually (deleted in destructor); correctness relies on ctor/dtor symmetry.
  - `count` notification depends on row insert/remove/reset connections; other structural changes could be missed if introduced later.
- **Study notes**:
  - Role enum starts at `Qt::UserRole + 1`, standard for custom model roles in QML.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/main.qml`
- **Purpose**: Full Plasma widget UI/behavior for Trash icon, tooltip/status, context menu, and drag-to-trash interaction.
- **Important symbols/configuration**:
  - Imports internal module: `plasma.applet.org.kde.plasma.trash as TrashPrivate` (`Trash`, `DirModel`).
  - `dirModel.url: "trash:/"`; `hasContents: dirModel.count > 0`.
  - Dynamic icon/status:
    - `user-trash` vs `user-trash-full`
    - symbolic icon variant in panel
  - Busy state bound to `TrashPrivate.Trash.emptying`.
  - Context actions: Open, Empty, Trash Settings (`kcm_trash`, auth-gated).
  - Custom `DropArea`:
    - filters with `trashableUrls(...)`
    - drops call `trashUrls(...)`
    - explicitly `IgnoreAction` to avoid Plasma spawning applet on invalid drop.
  - Uses fullRepresentation workaround (comment explains CompactRepresentation limitations).
- **Dependencies**:
  - Plasma/Kirigami/QML runtime modules
  - KCM launcher + authorization APIs
  - Drag-and-drop MIME URL support
- **Integration role**: User-facing orchestration layer that binds backend model/state to Plasma shell visuals and input handling.
- **Risks**:
  - `canBeTrashed` logic is local-file/writable only, so some user-expected drag targets may be silently rejected.
  - Tooltip/count freshness depends on model update latency from KIO.
  - FullRepresentation workaround may need revisit if Plasma API evolves.
- **Study notes**:
  - Accessibility is explicitly set (`Accessible.Button`, name/description), good for keyboard and screen-reader behavior.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/metadata.json`
- **Purpose**: Plasma plugin metadata, identity, localization strings, capabilities, and shell integration flags.
- **Important symbols/configuration**:
  - `KPlugin` block: name/description (many locales), icon, license, bug URL, category.
  - `"EnabledByDefault": false`
  - `"X-Plasma-API-Minimum-Version": "6.0"`
  - `"X-Plasma-DropUrlPatterns": ["trash:/"]`
  - Notification area flags/category and provided service id `"org.kde.plasma.trash"`.
- **Dependencies**:
  - Plasma plugin loader and metadata schema.
  - Shell uses these keys for discoverability, placement, and DnD routing semantics.
- **Integration role**: Declares how Plasma recognizes and surfaces the widget in desktop/panel/system services contexts.
- **Risks**:
  - Metadata/schema mismatch can break plugin discovery.
  - Large localization block is maintenance-heavy; stale translations likely unless synced by l10n tooling.
- **Study notes**:
  - `Name` is “Trashcan” in metadata while runtime title in QML is “Trash”; both are intentional but worth noting when tracing UX strings.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/trash.cpp`
- **Purpose**: Implements singleton action backend for opening trash, trashing dropped URLs, emptying trash, and URL eligibility checks.
- **Important symbols/configuration**:
  - `openTrash()`: `KIO::OpenUrlJob("trash:/")` with `KNotificationJobUiDelegate`.
  - `trashUrls(urls)`: `KIO::DeleteOrTrashJob(..., Iface::Trash, ...)`.
  - `emptyTrash()`: `DeleteOrTrashJob(..., Iface::EmptyTrash, ...)` with `started`/`finished` toggling `m_emptying` and signal.
  - `canBeTrashed()`: requires `isValid`, `isLocalFile`, writable local file path.
  - `trashableUrls()` filters list in-place via `QMutableListIterator`.
- **Dependencies**:
  - KIO job APIs, job UI delegate, Qt URL/file info.
- **Integration role**: Command endpoint used by QML (`TrashPrivate.Trash.*`) for user interactions and DnD processing.
- **Risks**:
  - `m_emptying` reflects job lifecycle events; if job fails unusually before `started`, UI busy state may not reflect user expectation.
  - Eligibility check excludes non-local/tricky URLs even if backend could potentially handle some protocols.
- **Study notes**:
  - Separate action layer keeps QML thin and centralizes policy (`canBeTrashed`) in C++.

---

### FILE: `sources/desktop/plasma-desktop/applets/trash/trash.h`
- **Purpose**: Declares QML singleton `Trash` API and busy-state property.
- **Important symbols/configuration**:
  - `QML_ELEMENT`, `QML_SINGLETON`
  - `Q_PROPERTY(bool emptying READ emptying NOTIFY emptyingChanged)`
  - Invokables: `openTrash`, `trashUrls`, `emptyTrash`, `canBeTrashed`, `trashableUrls`.
- **Dependencies**: Qt QObject/QML exposure, QUrl/QList types.
- **Integration role**: Stable interface contract consumed from QML for all trash operations.
- **Risks**:
  - API is broad and UI-facing; behavior changes here directly affect drag/drop and actions.
- **Study notes**:
  - Minimal stateful surface (`m_emptying`) makes it easy to reason about UI binding behavior.

