# Research: sources/desktop/plasma-desktop/kcms/gamecontroller/gamecontrolleremulationsettings.kcfg

Source group: `group-011872-dab37f6ffe60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/CMakeLists.txt`
- **Purpose:** Builds the `kcm_gamecontroller` Plasma KCM plugin and wires translation/logging/config generation.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN="kcm_gamecontroller"`, `kcmutils_add_qml_kcm(...)`, `kconfig_target_kcfg_file(... gamecontrolleremulationsettings.kcfg ...)`, logging category export/install.
- **Dependencies:** KDE Frameworks (`CoreAddons`, `KCMUtils`, `KCMUtilsQuick`, `I18n`), Qt Quick/DBus, SDL2, libudev.
- **Integration role:** Declares all model/device/module sources and links runtime stack used by QML KCM.
- **Risks:** Broad dependency surface (SDL2 + udev + DBus) raises portability/packaging sensitivity.
- **Study notes:** This file is the best map of module composition and generated artifacts (`GameControllerEmulationSettings`, `logging.h`).

## `sources/desktop/plasma-desktop/kcms/gamecontroller/Messages.sh`
- **Purpose:** i18n extraction script for KCM strings.
- **Important symbols/configuration:** Uses `$EXTRACTRC` on `*.kcfg`, `$XGETTEXT` on `*.cpp`/`*.qml`, outputs `kcm_gamecontroller.pot`.
- **Dependencies:** KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Feeds localization pipeline for UI and config-derived strings.
- **Risks:** Backtick+`find` usage is shell-fragile with unusual filenames; relies on tool env being set.
- **Study notes:** Confirms translatable surface includes both C++ and QML.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/axesmodel.cpp`
- **Purpose:** Table model exposing axis/trigger values for a selected `Device`.
- **Important symbols/configuration:** Fixed row mapping constants (`kLeftAxisIndex=0`, `kRightAxisIndex=2`, triggers at `4/5`), signal handlers emit `dataChanged`.
- **Dependencies:** Qt model API, `Device` signals/axis getters, `KLocalizedString` for header text.
- **Integration role:** Backend model for axis readout in KCM UI.
- **Risks:** `rowCount()` uses `device->axisCount()`, but `data()` hardcodes only first 6 rows; extra axes show empty values.
- **Study notes:** Emits updates at row granularity, not full reset, so UI refresh path is efficient.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/axesmodel.h`
- **Purpose:** Declares `AxesModel` QAbstractTableModel.
- **Important symbols/configuration:** `Q_PROPERTY(Device *device ... REQUIRED)`, slots for left/right axis and trigger changes.
- **Dependencies:** Qt model base class and `device.h`.
- **Integration role:** QML-constructible model type for axis table.
- **Risks:** Raw `Device*` ownership is external; correctness depends on `setDevice()` lifecycle discipline.
- **Study notes:** Required property indicates expected explicit binding from QML.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/axesproxymodel.cpp`
- **Purpose:** Concatenates `AxesModel` and `HatModel` into one table view.
- **Important symbols/configuration:** Inherits `QConcatenateTablesProxyModel`, creates owned `m_axesModel` + `m_hatModel`, overrides vertical header numbering.
- **Dependencies:** Qt proxy model framework, `AxesModel`, `HatModel`.
- **Integration role:** Provides unified motion input table (axes + POV hats) for UI simplicity.
- **Risks:** Assumes both source models share compatible single-column semantics.
- **Study notes:** Device assignment is forwarded to both child models, keeping them in lockstep.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/axesproxymodel.h`
- **Purpose:** Header for concatenated axes+hat proxy model.
- **Important symbols/configuration:** `Q_PROPERTY(Device *device ... REQUIRED)`, private pointers to source models.
- **Dependencies:** Qt concatenate proxy model and `Device`.
- **Integration role:** Single QML model type hiding multi-source composition details.
- **Risks:** No null checks in `setDevice()` path here; relies on child model robustness.
- **Study notes:** Comment documents intent clearly: row concatenation, not column merging.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/buttonmodel.cpp`
- **Purpose:** Table model exposing button pressed state for a `Device`.
- **Important symbols/configuration:** Connects `Device::buttonStateChanged(int)` to row-level `dataChanged`; display values are `"PRESSED"` or `"-"`.
- **Dependencies:** Qt model API, `Device` button query APIs, `KLocalizedString`.
- **Integration role:** Drives button status table in KCM.
- **Risks:** `headerData()` vertical path uses `m_device->buttonName(section)` without null guard (relies on Qt not asking when rowCount=0).
- **Study notes:** Model updates are incremental and event-driven, matching SDL event cadence.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/buttonmodel.h`
- **Purpose:** Declares `ButtonModel` table model.
- **Important symbols/configuration:** Required `device` property and `onButtonStateChanged(int)` slot.
- **Dependencies:** Qt model class and `device.h`.
- **Integration role:** QML-registered type for button readout.
- **Risks:** External device lifetime management remains a central assumption.
- **Study notes:** API mirrors `AxesModel`/`HatModel`, suggesting consistent QML usage patterns.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/device.cpp`
- **Purpose:** Core runtime wrapper around SDL joystick/gamecontroller APIs, with translated names and event handlers.
- **Important symbols/configuration:** Static translated lookup tables (`kJoystickTypeNames`, `kControllerTypeNames`, `kButtonNames`, connection types), `open()/close()`, axis/button/hat event methods.
- **Dependencies:** SDL2 joystick/controller/hidapi, libudev matcher helper, Qt types/signals, KDE i18n/logging.
- **Integration role:** Stateful hardware abstraction consumed by all models (`ButtonModel`, `AxesModel`, `HatModel`, `DeviceModel`).
- **Risks:** `open()` calls `SDL_JoystickGetVendor/Product/Path` immediately after `SDL_JoystickOpen` without null check; `buttonState` index guard uses `index > m_buttonCount` (likely off-by-one); mapping tables must stay synced with SDL enums.
- **Study notes:** Connection-type detection uses HID interface number heuristic (`-1` Bluetooth, `>=0` USB, `-2` unknown).

