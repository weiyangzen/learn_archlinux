# Research: sources/desktop/kwin/src/kcms/desktop/kcm_kwin_virtualdesktops.json

Source group: `group-011265-769219db8727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/desktop/CMakeLists.txt`
- **Purpose:** Build and install the Virtual Desktops KCM (`kcm_kwin_virtualdesktops`) and generate settings code from KConfigXT.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_kwin_virtualdesktops"`, source list in `kcm_kwin_virtualdesktops_PART_SRCS`, `kconfig_add_kcfg_files(... virtualdesktopssettings.kcfgc ...)`, `kcmutils_add_qml_kcm(...)`.
- **Dependencies:** `Qt::DBus`, `KF6::I18n`, `KF6::KCMUtils`, `KF6::KCMUtilsQuick`, `kcmkwincommon`.
- **Integration role:** Wires this KCM into KDE build system and installs `virtualdesktopssettings.kcfg` into `${KDE_INSTALL_KCFGDIR}`.
- **Risks:** Relative source paths (`../../virtualdesktopsdbustypes.cpp`) are fragile if directory layout changes.
- **Study notes:** This file defines the module boundary and immediate runtime/library surface.

### `sources/desktop/kwin/src/kcms/desktop/Messages.sh`
- **Purpose:** Extract translatable strings into a POT file.
- **Important symbols/config:** `$XGETTEXT` over `*.cpp` and `*.qml`, output `kcm_kwin_virtualdesktops.pot`.
- **Dependencies:** KDE i18n extraction tooling (`xgettext` wrapper env from ECM/KF).
- **Integration role:** Localization pipeline hook for this KCM.
- **Risks:** If file extensions or paths change, strings may stop being extracted.
- **Study notes:** Translation domain must match CMake define and JSON/plugin metadata usage.

### `sources/desktop/kwin/src/kcms/desktop/animationsmodel.cpp`
- **Purpose:** Manage selection/enabling of virtual-desktop-switch animation effects via `EffectsModel`.
- **Important symbols/config:** `animationEnabled`, `animationIndex`, `currentConfigurable`, defaults tracking; filter in `shouldStore()` by category string `"Virtual Desktop Switching Animation"`.
- **Dependencies:** `EffectsModel`, `KConfigGroup/KSharedConfig` (`kwinrc` `[Plugins]`), Qt model roles (`ConfigurableRole`, `EnabledByDefaultRole`, `ServiceNameRole`).
- **Integration role:** Presents effect choices to QML and persists enabled effect state.
- **Risks:** Category string matching is text-based and brittle; `isDefaults()` only checks selected effect’s default flag (can miss disabled-state nuances).
- **Study notes:** Save path disables all effects except selected one; `needsSave()` compares desired state to current config keys `<serviceName>Enabled`.

### `sources/desktop/kwin/src/kcms/desktop/animationsmodel.h`
- **Purpose:** Public interface for animation settings model exposed to QML.
- **Important symbols/config:** Q_PROPERTY set for current/default states; overrides `shouldStore`; methods `load/save/defaults/isDefaults/needsSave`.
- **Dependencies:** Inherits `EffectsModel`.
- **Integration role:** Contract layer used by `VirtualDesktopsData` and `VirtualDesktops` KCM controller.
- **Risks:** Internal state (`m_animationIndex=-1`) requires callers to handle invalid index safely.
- **Study notes:** Signal design is property-driven; good entry point for behavior tracing.

### `sources/desktop/kwin/src/kcms/desktop/desktopsmodel.cpp`
- **Purpose:** D-Bus-backed list model for virtual desktops (IDs, names, rows), with two-way sync logic.
- **Important symbols/config:** Service/interface/path constants for `org.kde.KWin.VirtualDesktopManager`; user/server divergence flags (`m_userModified`, `m_serverModified`); async save pipeline in `syncWithServer()`.
- **Dependencies:** Qt DBus stack (`QDBus*`), custom DBus types (`DBusDesktopDataStruct/Vector`), i18n (`i18ncp`), `QAbstractListModel`.
- **Integration role:** Core state machine between UI edits and compositor state, including restart/reconnect handling.
- **Risks:** Heavily signal-order dependent; relies on server-emitted change signals to converge after async calls. Multiple async paths increase race/edge-case complexity.
- **Study notes:** Key behavior split: live-follow server until user edits; once edited, track deltas and allow explicit overwrite via `syncWithServer()`.

