# Research: sources/desktop/kwin/src/plugins/nightlight/nightlightdbusinterface.cpp

Source group: `group-011363-7c7dacd411dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/nightlight/CMakeLists.txt`
- Purpose: Builds and installs the KWin `nightlight` plugin and its generated artifacts.
- Important symbols/configuration: `kcoreaddons_add_plugin`, DBus adaptor generation via `qt_add_dbus_adaptor`, logging category `KWIN_NIGHTLIGHT`, KConfig codegen for `NightLightSettings` and `NightLightState`.
- Dependencies: `kwin`, `KNightTime`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`, Qt DBus/codegen macros.
- Integration role: Wires source files + generated files into one plugin in `kwin/plugins`; installs `.kcfg` and DBus XML for runtime/tooling.
- Risks: Build-time coupling to generated headers/adaptors; if XML/kcfg changes are out of sync with code, compile/runtime API drift can occur.
- Study notes: This file is the authoritative map of what is hand-written vs generated in this plugin.

## `sources/desktop/kwin/src/plugins/nightlight/constants.h`
- Purpose: Central numeric defaults/limits for Night Light behavior.
- Important symbols/configuration: `MIN_TEMPERATURE`, `DEFAULT_DAY_TEMPERATURE` (6500), `DEFAULT_NIGHT_TEMPERATURE` (4500), transition duration limits.
- Dependencies: None besides namespace usage.
- Integration role: Shared constants used by manager logic for clamping and defaults.
- Risks: Hard-coded values duplicated in docs/XML comments could diverge.
- Study notes: `MSC_DAY` exists but not shown as used in provided files.

## `sources/desktop/kwin/src/plugins/nightlight/main.cpp`
- Purpose: Plugin factory entry point for KWin.
- Important symbols/configuration: `NightLightManagerFactory`, `Q_PLUGIN_METADATA(... "metadata.json")`, `create()` returning `NightLightManager`.
- Dependencies: KWin `PluginFactory`, Qt plugin metadata/moc.
- Integration role: Runtime hook that allows KWin to instantiate Night Light manager.
- Risks: Minimal; failures here would prevent plugin load entirely.
- Study notes: Clean separation: construction responsibility is only in factory.

## `sources/desktop/kwin/src/plugins/nightlight/metadata.json`
- Purpose: Plugin metadata defaults.
- Important symbols/configuration: `"EnabledByDefault": true`.
- Dependencies: Consumed by plugin loader via metadata in `main.cpp`.
- Integration role: Ensures Night Light plugin is on unless user/system disables it.
- Risks: Behavior surprises if distro/user expects opt-in.
- Study notes: Very minimal metadata; capability details are elsewhere.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightdbusinterface.cpp`
- Purpose: Implements DBus API surface and property change signaling for Night Light.
- Important symbols/configuration: `announceChangedProperties`, service/object registration at `org.kde.KWin.NightLight` and `/org/kde/KWin/NightLight`, inhibitor cookie tracking, preview/stopPreview forwarding.
- Dependencies: `NightLightManager`, generated `NightLightAdaptor`, Qt DBus (`QDBusContext`, `QDBusServiceWatcher`, `QDBusConnection`).
- Integration role: External control/inspection bridge for plasmashell and other clients; translates manager state changes into DBus `PropertiesChanged`.
- Risks:
  - `isAvailable()` hardcoded `true` with TODO indicates API may not reflect real capability.
  - Inhibitor logic depends on DBus service identity; unusual client patterns could hold multiple locks.
  - Service name ownership conflicts could break registration.
- Study notes: Strong signal-to-property wiring; good place to inspect externally visible behavior.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightdbusinterface.h`
- Purpose: Declares DBus object, properties, and control slots.
- Important symbols/configuration: `Q_CLASSINFO("D-Bus Interface", "org.kde.KWin.NightLight")`, read-only properties, slots `inhibit/uninhibit/preview/stopPreview`, inhibitor bookkeeping members.
- Dependencies: Qt QObject + DBus context/watcher; `NightLightManager`.
- Integration role: Contract boundary aligning C++ methods with DBus XML/adaptor.
- Risks: Any signature/property mismatch with XML/adaptor generation causes API inconsistency.
- Study notes: `QMultiHash<QString,uint>` design allows multiple inhibition locks per service.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightmanager.cpp`
- Purpose: Core Night Light runtime logic: config load, schedule evaluation, inhibition, transitions, gamma application.
- Important symbols/configuration:
  - Transition tuning: `QUICK_ADJUST_DURATION=2000`, `TEMPERATURE_STEP=50`.
  - Timers: quick adjust, slow update start, slow update, preview timer.
  - Schedule/state: `KDarkLightScheduleProvider`, persisted `NightLightState`.
  - External UX hooks: OSD DBus notifications and global shortcut action.
