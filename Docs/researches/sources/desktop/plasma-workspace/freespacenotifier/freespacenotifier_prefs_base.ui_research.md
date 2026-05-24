# Research: sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier_prefs_base.ui

Source group: `group-012539-b61eabea3965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/freespacenotifier/CMakeLists.txt`
- **Purpose:** Build/install a KDED plugin named `freespacenotifier` and wire generated code (logging, DBus, KConfig, UI).
- **Important symbols/config:**
  - `TRANSLATION_DOMAIN="freespacenotifier"` for i18n catalog routing.
  - `kded_freespacenotifier_SRCS` includes module + notifier sources/headers.
  - `ecm_qt_declare_logging_category(... IDENTIFIER FSN ...)` generates logging category.
  - `qt_add_dbus_interface(... ${KDED_DBUS_INTERFACE} kded_interface)` generates DBus proxy used in module unload path.
  - `kconfig_add_kcfg_files(... settings.kcfgc)` generates `settings.h/.cpp`.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")` registers as KF6 KDED plugin.
- **Dependencies:** Qt6 Concurrent; KF6 ConfigWidgets/DBusAddons/I18n/KIO*/Notifications/JobWidgets/Service/Solid.
- **Integration role:** Central build glue connecting runtime module, UI config, settings, notifications metadata install.
- **Risks:** Exception enabling (`kde_target_enable_exceptions`) means exception behavior differs from typical Qt no-exception assumptions.
- **Study notes:** Confirm generated artifacts (`kded_interface.h`, `settings.h`) when tracing symbol origins.

### `sources/desktop/plasma-workspace/freespacenotifier/Messages.sh`
- **Purpose:** i18n extraction script.
- **Important symbols/config:** `EXTRACTRC` scans `*.ui`/`*.kcfg`; `XGETTEXT` extracts from `*.cpp` to `freespacenotifier.pot`.
- **Dependencies:** KDE l10n tooling environment variables/tools.
- **Integration role:** Keeps translations synced with code/UI/config labels.
- **Risks:** Header-only/user-visible strings outside `.cpp/.ui/.kcfg` may be missed.
- **Study notes:** Check for `i18n` usage in lambdas and ensure extracted in cpp.

### `sources/desktop/plasma-workspace/freespacenotifier/README`
- **Purpose:** High-level module intent summary.
- **Important symbols/config:** Mentions configurable threshold and postpone behavior.
- **Dependencies:** Conceptually KDED + notification flow.
- **Integration role:** Confirms scope: home partition warning focus (implementation now tracks multiple non-readonly accessible mounts).
- **Risks:** README may lag actual behavior (now includes root/other partitions wording).
- **Study notes:** Treat as historical intent, verify against `module.cpp`.

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier.cpp`
- **Purpose:** Per-device notifier runtime: periodic free-space check, threshold logic, notification lifecycle, open action handling.
- **Important symbols/config:**
  - `FreeSpaceNotifier::checkFreeDiskSpace()` main loop (1-minute timer).
  - Uses `FreeSpaceNotifierSettings::{enableNotification,minimumSpace,minimumSpacePercentage}`.
  - Threshold: `limit = qMin(fixedLimit, percLimit)` (must be below both absolute MiB and percentage-derived MiB).
  - Notification event id: `"freespacenotif"` (must match `.notifyrc` event).
  - `m_lastAvail` suppression logic and rewarn-on-half-drop heuristic.
  - `onNotificationClosed()` starts 1-hour cooldown timer; `resetLastAvailable()` re-arms warning.
- **Dependencies:** Solid StorageAccess, KIO free-space job/openurl/applauncher, KNotification, KService lookup for Filelight.
- **Integration role:** Worker object instantiated by module per tracked UDI; emits `configureRequested()` action hook (currently not connected in shown code).
- **Risks:**
  - `m_checking` flag exists but unused; concurrent overlapping checks possible if job latency > 1 min.
  - On disable, timer stops but object persists until module unload/device removal.
  - Uses `m_path` for explorer action while free-space checks resolve current `storageaccess->filePath()`; potential drift if mount path changes.
- **Study notes:** Good place to inspect user-facing warning cadence and anti-spam behavior.

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier.h`
- **Purpose:** Declaration of per-device notifier object.
- **Important symbols/config:**
  - Signal: `configureRequested()`.
  - State: `m_timer`, optional `m_lastAvailTimer`, `m_notification`, `m_lastAvail`.
  - `m_checking` comment says single-check intent, but not enforced in implementation.
- **Dependencies:** Qt object/timer/pointer types; KDE localization/service forward deps.
- **Integration role:** Interface consumed by `FreeSpaceNotifierModule`.
- **Risks:** Header/impl mismatch around `m_checking` indicates unfinished concurrency guard.
- **Study notes:** Track ownership: module owns notifier instances in `QMap`.

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier.json`
- **Purpose:** KPlugin metadata for KDED module discovery and localization.
- **Important symbols/config:**
  - `KPlugin.Name/Description` translations.
  - `"X-KDE-Kded-autoload": true` autostarts module.
- **Dependencies:** KDE plugin loader + kded autoload policy.
- **Integration role:** Enables module to load automatically and appear with localized identity.
- **Risks:** Disabling in settings later relies on DBus autoload override; metadata default remains true.
- **Study notes:** Name must align with unload call id `"freespacenotifier"` in module code.

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier.kcfg`
- **Purpose:** Declarative config schema for thresholds and enable flag.
- **Important symbols/config:**
  - `minimumSpace` default `200` MiB, range `1..100000`.
  - `minimumSpacePercentage` default `5`, range `1..30`.
  - `enableNotification` default true.
  - Config file: `freespacenotifierrc`.
