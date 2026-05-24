# Research: sources/desktop/plasma-workspace/components/batterycontrol/batteriesnamesmonitor_p.cpp

Source group: `group-012490-d40681e51920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/components/batterycontrol/CMakeLists.txt`

- **Purpose:** Builds and installs a shared `batterycontrol` library plus its QML module and logging category metadata.
- **Important symbols/configuration:**
  - `batterycontrol_SRCS`: `batterycontrol.*`, `batteriesnamesmonitor_p.*`.
  - Logging category via `ecm_qt_declare_logging_category`:
    - identifier/export: `COMPONENTS::BATTERYCONTROL`
    - category: `org.kde.batterycontrol`
    - default severity: `Warning`
  - QML module: `URI org.kde.plasma.private.battery` with generated plugin source.
  - SONAME/version from `PROJECT_VERSION` and `PROJECT_VERSION_MAJOR`.
- **Dependencies:** `Qt::Core`, `Qt::Qml`, `Qt::DBus`, `KF6::Solid`, `KF6::Service`, `KF6::I18n`, plus ECM/KDE CMake helpers.
- **Integration role:** Exposes the model as a private Plasma QML backend component and installs logging category definitions for runtime diagnostics.
- **Risks:** Marked private QML URI implies internal API; downstream code should not rely on stability. Build/link will fail if KF6 Solid/Service/I18n or DBus stack is missing.
- **Study notes:** Logging category export and `ecm_qt_install_logging_categories` are key for tracing runtime behavior.

## `sources/desktop/plasma-workspace/components/batterycontrol/batteriesnamesmonitor_p.cpp`

- **Purpose:** Produces user-facing battery names, preferring real vendor/product names and falling back to stable localized placeholders (`Battery`, `Battery N`).
- **Important symbols/configuration:**
  - `BatteriesNamesMonitor::updateBatteryName(...)`
  - `m_namedBatteries` index allocator by UDI (lowest unused positive integer).
  - Suppresses product-based naming for primary power-supply batteries to avoid cryptic serial-like names.
- **Dependencies:** `Solid::Device`, `Solid::Battery`, `KLocalizedString` (`i18n`, `i18nc`), C++20 ranges sort.
- **Integration role:** Called from model `data()` for `PrettyName` role; keeps naming consistent across updates/removals.
- **Risks:** Fallback index selection is `O(n log n)` each new unnamed battery; likely acceptable due to small device counts. Name stability depends on timely `removeBatteryName(udi)` on removal.
- **Study notes:** Behavior intentionally treats `"Unknown Battery"` as unusable metadata.

## `sources/desktop/plasma-workspace/components/batterycontrol/batteriesnamesmonitor_p.h`

- **Purpose:** Private helper class declaration for battery display-name management.
- **Important symbols/configuration:**
  - `QString updateBatteryName(const Solid::Device&, Solid::Battery*)`
  - `void removeBatteryName(const QString &udi)`
  - `QMap<QString, uint> m_namedBatteries`
- **Dependencies:** Qt containers/types, Solid battery/device headers.
- **Integration role:** Internal utility owned by `BatteryControlModel` (`std::unique_ptr` in model header).
- **Risks:** Raw `Solid::Battery*` argument assumes caller provides valid interface pointer.
- **Study notes:** `_p` suffix indicates intended private/internal scope.

## `sources/desktop/plasma-workspace/components/batterycontrol/batterycontrol.cpp`

- **Purpose:** Implements `BatteryControlModel`, a QAbstractListModel + bindable-property backend for per-battery data and cumulative battery state, with DBus/Solid event wiring.
- **Important symbols/configuration:**
  - DBus service constants:
    - `org.kde.Solid.PowerManagement` (`/org/kde/Solid/PowerManagement`)
    - `org.freedesktop.PowerManagement` for AC/power-save status.
  - Role data in `data()`: `Percent`, `Capacity`, `Energy`, `PluggedIn`, `IsPowerSupply`, `ChargeState`, `PrettyName`, `Type`.
  - Dynamic device handling: `deviceAdded`, `deviceRemoved`, `m_batterySources`, `m_batteryPositions`, `m_internalBatteries`.
  - Cumulative metrics: `updateOverallBattery()` computes `m_percent`, `m_state`, `m_pluggedIn`, `m_hasCumulative`.
  - Charge-threshold heuristics normalize `NoCharge` near threshold to `FullyCharged` (kernel/UPower quirks).
- **Dependencies:** Qt model APIs, Qt DBus async calls/watchers, Solid device notifier/interfaces, KDE i18n and logging category.
- **Integration role:** Core runtime logic feeding QML battery UI with both list-level and aggregate power info; reacts to hardware hotplug and power-management service lifecycle.
- **Risks:**
  - `data()` does not guard `index.isValid()` / bounds before indexing `m_batterySources[index.row()]`.
  - Update slots use `m_batteryPositions[udi]`; missing key would default-insert `0`, risking wrong-row `dataChanged` on race/stale signals.
  - On service loss, cached values remain until overwritten; consumers may temporarily see stale remaining-time/threshold info.
  - State assignment in `updateOverallBattery()` relies on known charge-state combinations; unusual/unknown states could leave prior `m_state`.
- **Study notes:** Primary batteries are inserted first in model order; this is intentional for UX consistency. Extensive `qCDebug` logging is available through `org.kde.batterycontrol`.

## `sources/desktop/plasma-workspace/components/batterycontrol/batterycontrol.h`

- **Purpose:** Declares QML-exposed `BatteryControlModel` API, roles, charge-state enum, slots/signals, and bindable properties.
- **Important symbols/configuration:**
  - `QML_ELEMENT` and Q_PROPERTIES:
    - `hasCumulative`, `hasBatteries`, `pluggedIn`, `hasInternalBatteries`, `state`, `chargeStopThreshold`, `remainingMsec`, `smoothedRemainingMsec`, `percent`
  - Enums:
    - `BatteryRoles` (model roles)
    - `ChargeStateEnum` (`NoCharge`, `Charging`, `Discharging`, `FullyCharged`)
  - Bindable storage via `Q_OBJECT_BINDABLE_PROPERTY(_WITH_ARGS)` macros.
  - Ownership fields: `std::unique_ptr<BatteriesNamesMonitor>`, `std::unique_ptr<QDBusServiceWatcher>`.
- **Dependencies:** Qt model/object bindable system, DBus pending call type, QML registration, Solid battery interface.
- **Integration role:** Public contract between C++ backend and QML consumers within the module.
- **Risks:** API shape tightly couples role/property names to QML usage; renames are breaking. `QHash<QString, uint> m_batteryPositions` uses unsigned index type while Qt model indexes are `int` (minor type-safety footgun).
- **Study notes:** This header defines the observable surface; most runtime semantics (ordering, DBus behavior, aggregation rules) are implemented in `batterycontrol.cpp`.