## `sources/desktop/plasma-desktop/kcms/gamecontroller/device.h`
- **Purpose:** Declares `Device` QObject API and signals for controller state.
- **Important symbols/configuration:** Q_PROPERTY exports type/controller/connection and live axis/trigger values; `ConnectionType` enum; friend `DeviceModel`.
- **Dependencies:** Qt core/math classes, SDL event/controller/joystick headers.
- **Integration role:** Central contract between SDL polling layer and QML-facing models.
- **Risks:** Several properties are `CONSTANT` though underlying hardware context can change (e.g., reconnect path); `connectionTypeChanged` exists but not emitted in shown code.
- **Study notes:** Friend access allows `DeviceModel` to dispatch private event handlers directly from SDL events.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/devicemodel.cpp`
- **Purpose:** Singleton list model that initializes SDL, polls events, tracks connected devices.
- **Important symbols/configuration:** Poll intervals (`100ms` active, `2000ms` idle), static `initialized`, event switch handling add/remove/button/axis/hat/controller events.
- **Dependencies:** Qt model/timer, SDL event loop, `Device`.
- **Integration role:** Global source-of-truth for device discovery and event fanout to per-device objects.
- **Risks:** In joystick button branch, condition checks `m_devices.value(event.jaxis.which)` instead of `event.jbutton.which` (likely typo); polling model implies timing-based rather than callback-based updates.
- **Study notes:** Interval is shortened only when at least one non-virtual device is present.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/devicemodel.h`
- **Purpose:** Declares singleton `DeviceModel` list model API.
- **Important symbols/configuration:** `instance()` static singleton, roles (`TextRole`, `IDRole`, `TypeRole`), `count` property with `devicesChanged`.
- **Dependencies:** Qt model/QML engine, SDL joystick ID type, `Device`.
- **Integration role:** QML singleton backing device picker lists and device lookup by ID.
- **Risks:** `TypeRole` is declared but not returned in `roleNames()/data()` (possible dead API contract).
- **Study notes:** Singleton comment documents why multiple instances would lose SDL events.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/gamecontrolleremulationsettings.kcfg`
- **Purpose:** Defines persisted KConfig setting for KWin gamecontroller plugin enablement.
- **Important symbols/configuration:** File target `kwinrc`, group `Plugins`, bool entry `gamecontrollerEnabled` default `true`.
- **Dependencies:** KDE KConfigXT codegen pipeline.
- **Integration role:** Source schema used to generate `GameControllerEmulationSettings` class consumed by KCM.
- **Risks:** Writes into shared `kwinrc` plugin group; naming collisions/behavior coupling with KWin plugin loader are possible.
- **Study notes:** Only one setting exists, so KCM scope is currently toggle-focused rather than calibration persistence.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/gamecontrollermoduledata.cpp`
- **Purpose:** Implements module relevance logic (`KCModuleData`) based on device presence.
- **Important symbols/configuration:** Connects `DeviceModel::devicesChanged` to `updateRelevance()`, sets relevant if `rowCount > 0`.
- **Dependencies:** KCModuleData, `DeviceModel`.
- **Integration role:** Lets System Settings hide/deprioritize module when no controllers are connected.
- **Risks:** Relevance depends on polling cadence; visibility may lag by up to poll interval.
- **Study notes:** Simple, side-effect-free policy function.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/gamecontrollermoduledata.h`
- **Purpose:** Header for `GameControllerModuleData`.
- **Important symbols/configuration:** Private `updateRelevance()` helper.
- **Dependencies:** `KCModuleData`.
- **Integration role:** Companion object registered in plugin factory to support `X-KDE-System-Settings-Uses-ModuleData`.
- **Risks:** Minimal; relies on singleton model availability.
- **Study notes:** No additional state beyond inherited relevance flag.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/hatmodel.cpp`
- **Purpose:** Table model exposing POV hat X/Y positions.
- **Important symbols/configuration:** `rowCount = hatCount * 2`, each hat mapped to 2 rows; `onHatPositionChanged(index)` updates paired rows.
- **Dependencies:** Qt model API, `Device::hatPosition/hatCount`, i18n.
- **Integration role:** Captures directional-pad style inputs when exposed as hats, not buttons.
- **Risks:** Assumes index emitted by device is valid; no explicit bounds check before `index()` calls.
- **Study notes:** Axis-like formatting mirrors `AxesModel`, easing UI composition.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/hatmodel.h`
- **Purpose:** Declares `HatModel`.
- **Important symbols/configuration:** Required `device` property and `onHatPositionChanged(int)` slot.
- **Dependencies:** Qt model and `Device`.
- **Integration role:** QML model type for hat telemetry.
- **Risks:** Same external lifetime coupling via raw `Device*`.
- **Study notes:** File comment explains why hats matter for D-pad reporting differences.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/kcm.cpp`
- **Purpose:** Main KCM module implementation and QML type registration.
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON(...)`, URI `org.kde.plasma.gamecontroller.kcm`, DBus calls to `org.kde.KWin /Plugins LoadPlugin/UnloadPlugin`, uses generated `GameControllerEmulationSettings`.
- **Dependencies:** KCM/KPlugin/KConfig APIs, Qt DBus/QML registration, all model classes.
- **Integration role:** Bridges UI actions to persisted setting + live KWin plugin load state.
- **Risks:** `setPluginEnabled()` saves config and fires async DBus without checking call result; UI may report enabled while runtime load fails.
- **Study notes:** Registers `DeviceModel` as singleton and other models as creatable QML types.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/kcm.h`
- **Purpose:** Declares `KCMGameController` module interface.
- **Important symbols/configuration:** `pluginEnabled` Q_PROPERTY with notifier, unique_ptr to emulation settings.
- **Dependencies:** `KQuickConfigModule`.
- **Integration role:** Exposes toggle state/mutator to QML.
- **Risks:** Only notifier is emitted on local setter path; external config changes are not observed here.
- **Study notes:** Narrow surface indicates most behavior lives in supporting models and DBus side effects.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/kcm_gamecontroller.json`
- **Purpose:** Plugin metadata, discoverability text, categorization, and System Settings behavior flags.
- **Important symbols/configuration:** `X-KDE-System-Settings-Parent-Category=input-devices`, `X-KDE-System-Settings-Uses-ModuleData=true`, `X-KDE-Test-Module=true`, rich localized `Name/Description/Keywords`.
- **Dependencies:** KDE plugin metadata loader and translation infrastructure.
- **Integration role:** Controls how module appears, is searchable, and how module-data relevance is honored.
- **Risks:** Metadata drift can break bug routing or doc paths (`X-DocPath` still references joystick docs).
- **Study notes:** Confirms module evolved from joystick lineage (`component=kcm_joystick`, joystick-centric keywords).

## `sources/desktop/plasma-desktop/kcms/gamecontroller/udevmatcher.cpp`
- **Purpose:** Converts device path into comparable udev-style ID for matching SDL hidapi entries.
- **Important symbols/configuration:** `kDevicePathKey="DEVPATH"`, sysfs path derivation for `hidraw*`/`event*`, upward path walk until segment starts with digit.
- **Dependencies:** libudev, C string utilities, logging.
- **Integration role:** Used by `Device::getJoystickHidInfo` to disambiguate multiple same VID/PID devices and infer connection type.
- **Risks:** `sys_path` may remain uninitialized for unexpected path formats; traversal assumes non-empty slash positions and digit-prefixed ID segments.
- **Study notes:** Logic is intentionally heuristic and Linux-specific; tightly coupled to current sysfs naming patterns.

## `sources/desktop/plasma-desktop/kcms/gamecontroller/udevmatcher.h`
- **Purpose:** Declares `UDevMatcher` utility class.
- **Important symbols/configuration:** Single static API `deviceToUdevId(const std::string&)`.
- **Dependencies:** C++ string/memory headers.
- **Integration role:** Isolates udev matching concern from `Device`.
- **Risks:** Thin interface exposes no error channel beyond empty string.
- **Study notes:** Keep this boundary in mind when auditing connection-type detection failures.

