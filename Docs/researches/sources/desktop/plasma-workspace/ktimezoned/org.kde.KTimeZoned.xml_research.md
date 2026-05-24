# Research: sources/desktop/plasma-workspace/ktimezoned/org.kde.KTimeZoned.xml

Source group: `group-012640-dba546c8108e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/ktimezoned/CMakeLists.txt`

- Purpose: Builds `ktimezoned` as a KDED plugin and installs it under `kf6/kded`.
- Important symbols/configuration:
  - `kcoreaddons_add_plugin(ktimezoned ... INSTALL_NAMESPACE "kf6/kded")`
  - Link set: `Qt::Core`, `Qt::DBus`, `KF6::Service`, `KF6::CoreAddons`, `KF6::DBusAddons`, `KF6::ConfigCore`
  - Commented-out DBus adaptor generation line suggests older/optional codegen path is currently unused.
- Dependencies: Qt Core/DBus and KDE Frameworks modules for plugin loading, config, DBus module base, and file watching.
- Integration role: Declares this module as a loadable KDE daemon component rather than a standalone binary.
- Risks: If the XML/DBus interface changes but no adaptor generation is active, signal/method wiring relies fully on manual correctness.
- Study notes: Check where `ktimezoned.json` is consumed in runtime loading and whether generated DBus adaptors were intentionally removed.

---

### `sources/desktop/plasma-workspace/ktimezoned/ktimezoned.cpp`

- Purpose: Runtime implementation of timezone monitoring and DBus notification emission.
- Important symbols/configuration:
  - Plugin entry: `K_PLUGIN_CLASS_WITH_JSON(KTimeZoned, "ktimezoned.json")`
  - Config keys: `LocalZone`, `ZoneinfoDir`, `Zonetab` in `ktimezonedrc`/`[TimeZones]`
  - Watchers:
    - `m_dirWatch` on `/etc/timezone` and `/etc/localtime`
    - `m_zoneTabWatch` on zoneinfo directory when `zone.tab` found
  - DBus signals emitted manually on session bus at `/Daemon`, interface `org.kde.KTimeZoned`:
    - `timeZoneChanged`
    - `timeZoneDatabaseUpdated` (via `zonetabChanged()`)
  - Zoneinfo discovery fallback order: config path, `/usr/share/zoneinfo`, `/usr/lib/zoneinfo`, `$TZDIR`, `/usr/share/lib/zoneinfo`.
- Dependencies: Qt DBus, Qt timezone API, KDE config API, KDE directory watcher, environment variable `TZDIR`.
- Integration role: Acts as system-to-session bridge for timezone state changes; caches discovery paths for faster startup.
- Risks:
  - `m_zoneTabWatch` signals are connected to `updateLocalZone()`, not `zonetabChanged()`, so DBus `timeZoneDatabaseUpdated` may never emit from file-watch events.
  - Uses session bus for daemon-like notifications; consumers must listen there, not system bus.
  - Path assumptions are Unix/Linux-specific.
- Study notes: Verify whether `zonetabChanged()` is triggered anywhere else; if not, DBus contract in base/XML may be partially unfulfilled.

---

### `sources/desktop/plasma-workspace/ktimezoned/ktimezoned.h`

- Purpose: Declares `KTimeZoned` concrete module behavior over `KTimeZonedBase`.
- Important symbols/configuration:
  - Slots: `updateLocalZone()`, `zonetabChanged()`
  - Overrides: `init(bool restart)`, `findZoneTab(...)`
  - State: two `KDirWatch*` watchers and cached `m_zoneinfoDir`/`m_zoneTab`.
- Dependencies: `KTimeZonedBase`, `QObject`, forward-declared `KDirWatch`.
- Integration role: Defines module API surface and internal state needed for lifecycle + watch-based updates.
- Risks: Presence of `zonetabChanged()` slot without obvious active connection implies dead/unfinished path.
- Study notes: Cross-check moc outputs and connections in `.cpp` for actual signal-slot usage.

---

### `sources/desktop/plasma-workspace/ktimezoned/ktimezoned.json`

- Purpose: KDE plugin metadata + localization + KDED load policy.
- Important symbols/configuration:
  - `KPlugin.Name`/`Description` with extensive i18n translations.
  - `"X-KDE-Kded-autoload": true`
  - `"X-KDE-Kded-load-on-demand": true`
- Dependencies: KDE plugin metadata loader and KDED policy interpretation.
- Integration role: Makes the module discoverable, user-describable, and eligible for automatic + on-demand loading.
- Risks: Having both autoload and load-on-demand enabled may be intentional but can be confusing when debugging startup behavior.
- Study notes: Confirm effective KDED semantics when both flags are true in current Plasma version.

---

### `sources/desktop/plasma-workspace/ktimezoned/ktimezonedbase.h`

- Purpose: Defines DBus-facing abstract base class for the module.
- Important symbols/configuration:
  - Inherits `KDEDModule`
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.KTimeZoned")`
  - Scriptable DBus method: `initialize(bool reinit)` calling virtual `init(true)` only when requested
  - Declared DBus signals: `timeZoneChanged`, `timeZoneDatabaseUpdated`
  - Protected state: `m_localZone`
- Dependencies: `kdedmodule.h`, Qt meta-object system.
- Integration role: Provides stable DBus contract and reinit entrypoint shared by implementation.
- Risks: Contract depends on derived class actually emitting all declared signals in real update paths.
- Study notes: Compare this header contract with emitted signals in implementation and introspection XML for drift.

---

### `sources/desktop/plasma-workspace/ktimezoned/org.kde.KTimeZoned.xml`

- Purpose: DBus introspection definition for `org.kde.KTimeZoned`.
- Important symbols/configuration:
  - Signals: `timeZoneChanged`, `timeZoneDatabaseUpdated`
  - Method: `initialize(reinit: bool)`
- Dependencies: freedesktop DBus introspection format.
- Integration role: External interface specification for clients/tools expecting this daemon API.
- Risks: If implementation does not emit `timeZoneDatabaseUpdated` under real conditions, XML overpromises behavior.
- Study notes: Check whether build uses this XML for codegen or only as documentation/ABI reference.



