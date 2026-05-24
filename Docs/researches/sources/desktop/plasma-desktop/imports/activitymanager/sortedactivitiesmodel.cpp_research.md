# Research: sources/desktop/plasma-desktop/imports/activitymanager/sortedactivitiesmodel.cpp

Source group: `group-011858-d116832e8406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/CMakeLists.txt`
- **Purpose**: Builds a QML plugin module for activity switching (`org.kde.plasma.activityswitcher`) and links runtime dependencies used by backend/model code.
- **Important symbols/configuration**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"plasmaactivitymanager\")`: binds i18n domain for translated strings.
  - `ecm_add_qml_module(... URI org.kde.plasma.activityswitcher GENERATE_PLUGIN_SOURCE)`: declares QML import namespace and generates plugin boilerplate.
  - `target_sources`: includes `switcherbackend.cpp`, `sortedactivitiesmodel.cpp`.
  - `ecm_finalize_qml_module`: finalizes install/export metadata.
- **Dependencies**:
  - Qt: `Core`, `Quick`, `Qml`, `Widgets`.
  - KDE Frameworks: `I18n`, `ConfigCore`, `CoreAddons`, `GlobalAccel`, `GuiAddons`, `KIOCore`, `KIOWidgets`, `WindowSystem`.
  - Plasma/KDE: `Plasma::Activities`, `PW::LibTaskManager`.
- **Integration role**: Entry point wiring for the activity switcher QML backend; ensures symbols from task manager, activity APIs, and KIO thumbnailing are available.
- **Risks**:
  - Tight link set increases ABI sensitivity across KF/Plasma version mismatches.
  - `Widgets` in a QML plugin may pull extra GUI stack even if minimally used.
- **Study notes**: Verify generated plugin class and QML registration path in build artifacts when tracing import failures.

---

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/Messages.sh`
- **Purpose**: Extracts translatable strings into `plasmaactivitymanager.pot`.
- **Important symbols/configuration**:
  - Uses `EXTRACTRC` for `.rc/.ui/.kcfg` into temporary `rc.cpp`.
  - Uses `XGETTEXT` over `.qml/.js/.h/.cpp`.
  - Output: `$podir/plasmaactivitymanager.pot`.
- **Dependencies**: KDE l10n tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`), `find`, shell.
- **Integration role**: Localization pipeline hook for this plugin’s UI/backend strings.
- **Risks**:
  - Backtick command substitution and unquoted `find` output are whitespace-fragile.
  - Temporary `rc.cpp` removal is unconditional; interrupted runs can leave stale artifacts before cleanup.
- **Study notes**: Confirm CI or release scripts call this from correct working directory so `find .` scope is expected.

---

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/sortedactivitiesmodel.cpp`
- **Purpose**: Implements a `QSortFilterProxyModel` over `KActivities::ActivitiesModel` with extra roles: last-used time text/value, window counts, and per-activity background.
- **Important symbols/configuration**:
  - `BackgroundCache` singleton watches `plasma-org.kde.plasma.desktop-appletsrc` via `KDirWatch`.
  - Parses `Containments` to infer activity wallpapers/colors (`wallpaperplugin`, `Wallpaper/.../General` keys).
  - Reads/writes usage state from `plasma/activitiesstaterc` group `LastUsed`.
  - Extra roles: `LastTimeUsed`, `LastTimeUsedString`, `WindowCount`, `HasWindows`.
  - Sort logic (`lessThan`) prioritizes current activity (max uint) then recency.
- **Dependencies**:
  - `KActivities::ActivitiesModel`, `KActivities::Consumer`.
  - Task manager window model (`TaskManager::WindowTasksModel`, `AbstractTasksModel` roles).
  - KDE config/watch/i18n classes (`KConfig`, `KSharedConfig`, `KDirWatch`, `KLocalizedString`).
- **Integration role**: Core data model consumed by switcher UI; centralizes activity ordering, metadata enrichment, and live window/background updates.
- **Risks**:
  - `BackgroundCache` global mutable singleton can complicate lifecycle/thread assumptions.
  - `rowForActivityId` linear scans; repeated calls in update paths may scale poorly with many activities.
  - Window membership keyed by `QVariant` winId list in `QVariantList` may be fragile if identity/ordering differs across backends.
  - Background resolution heuristic across containments/screens is nontrivial; potential edge-case mismaps.
- **Study notes**:
  - Check signal hookup for `onCurrentActivityChanged` usage from backend.
  - Validate behavior when no activities/containments exist (several guarded paths already present).

---

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/sortedactivitiesmodel.h`
- **Purpose**: Declares proxy model API and QML-facing behavior for sorted/enriched activity data.
- **Important symbols/configuration**:
  - `Q_PROPERTY(bool inhibitUpdates ...)` toggles dynamic sorting.
  - Public slots expose activity lookup helpers and window/background update handlers.
  - `AdditionalRoles` extends base activity model roles.
  - Includes `config-X11.h` to keep feature macro visibility for includers.
