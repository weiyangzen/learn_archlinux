# Research: sources/desktop/plasma-workspace/applets/icon/iconapplet.cpp

Source group: `group-012441-a36d97a04975`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/icon/CMakeLists.txt`
- **Purpose**: Builds the Plasma 6 `org.kde.plasma.icon` applet (C++ backend + QML UI + kcfg config file).
- **Important configuration**:
  - `TRANSLATION_DOMAIN` set to `plasma_applet_org.kde.plasma.icon` for i18n lookup.
  - `plasma_add_applet(...)` registers plugin id, C++ source (`iconapplet.cpp`), QML entry (`qml/main.qml`), and config schema (`main.xml`).
- **Dependencies**:
  - `KF6::I18n`, KIO layers (`Core/Gui/Widgets`), `KF6::Notifications`.
  - `Plasma::Plasma` applet framework.
  - `PW::LibTaskManager` for startup-task tracking.
- **Integration role**: CMake glue between Plasma plugin loader, KDE Frameworks runtime, and applet sources.
- **Risks**: Tight coupling to KIO/TaskManager APIs; plugin id/domain mismatch would break loading or translations.
- **Study notes**: Keep plugin id consistent across CMake, metadata, translation pot filename, and runtime launcher URL comparisons.

---

### `sources/desktop/plasma-workspace/applets/icon/Messages.sh`
- **Purpose**: Extracts translatable strings into `plasma_applet_org.kde.plasma.icon.pot`.
- **Important symbols/configuration**:
  - Uses `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`.
  - Outputs to `$podir/plasma_applet_org.kde.plasma.icon.pot`.
- **Dependencies**: KDE l10n tooling environment (`XGETTEXT`, `podir`).
- **Integration role**: Localization pipeline hook for this applet.
- **Risks**: `find` expression is broad and ungrouped; future file layout changes may affect extraction scope.
- **Study notes**: Domain/pot naming aligns with CMake `TRANSLATION_DOMAIN`; keep synchronized.

---

### `sources/desktop/plasma-workspace/applets/icon/iconapplet.cpp`
- **Purpose**: Implements runtime behavior for a generic desktop icon applet: resolve URL, create/read backing `.desktop`, launch target, context actions, drag-drop handling, and properties editing.
- **Important symbols/configuration**:
  - Core state: `m_url`, `m_localPath`, `m_name`, `m_iconName`, `m_genericName`.
  - Lifecycle: `init()`/`configChanged()` call `populate()`.
  - Persistence keys: `url`, `localPath` (also legacy read from `General/url` path).
  - Plugin class export: `K_PLUGIN_CLASS_WITH_JSON(IconApplet, "metadata.json")`.
- **Key behavior flows**:
  - `populate()`:
    - Reads configured URL.
    - Reuses existing backing desktop file if present.
    - Else creates `~/.local/share/plasma_icons/...desktop` using `KIO::stat`.
    - Copies real `.desktop` files when allowed (`KAuthorized::RUN_DESKTOP_FILES`), otherwise references original.
    - For non-desktop targets writes `Type=Link`, inferred `Name/Icon/URL`, optional favicon fetch.
  - `extraActions()`:
    - For link targets: generates “Open With” and optionally “Open Containing Folder”.
    - For app desktop files: builds jump-list actions from `KServiceAction`.
  - `run()`:
    - Launches via `KIO::OpenUrlJob` and tracks startup state via `TaskManager::StartupTasksModel`.
  - Drag/drop:
    - `isAcceptableDrag()` allows app desktop files, authorized executables, directories.
    - `processDrop()` routes to app launch with URLs, detached executable run, or KIO directory drop job.
  - `configure()` opens `KPropertiesDialog`; URL edits can force regeneration by deleting backing file + `setUrl(newUrl)`.
- **Dependencies**:
  - Heavy KDE stack: KIO jobs, KDesktopFile/KService, KFileItemActions, KAuthorized, KNotificationJobUiDelegate.
  - Qt models/events/process.
  - Plasma TaskManager model for launch-busy state.
- **Integration role**: Backend bridge between Plasma UI and KDE file/service infrastructure; normalizes arbitrary URLs into launchable desktop entries.
- **Risks**:
  - Asynchronous job ordering/state races (populate + favicon update + config changes).
  - Deletes backing file in multiple paths; stale `localPath` or unexpected teardown order could leak/remove wrong file if assumptions break.
  - `QProcess::startDetached` on executable drops is security-sensitive; guarded by `SHELL_ACCESS`, but still worth auditing.
  - Drag-drop depends on non-public QML event property shape (`mimeData`, `urls`, coordinates).
- **Study notes**:
  - Understand distinction between configured `url` and generated `localPath` launcher.
  - `isValid` is effectively `localPath` non-empty, not URL-valid.
  - Action caching (`m_openWithActions`, jump list) is reset on repopulate; useful for debugging stale menus.

---

### `sources/desktop/plasma-workspace/applets/icon/iconapplet.h`
- **Purpose**: Declares `IconApplet` API exposed to QML/Plasma and defines internal state/action caches.
- **Important symbols/configuration**:
  - `Q_PROPERTY`: `url`, `name`, `iconName`, `genericName`, `valid`, `extraActions`.
  - `Q_INVOKABLE`: `run`, `processDrop`, `configure`, `isAcceptableDrag`.
  - Signals notify QML of metadata and validity changes.
  - Static helpers: `urlsFromDrop`, `isExecutable`.
- **Dependencies**: `Plasma::Applet`, `KPropertiesDialog`, forward-declared `KFileItemActions`, `QMenu`, `TaskManager::StartupTasksModel`.
- **Integration role**: Contract layer for QML frontend interactions and Plasma shell property binding.
- **Risks**:
  - `extraActions` notification tied to `isValidChanged`; action-content changes without validity flips may rely on pull-based refresh.
  - Lifetime-sensitive raw pointers for `QAction` caches/menu; mostly parented but still careful when extending.
- **Study notes**: Header cleanly maps to cpp behavior; reviewing property-signal semantics is key before UI-side changes.

---

### `sources/desktop/plasma-workspace/applets/icon/main.xml`
- **Purpose**: KConfigXT schema for applet config storage.
- **Important symbols/configuration**:
  - Group `General`.
  - Entries: `url` (String), `localPath` (String).
- **Dependencies**: Plasma/KConfig config generation/serialization pipeline.
- **Integration role**: Defines persisted keys used by `IconApplet::config()` reads/writes.
- **Risks**:
  - `url` stored as string while C++ reads `QUrl`; conversion edge cases depend on framework serialization behavior.
  - Backward-compat note: cpp reads both top-level and `General` paths due to historical storage differences.
- **Study notes**: Any key rename needs migration logic in `populate()` to avoid orphaned widgets.

---

### `sources/desktop/plasma-workspace/applets/icon/metadata.json`
- **Purpose**: Plasma plugin metadata (identity, i18n-visible name/description, category, defaults, compatibility).
- **Important symbols/configuration**:
  - `KPlugin.Name`: `Icon`; `Description`: “A generic icon”.
  - `Category`: `File System`; `NoDisplay: true`.
  - `EnabledByDefault: true`.
  - `X-Plasma-API-Minimum-Version: "6.0"`.
  - Bug report URL targets plasmashell Icon widget component.
- **Dependencies**: Plasma plugin discovery/metadata parser; translation catalogs for localized fields.
- **Integration role**: Declares plugin to shell/package manager and constrains API compatibility.
- **Risks**:
  - API minimum version mismatch can block loading on older runtimes.
  - `NoDisplay: true` means hidden from standard widget picker flows; behavior is intentional but easy to forget during testing.
- **Study notes**: Confirm metadata `Name`/plugin id alignment with CMake applet id when debugging load/visibility issues.

