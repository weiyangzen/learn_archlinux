# Research: sources/desktop/plasma-desktop/kcms/runners/krunner/krunnersettingsbase.kcfgc

Source group: `group-011905-eeefca3b33fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/CMakeLists.txt`
- **Purpose**: Builds and installs the KRunner Settings KCM (QML-based KDE Control Module).
- **Important symbols/config**:
  - `kcmutils_add_qml_kcm(kcm_krunnersettings ...)` defines the module target and install namespace `plasma/kcms/desktop`.
  - `kcmutils_generate_module_data(...)` generates typed settings glue (`KRunnerSettingsData`) from KConfig headers/classes.
  - `kconfig_add_kcfg_files(... krunnersettingsbase.kcfgc ...)` generates `KRunnerSettingsBase` from KConfig schema.
  - Installs `krunnersettingsbase.kcfg` to `${KDE_INSTALL_KCFGDIR}`.
- **Dependencies**: `Qt::DBus`, `KF6::ConfigCore`, `KF6::I18n`, `KF6::KCMUtils`, `KF6::KCMUtilsQuick`.
- **Integration role**: Connects C++ backend, generated settings classes, and QML KCM packaging into Plasma desktop settings infrastructure.
- **Risks**:
  - Build/runtime breakage if generated files (`kcfg`, module data) drift from code usage.
  - DBus dependency is hard-required for config change notification path.
- **Study notes**: This file defines the entire module assembly pipeline; understanding the generated code steps is key to tracing settings behavior.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/Messages.sh`
- **Purpose**: Extracts translatable strings into `kcm_krunnersettings.pot`.
- **Important symbols/config**: Uses `$XGETTEXT` over `*.cpp`, `*.h`, `*.qml`; output via `$podir`.
- **Dependencies**: Translation tooling environment (`XGETTEXT`, `podir`) and source tree layout.
- **Integration role**: i18n extraction hook used in KDE localization workflows.
- **Risks**:
  - Uses command substitution + `find`; unusual filenames could be fragile.
  - Only scans listed extensions; strings elsewhere are skipped.
- **Study notes**: Small but critical for translation coverage; verify it is invoked by the project’s l10n pipeline.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/kcm_krunnersettings.json`
- **Purpose**: KDE plugin metadata for the KRunner settings KCM, including localized name/description.
- **Important symbols/config**:
  - `KPlugin.Name`, `KPlugin.Description`, `Icon: "krunner"`, `License: "GPL"`.
  - Extensive locale map for user-facing strings.
- **Dependencies**: Consumed by KDE plugin/KCM loading (`K_PLUGIN_CLASS_WITH_JSON` in C++).
- **Integration role**: Discovery/registration metadata shown in System Settings and plugin registries.
- **Risks**:
  - Metadata-key mistakes can prevent plugin discovery or show poor UX.
  - Localization consistency/quality depends on external translation maintenance.
- **Study notes**: This file is declarative and tightly coupled to runtime plugin registration in `krunnersettings.cpp`.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/krunnersettings.cpp`
- **Purpose**: Implements KCM backend logic: settings exposure, history management, and save-time notification.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(KRunnerSettings, "kcm_krunnersettings.json")` registers plugin.
  - Constructor initializes `KRunnerSettingsData`, opens `krunnerstaterc` group `PlasmaRunnerManager/History`, snapshots `m_historyKeys`.
  - `qmlRegisterUncreatableType<KRunnerSettingsBase>` exposes enums to QML.
  - `deleteAllHistory()` / `deleteHistoryGroup()` mutate history config and refresh keys.
  - `save()` calls base save and emits DBus `org.kde.kconfig.notify` `ConfigChanged` for `/krunnerrc` with `"Plugins"` hash key.
- **Dependencies**: Qt DBus, KConfig/KSharedConfig, KCMUtils Quick module infrastructure, generated `KRunnerSettingsData` and `KRunnerSettingsBase`.
- **Integration role**: Runtime bridge between QML UI and persistent KRunner config/history state; triggers downstream consumers via DBus after save.
- **Risks**:
  - DBus notification schema/path/key must match listeners; mismatch causes stale runtime behavior.
  - History key list refresh is manual (`configureClearHistoryButton()`), so missed calls can desync UI state.
- **Study notes**: Focus on save-notify contract and history storage location (`krunnerstaterc` vs `krunnerrc`), since they affect behavior across components.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/krunnersettings.h`
- **Purpose**: Declares `KRunnerSettings` KCM class interface exposed to QML and KCM runtime.
- **Important symbols/config**:
  - Inherits `KQuickManagedConfigModule`.
  - Q_PROPERTIES:
    - `krunnerSettings` (generated settings object),
    - `doesShowPluginButton` (launch-context-controlled constant),
    - `historyKeys` (notify signal `historyKeysChanged`).
  - `Q_INVOKABLE` history deletion methods for QML.
  - `save()` override slot.
- **Dependencies**: `KConfigGroup`, `KQuickManagedConfigModule`, generated classes forward declarations.
- **Integration role**: Defines API surface consumed by QML and module lifecycle hooks.
- **Risks**:
  - `nullUuid` constant appears unused in this snippet, indicating potential dead code/legacy residue.
  - Property semantics depend on constructor args contract (`openedFromPluginSettings` string).
- **Study notes**: Good entry point to map QML bindings to backend behavior before reading QML files.

### `sources/desktop/plasma-desktop/kcms/runners/krunner/krunnersettingsbase.kcfg`
- **Purpose**: Schema for persistent KRunner settings in `krunnerrc`.
- **Important symbols/config**:
  - `group "General"` entries:
    - `freeFloating` (`FreeFloating`, Bool, default `false`)
    - `historyBehavior` (Enum: `Disabled`, `ImmediateCompletion`, `CompletionSuggestion`; default `CompletionSuggestion`)
    - `retainPriorSearch` (`RetainPriorSearch`, Bool, default `true`)
- **Dependencies**: KDE KConfig XT codegen and runtime config loading.
- **Integration role**: Source of truth for generated settings class used by KCM backend/QML.
- **Risks**:
  - Enum choice/order changes can impact stored numeric values compatibility.
  - Divergence between schema defaults and UX expectations can create confusing behavior.
- **Study notes**: Distinguish this runtime config (`krunnerrc`) from history state file used elsewhere (`krunnerstaterc`).

### `sources/desktop/plasma-desktop/kcms/runners/krunner/krunnersettingsbase.kcfgc`
- **Purpose**: Codegen config for producing `KRunnerSettingsBase` C++ API from `.kcfg`.
- **Important symbols/config**:
  - `ClassName=KRunnerSettingsBase`
  - Enabled features: `Mutators`, `DefaultValueGetters`, `GenerateProperties`, `ParentInConstructor`, `GlobalEnums`, `Notifiers`.
- **Dependencies**: `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role**: Shapes generated class capabilities used by `KRunnerSettingsData` and QML/property binding flows.
- **Risks**:
  - Changing generation flags can silently alter ABI/API and signal/property behavior.
- **Study notes**: `GenerateProperties + Notifiers + GlobalEnums` explains why enums/properties are easy to surface into QML-backed KCM UI.

