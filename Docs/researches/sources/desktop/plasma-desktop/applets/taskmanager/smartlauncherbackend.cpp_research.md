# Research: sources/desktop/plasma-desktop/applets/taskmanager/smartlauncherbackend.cpp

Source group: `group-011760-12d0c0fb4fbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/CMakeLists.txt`
- **Purpose:** Build definition for the Plasma taskmanager applet plugin (`org.kde.plasma.taskmanager`) with QML, C++, resources, logging category, and generated applet class.
- **Important symbols/config:** `TRANSLATION_DOMAIN`, `plasma_add_applet(...)`, `kconfig_add_kcfg_files(...)` (pulls activity-manager plugin settings), `ecm_qt_declare_logging_category(...)` (`TASKMANAGER_DEBUG`).
- **Dependencies:** Qt Core/QML/Quick, Plasma Activities/Stats/Plasma, KF6 Config/I18n/KIO/Notifications/Service/WindowSystem, KSysGuard ProcessCore, PipeWire notification manager.
- **Integration role:** Composition root for this applet; wires backend sources and runtime linkage needed by QML and launcher/recent-doc logic.
- **Risks:** Large link surface (explicit FIXME) can hide stale deps; `CMAKE_SOURCE_DIR` reference can be brittle in non-standard builds/superbuilds.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/Messages.sh`
- **Purpose:** Translation extraction script for JS/QML/CPP sources into `plasma_applet_org.kde.plasma.taskmanager.pot`.
- **Important symbols/config:** `$XGETTEXT`, `find . -name *.js -o -name *.qml -o -name *.cpp`.
- **Dependencies:** gettext tooling and KDE translation environment (`$podir`).
- **Integration role:** i18n pipeline entrypoint for this applet.
- **Risks:** Unquoted backtick/find pattern is shell-fragile; may pick unintended files if run from wrong directory tree.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/backend.cpp`
- **Purpose:** Main QML-facing backend for task context actions (jump lists, Places, recent docs), app launching, geometry helpers, and process parent lookup.
- **Important symbols/config:** `NoApplications=2`; watcher on `Plugin-org.kde.ActivityManager.Resources.Scoring/what-to-remember`; key invokables: `jumpListActions`, `placesActions`, `recentDocumentActions`, `handleRecentDocumentAction`, `globalRect`, `isApplication`, `parentPid`.
- **Dependencies:** KDE service/desktop/KIO launchers, KFilePlacesModel, KActivities Stats query/forget APIs, KSysGuard process APIs, Qt Quick/windowing.
- **Integration role:** Bridges taskmanager QML menus/tooltips to KDE services and activity-history data; emits `showAllPlaces` for UI expansion flow.
- **Risks:** Sender-property based action handling is fragile if action construction changes; behavior depends on activity-manager plugin state; launching from historical URLs needs careful trust boundaries; `parentPid` only returns parent in same cgroup (intentional but non-obvious behavior).

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/backend.h`
- **Purpose:** Public QObject/QML API contract for `Backend`.
- **Important symbols/config:** `QML_ELEMENT`; `MiddleClickAction` enum (None/Close/NewInstance/ToggleMinimized/ToggleGrouping/BringToCurrentDesktop); signals `addLauncher`, `showAllPlaces`.
- **Dependencies:** Qt QObject/QML registration, KConfigWatcher, generated `kactivitymanagerd_plugins_settings.h`.
- **Integration role:** Declares invokable methods used by QML and connects runtime settings/watchers with UI actions.
- **Risks:** Enum numeric order is config-coupled; header keeps `m_activitiesConsumer` pointer that appears unused in provided implementation (possible legacy residue).

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/main.xml`
- **Purpose:** KConfigXT schema for taskmanager behavior and appearance defaults.
- **Important symbols/config:** `General` group entries for filtering, grouping, sorting, launcher list, wheel/middle-click actions, tooltip/audio controls, layout (`maxStripes`, `fill`, `maxTextLines`, etc.).
- **Dependencies:** Consumed by generated settings code and UI config QML.
- **Integration role:** Canonical persistence/default source for applet runtime behavior.
- **Risks:** Multiple enum/int entries rely on stable numeric semantics across C++/QML; changing defaults affects UX migration; labels include minor typo (`minmized`) but schema semantics are unaffected.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/metadata.json`
- **Purpose:** Plasma plugin metadata (identity, localization, category, compatibility, defaults).
- **Important symbols/config:** `KPlugin` block, `EnabledByDefault: true`, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-Provides: ["org.kde.plasma.multitasking"]`.
- **Dependencies:** Plasma plugin loader and translation infrastructure.
- **Integration role:** Discovery/registration contract for the applet in Plasma shell.
- **Risks:** Metadata drift (name/description/category/provides) can break discoverability or capability matching.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/smartlauncherbackend.cpp`
- **Purpose:** Backend for launcher badges/progress/urgency via Unity Launcher DBus API plus notification settings gating.
- **Important symbols/config:** `setupUnity()`, `update(uri, properties)`, `reload()`, `doNotDisturbMode()`, `onServiceUnregistered`; blacklist normalization adds `.desktop`; mapping rules loaded from `taskmanagerrulesrc` (`Unity Launcher Mapping`).
- **Dependencies:** Qt DBus, KService/KConfig, NotificationManager `Settings` + `JobsModel`, logging category.
- **Integration role:** Normalizes external DBus launcher state into per-storageId signals consumed by `SmartLauncher::Item`.
- **Risks:** Legacy API dependency (`com.canonical.Unity.LauncherEntry`); service-to-launcher bookkeeping assumes clean DBus lifecycle; `m_available` and `setupApplicationJobs()` are declared but not meaningfully used in provided code.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/smartlauncherbackend.h`
- **Purpose:** Data model/API declaration for smart launcher state distribution.
- **Important symbols/config:** `Entry` struct (`count`, `countVisible`, `progress`, `progressVisible`, `urgent`); template `updateLauncherProperty(...)` with sanitized getter comparison.
- **Dependencies:** QObject + QDBusContext + NotificationManager jobs model/settings.
- **Integration role:** Central state hub emitting granular change signals for badge/progress overlays.
- **Risks:** Sanitized getter-based emission is subtle (correct but easy to misuse if future getters add more policy); unused members/method declarations indicate potential maintenance debt.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/smartlauncheritem.cpp`
- **Purpose:** Per-launcher QML-facing item that subscribes to shared backend and exposes badge/progress/urgent properties.
- **Important symbols/config:** Static shared backend via `std::weak_ptr`; `setLauncherUrl()` resolves `applications:` and local `.desktop` to storageId; applies unity mapping overrides; `setProgress()` clamps to 0..100.
- **Dependencies:** KService/KDesktopFile resolution, `SmartLauncher::Backend`.
- **Integration role:** UI adapter layer: binds task launcher URL to smart-launcher runtime state and forwards updates as property-change signals.
- **Risks:** Correctness depends on storageId normalization consistency across sources; singleton-like backend lifetime is implicit/static and can complicate tests.

### FILE: `sources/desktop/plasma-desktop/applets/taskmanager/smartlauncheritem.h`
- **Purpose:** QML type declaration (`SmartLauncherItem`) and property surface.
- **Important symbols/config:** Writable `launcherUrl`; read-only notification-related properties (`count`, `countVisible`, `progress`, `progressVisible`, `urgent`).
- **Dependencies:** Qt QML registration, shared backend header.
- **Integration role:** Declarative contract consumed by QML components for task badges/progress indicators.
- **Risks:** API is intentionally narrow; any future writable state or reset semantics must remain consistent with backend-driven model.