### `sources/desktop/kwin/src/kcms/desktop/desktopsmodel.h`
- **Purpose:** API/contract for the virtual desktops model.
- **Important symbols/config:** Roles `Id`, `DesktopRow`, `IsDefault`; Q_PROPERTY flags (`ready`, `error`, `userModified`, `serverModified`, `rows`, `desktopCount`); invokables for create/remove/rename/sync.
- **Dependencies:** `QAbstractListModel`, DBus type header.
- **Integration role:** QML-facing model and control surface for desktop list/layout editing.
- **Risks:** Public mutators depend on `ready()` and internal sync state; misuse from QML can produce no-op behavior if not ready.
- **Study notes:** Class-level comment clearly documents intended conflict-resolution semantics.

### `sources/desktop/kwin/src/kcms/desktop/kcm_kwin_virtualdesktops.json`
- **Purpose:** KPlugin metadata for System Settings discovery, naming, translations, and categorization.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `BugReportUrl`), `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `windowmanagement`, weight `60`, doc path.
- **Dependencies:** KDE plugin metadata loader and System Settings indexing.
- **Integration role:** Governs where/when KCM appears and provides localized UI strings/search keywords.
- **Risks:** Wayland-only visibility may surprise users on X11; metadata drift can break discoverability.
- **Study notes:** Large localization surface; keyword lists are important for settings search.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktops.cpp`
- **Purpose:** Main KCM controller wiring data models/settings into `KQuickManagedConfigModule`.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, `setButtons(Apply|Default|Help)`, DBus `reloadConfig` signal on save.
- **Dependencies:** `VirtualDesktopsData`, `DesktopsModel`, `AnimationsModel`, generated `VirtualDesktopsSettings`, KF6 KCM framework, Qt DBus.
- **Integration role:** Entry point loaded by plugin system; orchestrates `load/save/defaults`, save-needed checks, and animation config/about actions.
- **Risks:** Save flow depends on compositor availability and DBus reliability; partial save success across models is possible.
- **Study notes:** `isSaveNeeded()` combines model-level dirty checks instead of only KConfigXT dirty state.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktops.h`
- **Purpose:** Header for KCM controller class.
- **Important symbols/config:** Q_PROPERTY exports for models/settings; slots `load/save/defaults`, plus animation action helpers.
- **Dependencies:** `KQuickManagedConfigModule`, Qt model base types.
- **Integration role:** Defines QML-visible API and module lifecycle hooks.
- **Risks:** Minimal in header; lifecycle correctness depends on implementation and `m_data` ownership.
- **Study notes:** Simple facade; most logic delegated to `VirtualDesktopsData`.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktopsdata.cpp`
- **Purpose:** Aggregate module data object holding settings + two models and coordinating async load semantics.
- **Important symbols/config:** Disables default `KCModuleData::aboutToLoad` behavior; forwards `EffectsModel::loaded` to `KCModuleData::loaded`.
- **Dependencies:** `KCModuleData`, `VirtualDesktopsSettings`, `DesktopsModel`, `AnimationsModel`.
- **Integration role:** Central state bundle consumed by `VirtualDesktops` controller.
- **Risks:** Load-complete signaling tied to animations model readiness; if effects loading fails/hangs, module readiness may degrade.
- **Study notes:** Constructor eagerly calls both model `load()` methods.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktopsdata.h`
- **Purpose:** Declaration for module data aggregator.
- **Important symbols/config:** Accessors for settings/desktops/animations; `isDefaults()` override requiring all three to be default.
- **Dependencies:** `KCModuleData`.
- **Integration role:** Single ownership point simplifying controller logic.
- **Risks:** None major; correctness depends on subcomponent implementations.
- **Study notes:** Good map of KCM internal composition.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktopssettings.kcfg`
- **Purpose:** KConfigXT schema for virtual desktop related settings in `kwinrc`.
- **Important symbols/config:** Groups `Windows`, `Plugins`, `Script-desktopchangeosd`; entries like `RollOverDesktops`, `PerOutputVirtualDesktops`, OSD toggles and delay.
- **Dependencies:** KConfigXT code generation and kwinrc runtime config.
- **Integration role:** Typed settings backing for generated `VirtualDesktopsSettings` used by KCM.
- **Risks:** Key names must exactly match KWin consumers; typo in label text (`Duraton`) indicates minor UX/i18n quality issue.
- **Study notes:** Distinguishes core window behavior settings from script/plugin OSD settings.

### `sources/desktop/kwin/src/kcms/desktop/virtualdesktopssettings.kcfgc`
- **Purpose:** Generation config for `VirtualDesktopsSettings` C++ class.
- **Important symbols/config:** `ClassName=VirtualDesktopsSettings`, `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`.
- **Dependencies:** `kconfig_add_kcfg_files` in CMake.
- **Integration role:** Controls generated API shape (QObject properties + setters/getters) consumed by KCM/QML.
- **Risks:** Changing generation flags can break ABI/API expectations in QML/C++.
- **Study notes:** Confirms why settings object is directly QML-friendly.

