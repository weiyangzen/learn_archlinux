# Research: sources/desktop/plasma-desktop/solid-device-automounter/kded/device_automounter.json

Source group: `group-012399-85d578a51844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/solid-device-automounter/kded/CMakeLists.txt`

- **Purpose:** Builds and installs the KDED automounter plugin target.
- **Important symbols/configuration:** `kded_device_automounter_SRCS`, `kconfig_add_kcfg_files(...)` (generates settings code from `DeviceSettings.kcfgc` and `AutomounterSettingsBase.kcfgc`), `kcoreaddons_add_plugin(...)`, `OUTPUT_NAME device_automounter`, install namespace `kf6/kded`.
- **Dependencies:** Links `Qt::DBus`, `KF6::CoreAddons`, `KF6::Service`, `KF6::ConfigCore`, `KF6::ConfigGui`, `KF6::DBusAddons`, `KF6::Solid`.
- **Integration role:** Produces the runtime module loaded by `kded6` under the KDE Frameworks plugin namespace.
- **Risks:** `${device_automounter_lib_SRCS}` is referenced but not defined in this file; build correctness depends on parent scope setup.
- **Study notes:** Follow where `device_automounter_lib_SRCS` is defined and inspect generated KConfig classes to understand settings schema and defaults.

## FILE: `sources/desktop/plasma-desktop/solid-device-automounter/kded/DeviceAutomounter.cpp`

- **Purpose:** Implements the KDED module that watches storage devices and automounts according to user/session policy.
- **Important symbols/configuration:** `K_PLUGIN_CLASS_WITH_JSON(DeviceAutomounter, "device_automounter.json")`, `init()`, `deviceAdded(const QString&)`, `deviceMountChanged(bool, const QString&)`, `automountDevice(...)`, `AutomounterSettings::Login` and `AutomounterSettings::Attach`.
- **Dependencies:** Solid device APIs (`DeviceNotifier`, `StorageAccess`, `StorageVolume`), Qt DBus (`QDBusConnection`, `QDBusMessage`), `QTimer`, KDED base/plugin system.
- **Integration role:** On startup, it either self-disables/unloads via DBus if automount is off, or subscribes to Solid signals and applies automount policy to existing and newly attached volumes.
- **Risks:** Frequent `m_settings->save()` calls on events may be chatty; autoload toggling/unload is asynchronous (`QDBus::NoBlock`); signal connection lifecycle depends on Solid object validity; duplicate MOC includes (`DeviceAutomounter.moc` and `moc_DeviceAutomounter.cpp`) can be fragile depending on build setup.
- **Study notes:** Verify how `shouldAutomountDevice()` decides login vs attach behavior; inspect error handling path for `sa->setup()` failures and whether retries/user prompts are handled elsewhere.

## FILE: `sources/desktop/plasma-desktop/solid-device-automounter/kded/DeviceAutomounter.h`

- **Purpose:** Declares the KDED module interface and slot-based event handlers.
- **Important symbols/configuration:** Class `DeviceAutomounter : public KDEDModule`, slots `init`, `deviceAdded`, `deviceMountChanged`, helper `automountDevice`, member `AutomounterSettings *m_settings`.
- **Dependencies:** `AutomounterSettings.h`, `KDEDModule`, `Solid::Device`.
- **Integration role:** Defines the module contract used by plugin loading and Qt signal/slot wiring from Solid notifier/storage access events.
- **Risks:** Raw pointer member ownership relies on QObject parenting (`new AutomounterSettings(this)` in cpp); safe in current pattern but tightly coupled to QObject lifetime semantics.
- **Study notes:** Review `AutomounterSettings` API surface to map each slot/helper call to persistent keys and policy semantics.

## FILE: `sources/desktop/plasma-desktop/solid-device-automounter/kded/device_automounter.json`

- **Purpose:** Plugin metadata for discovery, naming, localization, and KDED load policy.
- **Important symbols/configuration:** `KPlugin` block (localized `Name`/`Description`), `"X-KDE-Kded-autoload": true`, `"X-KDE-Kded-load-on-demand": false`, `"X-KDE-Kded-phase": 1`.
- **Dependencies:** Consumed by KDE plugin infrastructure and `K_PLUGIN_CLASS_WITH_JSON` in the C++ module.
- **Integration role:** Ensures module is loaded during early KDED phase and presented with translated metadata in KDE UI/plugin listings.
- **Risks:** Startup autoload with non-on-demand behavior increases session initialization responsibility; if policy disables automount, runtime must self-unload correctly (handled in cpp).
- **Study notes:** Cross-check phase ordering with other storage/notification modules to understand startup race or ordering assumptions.

