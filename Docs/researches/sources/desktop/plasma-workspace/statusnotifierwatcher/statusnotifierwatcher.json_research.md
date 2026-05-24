# Research: sources/desktop/plasma-workspace/statusnotifierwatcher/statusnotifierwatcher.json

Source group: `group-013164-5d6cb62fe80a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/statusnotifierwatcher/CMakeLists.txt`
- **Purpose:** Build and register a KDED plugin named `statusnotifierwatcher`, and generate DBus adaptor/interface glue from XML specs.
- **Important symbols/config:**
  - `qt_add_dbus_adaptor(...)` generates adaptor code for watcher DBus API from `kf6_org.kde.StatusNotifierWatcher.xml`.
  - `qt_add_dbus_interface(...)` generates client proxy `statusnotifieritem_interface` for `org.kde.StatusNotifierItem`.
  - `set_source_files_properties(... INCLUDE "systemtraytypedefs.h" CLASSNAME OrgKdeStatusNotifierItemInterface)` ensures generated interface includes custom DBus types and uses stable class name.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")` installs as a KDED module.
  - Logging category: `org.kde.plasma.statusnotifierwatcher` via `ecm_qt_declare_logging_category`.
- **Dependencies:** `Qt::DBus`, `KF6::DBusAddons`, `KF6::CoreAddons`, plus DBus interface XMLs from `KSTATUSNOTIFIERITEM_DBUS_INTERFACES_DIR`.
- **Integration role:** Connects runtime class implementation to KDE plugin system and DBus codegen pipeline.
- **Risks:** Build/runtime coupling to external XML path and DBus type include; mismatches in XML signatures vs local structs can break marshalling.
- **Study notes:** Track generated sources (`statusnotifierwatcheradaptor.*`, `statusnotifieritem_interface.*`) when debugging DBus behavior.

### `sources/desktop/plasma-workspace/statusnotifierwatcher/statusnotifierwatcher.cpp`
- **Purpose:** Runtime implementation of a DBus watcher service that tracks StatusNotifierItem registrations/unregistrations.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS_WITH_JSON(StatusNotifierWatcher, "statusnotifierwatcher.json")` wires plugin metadata + factory.
  - Constructor:
    - sets module name `StatusNotifierWatcher`,
    - publishes DBus object at `/StatusNotifierWatcher`,
    - configures `QDBusServiceWatcher` for unregistration events.
  - `RegisterStatusNotifierItem(const QString &serviceOrPath)`:
    - supports two call forms: object path (`/…`) or service name.
    - derives canonical ID `service + path`.
    - validates service presence and target object validity using generated `org::kde::StatusNotifierItem`.
    - emits `StatusNotifierItemRegistered`.
  - `serviceUnregistered(const QString &name)` removes all registered entries for that DBus service and emits `StatusNotifierItemUnregistered`.
  - Host API stubs: `RegisterStatusNotifierHost` no-op, `IsStatusNotifierHostRegistered()` always `true`, `ProtocolVersion()` returns `0`.
- **Dependencies:** Qt DBus runtime, generated interface/adaptor headers, KDED module base class.
- **Integration role:** Core process-level broker between tray item providers and tray consumers through DBus signals/properties.
- **Risks:**
  - Host registration is effectively unimplemented; behavior may rely on legacy compatibility assumptions.
  - No explicit duplicate-watch handling per service beyond item-id guard; service-level watch churn could occur.
  - Uses synchronous `.value()` on `isServiceRegistered`; failure handling is minimal.
- **Study notes:** Verify DBus spec expectations for `IsStatusNotifierHostRegistered`/`ProtocolVersion`; these hardcoded values may be intentional compatibility behavior.

### `sources/desktop/plasma-workspace/statusnotifierwatcher/statusnotifierwatcher.h`
- **Purpose:** Declares DBus-exposed KDED module API and watcher state.
- **Important symbols/config:**
  - Class: `StatusNotifierWatcher : public KDEDModule, protected QDBusContext`.
  - DBus-facing properties:
    - `RegisteredStatusNotifierItems` (`QStringList`)
    - `IsStatusNotifierHostRegistered` (`bool`)
    - `ProtocolVersion` (`int`)
  - DBus slots:
    - `RegisterStatusNotifierItem(const QString &service)`
    - `RegisterStatusNotifierHost(const QString &service)`
  - Signals for item/host registration changes.
  - State:
    - `QDBusServiceWatcher *m_serviceWatcher`
    - `QStringList m_registeredServices`
- **Dependencies:** `kdedmodule.h`, Qt DBus context and QObject macros/types.
- **Integration role:** Contract boundary for generated adaptor and external DBus clients.
- **Risks:** Header includes `QSet` but implementation uses `QStringList`; linear lookup/remove may become less efficient with many items.
- **Study notes:** Compare signal/property names against watcher XML to ensure exact DBus ABI match.

### `sources/desktop/plasma-workspace/statusnotifierwatcher/statusnotifierwatcher.json`
- **Purpose:** KDE plugin metadata + KDED lifecycle + DBus service naming.
- **Important symbols/config:**
  - `"X-KDE-DBus-ServiceName": "org.kde.StatusNotifierWatcher"`
  - `"X-KDE-Kded-autoload": true`
  - `"X-KDE-Kded-load-on-demand": false`
  - `"X-KDE-Kded-phase": 1`
  - Localized `Name`/`Description` for UI/plugin discovery.
- **Dependencies:** Consumed by KDE plugin loader and KDED startup sequencing.
- **Integration role:** Ensures watcher is started early and persistently, exposing well-known service name for tray ecosystem.
- **Risks:** Always-on autoload means failures can affect session startup behavior; service-name conflicts would be high impact.
- **Study notes:** Phase/autoload flags indicate this is foundational session infrastructure, not optional feature code.

### `sources/desktop/plasma-workspace/statusnotifierwatcher/systemtraytypedefs.h`
- **Purpose:** Defines DBus payload structs used by StatusNotifierItem interface bindings (images/tooltips).
- **Important symbols/config:**
  - `KDbusImageStruct { int width; int height; QByteArray data; }`
  - `typedef QList<KDbusImageStruct> KDbusImageVector`
  - `KDbusToolTipStruct { QString icon; KDbusImageVector image; QString title; QString subTitle; }`
- **Dependencies:** Qt core container/value types; referenced by generated DBus interface include path in CMake.
- **Integration role:** Type bridge for generated proxy code to understand non-primitive DBus arguments.
- **Risks:** No serialization operators or metatype registration shown in this file; those must exist elsewhere for DBus marshalling.
- **Study notes:** Locate corresponding `Q_DECLARE_METATYPE` and `operator<< / operator>>` implementations when tracing tooltip/icon transport bugs.

