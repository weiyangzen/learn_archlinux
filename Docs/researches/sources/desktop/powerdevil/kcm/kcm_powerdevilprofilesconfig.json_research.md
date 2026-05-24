# Research: sources/desktop/powerdevil/kcm/kcm_powerdevilprofilesconfig.json

Source group: `group-013226-fe4374c8db15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/kcm/CMakeLists.txt`
- **Purpose:** Defines the `kcm_powerdevilprofilesconfig` KCM target and compiles the local KCM sources.
- **Important symbols/config:** `TRANSLATION_DOMAIN` set to `kcm_powerdevilprofilesconfig`; `kcmutils_add_qml_kcm(...)` creates a QML-backed KCModule plugin.
- **Dependencies:** Links Qt DBus plus KDE Frameworks (`AuthCore`, `KCMUtils`, `Kirigami`, `I18n`, `ItemModels`, `Solid`) and internal `powerdevilcore`.
- **Integration role:** Build-time glue for the PowerDevil settings module loaded by System Settings.
- **Risks:** Link/dependency drift can break runtime features (DBus/KAuth/Solid-dependent UI behavior).

## `sources/desktop/powerdevil/kcm/ExternalServiceSettings.cpp`
- **Purpose:** Runtime bridge for external power services/settings not handled by profile skeletons, mainly battery charge thresholds and battery conservation mode.
- **Important symbols/config:** `ChargeThresholdUnsupported = -1`; `executeChargeThresholdHelperAction(...)` wraps KAuth helper calls (`getthreshold`, `setthreshold`, `getconservationmode`, `setconservationmode`).
- **Dependencies:** `KAuth::Action/ExecuteJob`, Solid battery discovery, Qt signals/slots, QPointer lifetime guards, debug logging.
- **Integration role:** Called by `PowerKCM::load/save`; emits `settingsChanged` and capability signals used by QML/KCM state.
- **Risks:** Uses synchronous `job->exec()` calls (possible UI blocking); helper errors reset/rollback state; reconnect-warning heuristic depends on current battery charge-state visibility.
- **Study notes:** Good pattern for privileged setting writes with rollback on failure and explicit “saved vs current” state tracking.

## `sources/desktop/powerdevil/kcm/ExternalServiceSettings.h`
- **Purpose:** Public QObject API for external battery-related settings and save/load lifecycle.
- **Important symbols/config:** Properties for `chargeStartThreshold`, `chargeStopThreshold`, `batteryConservationMode`; capability query methods (`is...Supported()`); `settingsChanged` contract.
- **Dependencies:** QObject metaobject system, KAuth job callback type, optional `QWindow` parent for auth dialogs.
- **Integration role:** Exposed through `PowerKCM::externalServiceSettings` to UI and KCM save logic.
- **Risks:** Support-state is inferred from sentinel values; if helper protocol changes, support detection can silently degrade.

## `sources/desktop/powerdevil/kcm/Messages.sh`
- **Purpose:** Translation extraction script for C++ headers/sources and QML in this directory.
- **Important symbols/config:** `XGETTEXT` over `*.cpp/*.h/*.qml`; outputs `kcm_powerdevilprofilesconfig.pot`.
- **Dependencies:** KDE l10n tooling environment variables (`$XGETTEXT`, `$podir`).
- **Integration role:** i18n pipeline support for this KCM.
- **Risks:** Simple `find` expression may include unintended files if directory layout changes.

## `sources/desktop/powerdevil/kcm/PowerButtonActionModel.cpp`
- **Purpose:** List model of user-selectable power-button/lid actions with translated names/icons and enum values.
- **Important symbols/config:** `appendAction(...)` gatekeeps actions by runtime capability (`canSuspend`, `canHibernate`); roles: `icon`, `name`, `value`, `iconName`.
- **Dependencies:** `PowerDevil::PowerManagement`, `PowerDevil::PowerButtonAction`, Qt model APIs, `KLocalizedString`.
- **Integration role:** Backing models for multiple comboboxes in `PowerKCM` (auto suspend, critical battery, power button, lid).
- **Risks:** `ToggleScreenOnOff` currently stores value of `TurnOffScreen` (possible semantic mismatch in persisted action value).
- **Study notes:** Clean separation of UI-visible labels/icons from backend enum values.

## `sources/desktop/powerdevil/kcm/PowerButtonActionModel.h`
- **Purpose:** Declaration of list model and default action set.
- **Important symbols/config:** Constructor default initializer list includes all major actions; internal `Data` stores `name/iconName/value`.
- **Dependencies:** `powerdevilenums.h`, Qt model primitives.
- **Integration role:** Reusable action model class for different policy contexts.
- **Risks:** `Data::value` is `uint`; depends on enum underlying type assumptions (checked by `static_assert` in `.cpp`).