- Dependencies: KWin app/session/output backend, `sampleColorTemperature`, KConfig watcher, KNightTime scheduler, Qt timers/DBus.
- Integration role: Orchestrator between settings, time schedule, session/output lifecycle, and DBus interface.
- Risks:
  - `uninhibit()` decrements reference count without local floor check; relies on callers staying balanced.
  - Time-calculation failure path logs critical and deactivates updates (`diff <= 0`).
  - Comments mention older multi-mode model while implementation has `Constant`/`DarkLight` only.
- Study notes: `hardReset()` + `resetAllTimers()` are key lifecycle entry points (startup, wake, output add, config change).

## `sources/desktop/kwin/src/plugins/nightlight/nightlightmanager.h`
- Purpose: Public/internal interface for Night Light manager plugin.
- Important symbols/configuration: `NightLightMode { Constant, DarkLight }`, state/query methods, signals for all externally observed state changes.
- Dependencies: `Plugin` base, constants, KConfig watcher, forward declarations for scheduler/state/timers.
- Integration role: Defines contract consumed by DBus interface and KWin plugin runtime.
- Risks:
  - Doc comments still describe legacy modes (Automatic/Location/Timings/Constant), inconsistent with enum.
  - `m_isGloballyInhibited` adds separate inhibit path that must stay coherent with ref-count logic.
- Study notes: Header comments are partially stale; trust enum + implementation over prose.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightsettings.kcfg`
- Purpose: Declarative persistent user settings schema.
- Important symbols/configuration: Group `NightColor`; entries `Active`, `Mode` (`KWin::NightLightMode`), `DayTemperature`, `NightTemperature`.
- Dependencies: KConfigXT codegen and `NightLightMode` enum mapping.
- Integration role: Backing store for runtime `NightLightSettings::self()->load()` in manager.
- Risks: Group name legacy (`NightColor`) intentionally kept until Plasma 7; migration burden later.
- Study notes: Default active is `false`; plugin enabled-by-default does not imply feature active-by-default.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightsettings.kcfgc`
- Purpose: KConfigXT codegen instructions for settings class.
- Important symbols/configuration: `ClassName=NightLightSettings`, `Singleton=true`, `Mutators=true`, `UseEnumTypes=true`, include `nightlightmanager.h`.
- Dependencies: Requires enum visibility at generation/compile time.
- Integration role: Produces typed settings API used in `NightLightManager::readConfig()`.
- Risks: Tight include dependency on manager header can amplify rebuild surface.
- Study notes: Enum-typed settings reduce string/int mismatch risk.

## `sources/desktop/kwin/src/plugins/nightlight/nightlightstate.kcfg`
- Purpose: Declarative state (not user preference) persistence for scheduler provider.
- Important symbols/configuration: Writes to `kwinstaterc` with `stateConfig="true"`, group `NightLight`, entry `State` (string).
- Dependencies: KConfigXT state-target codegen (`NightLightState` class).
- Integration role: Stores/restores dark/light schedule provider state across restarts.
- Risks: Serialized state format is opaque here; compatibility depends on provider expectations.
- Study notes: Introduced with 2025 copyright; newer than core settings schema.

## `sources/desktop/kwin/src/plugins/nightlight/org.kde.KWin.NightLight.xml`
- Purpose: DBus introspection/interface definition for clients and adaptor generation.
- Important symbols/configuration: Methods `inhibit`, `uninhibit`, `preview`, `stopPreview`; properties for inhibition, enable/run status, temperatures, mode, daylight, transition timings.
- Dependencies: Used by `qt_add_dbus_adaptor` in CMake and by DBus clients.
- Integration role: Formal external API contract for Night Light control/status.
- Risks:
  - Mode documentation is stale (`0..3 automatic/location/timings/constant`) vs current two-mode enum.
  - Comment drift can mislead client developers even if wire types still work.
- Study notes: Treat method/property names/types as canonical; treat descriptive comments cautiously where they conflict with code.