- **Dependencies:** KConfigXT compiler/runtime.
- **Integration role:** Source of generated `FreeSpaceNotifierSettings` used by module + notifier.
- **Risks:** UI allows percentage up to 100 (see `.ui`), schema max is 30; runtime persistence clamps by KConfig schema behavior.
- **Study notes:** Combined-threshold semantics are implemented in cpp, not expressed directly here.

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier.notifyrc`
- **Purpose:** Notification event metadata, localization, urgency, and action style.
- **Important symbols/config:**
  - Global identity `Name=Low Disk Space`, icon `drive-harddisk`.
  - Event `[Event/freespacenotif]` with `Action=Popup`, `Urgency=Critical`.
  - Context `[Context/warningnot]`.
- **Dependencies:** KNotify/KNotification event lookup.
- **Integration role:** `KNotification("freespacenotif")` in code resolves to this event configuration.
- **Risks:** Event id mismatch would silently degrade to generic notifications; currently aligned.
- **Study notes:** Large translation surface; changes should preserve key ids (`Event/freespacenotif`, context name).

### `sources/desktop/plasma-workspace/freespacenotifier/freespacenotifier_prefs_base.ui`
- **Purpose:** Settings dialog page for enabling notifier and setting thresholds.
- **Important symbols/config:**
  - KConfigWidget bindings via object names: `kcfg_enableNotification`, `kcfg_minimumSpace`, `kcfg_minimumSpacePercentage`.
  - Signal wiring disables/enables threshold widgets when notification toggle changes.
  - Explanatory label says notify when below MiB **and** percentage threshold.
- **Dependencies:** Qt Widgets UI compiler (`ki18n_wrap_ui` in CMake).
- **Integration role:** Instantiated in `module.cpp` `showConfiguration()`.
- **Risks:** Percentage spinbox range `0..100` differs from kcfg schema `1..30`, causing possible UX mismatch.
- **Study notes:** Binding depends on exact `kcfg_*` naming convention.

### `sources/desktop/plasma-workspace/freespacenotifier/module.cpp`
- **Purpose:** KDED module orchestrator: device discovery, tracking lifecycle, config dialog, self-disable behavior.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS_WITH_JSON(FreeSpaceNotifierModule, "freespacenotifier.json")`.
  - Constructor enables notifications and subscribes to `Solid::DeviceNotifier`.
  - `onNewSolidDevice()` filters for `StorageAccess`, skips read-only, async-checks `CACHEDIR.TAG` to avoid cache mounts.
  - `startTracking()` chooses partition-specific message (`Root`, `Home`, generic `%1 partition`) and creates `FreeSpaceNotifier`.
  - `showConfiguration()` opens `KConfigDialog`; on finish with disabled flag, calls `org.kde.kded6` DBus to disable autoload + unload module.
- **Dependencies:** KDEDModule, Solid, QtConcurrent futures continuation, KConfigDialog, generated `kded_interface.h`, generated settings class.
- **Integration role:** Top-level runtime manager connecting hardware/mount events to per-device warning workers.
- **Risks:**
  - Repeated `onNewSolidDevice()`/accessibility signal hookups could multiply callbacks for same device if not deduplicated upstream.
  - Cache-dir detection is async; race possible between detection and device removal/access loss.
  - Constructor forcibly sets `enableNotification=true`; could override persisted off state until dialog disables and unloads module.
- **Study notes:** Core policy decisions (what to monitor, when to autoload/unload) live here.

### `sources/desktop/plasma-workspace/freespacenotifier/module.h`
- **Purpose:** Declaration of KDED module class and notifier map.
- **Important symbols/config:** `m_notifiers: QMap<QString, FreeSpaceNotifier*>` keyed by UDI; private lifecycle methods for start/stop/config.
- **Dependencies:** KDEDModule, Solid storage types, notifier class.
- **Integration role:** Defines ownership boundary for per-device notifier objects.
- **Risks:** Raw pointers in map require disciplined delete paths (implemented in `stopTracking` and parent ownership helps).
- **Study notes:** UDI keying is central dedupe mechanism.

### `sources/desktop/plasma-workspace/freespacenotifier/settings.kcfgc`
- **Purpose:** KConfigXT codegen instructions.
- **Important symbols/config:**
  - `File=freespacenotifier.kcfg`.
  - `ClassName=FreeSpaceNotifierSettings`.
  - `Singleton=true`.
  - `Mutators=minimumSpace,minimumSpacePercentage,enableNotification`.
- **Dependencies:** `kconfig_compiler` during build.
- **Integration role:** Produces strongly-typed settings API consumed across module/notifier.
- **Risks:** Singleton global state can complicate testing and temporal behavior reasoning.
- **Study notes:** Mutators explicitly enabled, allowing runtime writes (used for enable flag flows).