- **Dependencies**: Qt model framework, Plasma Activities headers, TaskManager forward declaration.
- **Integration role**: Contract used by `SwitcherBackend` and QML layer; provides model methods for relative activity navigation and reactive updates.
- **Risks**:
  - Public `m_windowTasksModel` pointer exposure increases coupling.
  - `m_inhibitUpdates` relies on proper initialization and synchronized slot usage.
- **Study notes**: Cross-check QML role name consumption to ensure custom roles are referenced exactly as declared in `roleNames()`.

---

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/switcherbackend.cpp`
- **Purpose**: Implements singleton QML backend controlling activity switching UX, shortcuts, DnD-to-activity behavior, notifications, and wallpaper thumbnail provider.
- **Important symbols/configuration**:
  - Global actions: `"next activity"` (`Meta+A`) and `"previous activity"` (`Meta+Shift+A`) via `KGlobalAccel`.
  - Modifier polling (`m_modKeyPollingTimer`) drives “show switcher while modifier held” behavior.
  - `ThumbnailImageProvider` (`wallpaperthumbnail://`) uses async `KIO::filePreview`.
  - Activity recency persistence to `plasma/activitiesstaterc`, migration from `kactivitymanagerd-switcher`.
  - X11-only drop/move logic guarded by `HAVE_X11` and runtime platform checks.
  - D-Bus call to `org.kde.plasmashell /PlasmaShell toggleActivityManager`.
- **Dependencies**:
  - Qt/QML/DBus/timers/actions.
  - KDE: `KGlobalAccel`, `KIO PreviewJob`, `KWindowSystem`, `KX11Extras`, `KWindowInfo`.
  - Task manager backends: X11 and Wayland winId extraction.
  - Local `SortedActivitiesModel`.
- **Integration role**: Main controller between user input (keyboard/drag), activities service, model state, and QML presentation.
- **Risks**:
  - Polling-based modifier detection is acknowledged as suboptimal (timing/race potential).
  - Shortcut conflict potential with global workspace shortcuts.
  - X11-specific move/copy semantics diverge from Wayland (drop mutation path only implemented for X11).
  - Async thumbnail failures only log warning; UI fallback handling depends on QML side.
- **Study notes**:
  - Review how `shouldShowSwitcher` is consumed in QML to ensure switcher hides reliably on modifier release.
  - Verify current-activity change suppression logic during switcher display to avoid stale `LastUsed` timestamps.

---

### FILE: `sources/desktop/plasma-desktop/imports/activitymanager/switcherbackend.h`
- **Purpose**: Declares QML singleton backend API (`Backend`) for activity switcher operations.
- **Important symbols/configuration**:
  - QML macros: `QML_ELEMENT`, `QML_NAMED_ELEMENT(Backend)`, `QML_SINGLETON`.
  - Properties: `shouldShowSwitcher` (mutable), `dropEnabled` (constant).
  - Slots expose model access, activity switching/removal, drag/drop operations, and activity manager toggle.
  - Internal helpers: templated `registerShortcut`, `Direction` enum.
- **Dependencies**: Qt object/model/input classes, `KModifierKeyInfo`, `KActivities::Controller`, local `SortedActivitiesModel`.
- **Integration role**: Public interface consumed by QML UI; encapsulates shortcut/state logic from implementation file.
- **Risks**:
  - Singleton lifetime implies global state persistence; unexpected reuse across QML engine contexts can be subtle.
  - Drag/drop API accepts raw `QMimeData*`; correctness depends on caller-side object lifetime and platform payload shape.
- **Study notes**: Track signal/slot coverage (`showSwitchNotification`, `shouldShowSwitcherChanged`) in QML to ensure UI reacts to backend state and activity changes.