## `sources/desktop/powerdevil/kcm/PowerKCM.cpp`
- **Purpose:** Main KCM implementation: owns settings objects/models, discovers hardware/service capabilities, and coordinates load/save.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`; `PowerConfigData` creates `GlobalSettings` + 3 `ProfileSettings` (`AC`, `Battery`, `LowBattery`); DBus watcher on `org.kde.Solid.PowerManagement`; plugin capability probing via `isActionSupported`.
- **Dependencies:** KCM framework (`KQuickManagedConfigModule`, `KCModuleData`), PowerDevil daemon headers/settings, DBus, Solid, Kirigami tablet mode watcher.
- **Integration role:** Central controller exposed to QML via many `Q_PROPERTY`s and model objects; triggers daemon `refreshStatus` after save.
- **Risks:** Some DBus checks use blocking waits (`waitForFinished`) in ctor path; power-button presence is hardcoded true (`HACK`); service availability directly affects feature state.
- **Study notes:** Capability-driven UI construction is strong: runtime gating for actions, batteries, profiles, and service status.

## `sources/desktop/powerdevil/kcm/PowerKCM.h`
- **Purpose:** Public interface for KCM and config-data container.
- **Important symbols/config:** Extensive `Q_PROPERTY` surface for QML (supported actions, presence flags, service status, model pointers, external settings support flags).
- **Dependencies:** KDE config module base classes and Qt metaobject system.
- **Integration role:** Contract between backend C++ and QML frontend.
- **Risks:** Large property surface increases signal/consistency burden; missing `supportedActionsChanged` emissions would stale UI state (definition exists but no obvious emit in shown code).

## `sources/desktop/powerdevil/kcm/PowerProfileModel.cpp`
- **Purpose:** Async DBus-backed model listing available platform power profiles plus “Leave unchanged”.
- **Important symbols/config:** DBus call to `.../Actions/PowerProfile` method `profileChoices`; canonical internal choices: `power-saver`, `balanced`, `performance`.
- **Dependencies:** Qt DBus async watcher/reply, Qt model APIs, i18n.
- **Integration role:** Supplies selectable profile values for per-profile settings UI.
- **Risks:** If DBus call fails, model remains empty/uninitialized except no fallback; availability filtering assumes string IDs stay stable.
- **Study notes:** Correctly resets model inside async callback (`beginResetModel/endResetModel`).

## `sources/desktop/powerdevil/kcm/PowerProfileModel.h`
- **Purpose:** Declaration of DBus-populated profile list model.
- **Important symbols/config:** Roles: `Name`, `IconName`, `Value`; `Data` triple of translated label, themed icon key, backend value.
- **Dependencies:** Qt list model types.
- **Integration role:** Narrow data adapter for profile choice controls.
- **Risks:** Role mapping uses decoration/display semantics; consumers must bind to provided role names.

## `sources/desktop/powerdevil/kcm/SleepModeModel.cpp`
- **Purpose:** Runtime-generated list of sleep modes supported by current platform/power stack.
- **Important symbols/config:** Adds `SuspendToRam`, `HybridSuspend`, `SuspendThenHibernate`; subtitle text varies by battery presence.
- **Dependencies:** `PowerDevil::PowerManagement` capability methods, `PowerDevil::SleepMode` enum, Qt model APIs, i18n.
- **Integration role:** Supplies sleep-mode options in KCM UI, aligned with machine capabilities.
- **Risks:** No explicit fallback entry when none supported; UI must handle empty model.

## `sources/desktop/powerdevil/kcm/SleepModeModel.h`
- **Purpose:** Declaration of sleep-mode list model.
- **Important symbols/config:** Roles: `name`, `subtext`, `value`; constructor requires runtime context (`PowerManagement*`, battery presence bool).
- **Dependencies:** `powerdevilenums.h`, Qt model classes.
- **Integration role:** Lightweight view-model for sleep behavior selection.
- **Risks:** Stored `uint value` relies on enum underlying-type compatibility (validated in `.cpp`).

## `sources/desktop/powerdevil/kcm/kcm_powerdevilprofilesconfig.json`
- **Purpose:** Plugin metadata manifest for System Settings KCM registration, presentation, categorization, search terms, and localization strings.
- **Important symbols/config:** `KPlugin` name/description/icon/form factor; `X-DocPath`; `X-KDE-System-Settings-Parent-Category`; `X-KDE-Weight`; large multilingual `X-KDE-Keywords`.
- **Dependencies:** KDE plugin loader and System Settings metadata conventions.
- **Integration role:** Controls discoverability, translated UI labeling, and placement in settings hierarchy.
- **Risks:** Very large keyword/translation blocks are maintenance-heavy and can drift from actual feature set; metadata mismatch impacts discoverability rather than core runtime logic.


