# Research: sources/desktop/plasma-desktop/solid-device-automounter/kcm/device_automounter_kcm.json

Source group: `group-012398-f8c37052919b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/CMakeLists.txt)
- Purpose: Builds the Device Auto-Mount KCM plugin module and wires generated config/UI code.
- Important symbols/configuration: `TRANSLATION_DOMAIN="kcm_device_automounter"`, source list `kcm_device_automounter_SRCS`, `ki18n_wrap_ui(...)`, `kcmutils_generate_module_data(...)`, `kconfig_add_kcfg_files(...)`, `add_library(... MODULE ...)`, install path under `.../plasma/kcms/systemsettings_qwidgets`.
- Dependencies: Qt DBus; KDE Frameworks `CoreAddons`, `KCMUtils`, `Service`, `I18n`, `Solid`; generated settings classes from `.kcfgc`.
- Integration role: Produces loadable System Settings KCM plugin and binds it to KF6 module-data/settings infra.
- Risks: Builds depend on generated headers (`DeviceAutomounterData.h`, KConfig XT outputs); missing/renamed `.kcfgc` files break compile or runtime config binding.
- Study notes: Cross-check `../lib/DeviceSettings.kcfgc` and `../lib/AutomounterSettingsBase.kcfgc` to understand per-device/global settings schema.

## [DeviceAutomounterKCM.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/DeviceAutomounterKCM.cpp)
- Purpose: Main KCModule controller for UI lifecycle, state sync, save/defaults logic, and kded DBus control.
- Important symbols/configuration: `K_PLUGIN_FACTORY_WITH_JSON(...)`, members `m_settings`, `m_devices`, unmanaged change tracking `m_unmanagedChanges`, slots `load/save/defaults`, layout persistence via `LayoutSettings`.
- Dependencies: `KCModule`, Qt model/view + DBus, `AutomounterSettings`, `DeviceModel`, Solid types, generated `DeviceAutomounterData`.
- Integration role: Connects UI controls to model/settings, computes whether automounter service should be enabled, then sends DBus calls to `org.kde.kded6` (`setModuleAutoloading`, `loadModule`/`unloadModule`).
- Risks: `forgetSelectedDevices()` iterates `selectedIndexes()` (multi-column selection can cause duplicate handling); `enabled |= ...` uses bitwise OR on bools (works but easy to misread); DBus calls are `NoBlock` and ignore failures.
- Study notes: Validate behavior when kded is unavailable; inspect `unmanagedWidgetChangeState` usage to ensure unsaved-state UX remains correct.

## [DeviceAutomounterKCM.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/DeviceAutomounterKCM.h)
- Purpose: Declares KCModule subclass and UI slot surface.
- Important symbols/configuration: Inherits `KCModule` + `Ui::DeviceAutomounterKCM`; overrides `load/save/defaults`; private slots for forgetting devices and state updates; members `m_settings`, `m_devices`, `m_unmanagedChanges`.
- Dependencies: KDE KCM API, generated UI header, `AutomounterSettings`, `DeviceModel`.
- Integration role: Public plugin-facing class type used by plugin factory and System Settings loader.
- Risks: Mostly structural; behavior risk comes from slot implementations in `.cpp`.
- Study notes: Header confirms intended ownership model (`*const` pointers with QObject parents) and no custom destructor requirements.

## [DeviceAutomounterKCM.ui](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/DeviceAutomounterKCM.ui)
- Purpose: Defines KCM widget tree and user-facing control text.
- Important symbols/configuration: `QTreeView deviceView` (extended selection, sortable, expandable), `QPushButton forgetDevice` (default disabled), `QCheckBox kcfg_AutomountUnknownDevices`.
- Dependencies: Qt Widgets; KConfig dialog auto-binding by `kcfg_` naming convention.
- Integration role: Concrete UI consumed by `setupUi(widget())`; checkbox bound to `AutomounterSettings`.
- Risks: Extended selection + tree with multiple columns interacts with forget logic; copy text implies nuanced behavior that must stay aligned with backend semantics.
- Study notes: Sorting enabled on tree may affect user expectations about grouped rows and selection order.

## [DeviceModel.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/DeviceModel.cpp)
- Purpose: Implements hierarchical model of automountable devices (All/Attached/Disconnected) with per-column check states.
- Important symbols/configuration: Roles `UdiRole`, `TypeRole`; pseudo-root rows `RowAll/RowAttached/RowDetached`; slots `deviceAttached/deviceRemoved/reload`; methods `setAutomaticMountOnLogin/OnPlugin/Unknown`.
- Dependencies: `QAbstractItemModel`, Solid device APIs (`DeviceNotifier`, `StorageAccess`, `StorageVolume`), `AutomounterSettings`, i18n.
- Integration role: Core adapter between runtime device events + persisted automount settings and the KCM tree view.
- Risks: `addNewDevice()` uses `static int loadTryouts` shared across calls/devices; possible cross-device retry interference. `updateCheckedColumns()` emits range ending at `rowCount(parentIndex)` (likely off-by-one upper index). Debug `Q_ASSERT(hasDeviceInfo)` can abort in inconsistent timing windows.
- Study notes: Inspect ignored-device logic carefully (`!access->isIgnored() || !access->isAccessible()`) to verify intended inclusion rules; review async retry timing against kded settings update latency.

## [DeviceModel.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/DeviceModel.h)
- Purpose: Declares model API and internal categorization scheme.
- Important symbols/configuration: Enums for device type/roles/root rows; Qt model overrides; mutators for global automount toggles; slots `forgetDevice`, `reload`.
- Dependencies: Qt model base classes and `AutomounterSettings`.
- Integration role: Shared contract for KCM controller and view interactions.
- Risks: API exposes state mutators without explicit transaction boundaries; correctness depends on caller sequencing (`load`, `save`, signal reactions).
- Study notes: Design shows model is authoritative for check-state rendering, while persistent writes happen through `AutomounterSettings`.

## [LayoutSettings.kcfg](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/LayoutSettings.kcfg)
- Purpose: KConfig XT schema for UI layout persistence.
- Important symbols/configuration: Config file `device_automounter_kcmrc`; group `Layout`; entries `HeaderWidths` (`IntList`), `AttachedExpanded` default `true`, `DetachedExpanded` default `false`.
- Dependencies: KConfig XT code generation and runtime config backend.
- Integration role: Stores non-functional UI state (column widths, tree expansion) separate from automount policy settings.
- Risks: Schema changes can break backward compatibility for saved UI preferences.
- Study notes: Distinguishes presentation persistence from policy persistence (`AutomounterSettings`).

## [LayoutSettings.kcfgc](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/LayoutSettings.kcfgc)
- Purpose: KConfig XT generation directives for `LayoutSettings`.
- Important symbols/configuration: `ClassName=LayoutSettings`, `File=LayoutSettings.kcfg`, `Mutators=true`, `Singleton=true`.
- Dependencies: `kconfig_add_kcfg_files(...)` in CMake.
- Integration role: Generates static/singleton API (`LayoutSettings::self()`, setters/getters) used by KCM layout load/save.
- Risks: Singleton config object can hide lifecycle/order issues if used before expected load.
- Study notes: Confirms direct static-style use seen in `saveLayout()`/`loadLayout()`.

## [Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/Messages.sh)
- Purpose: Translation extraction script for this KCM.
- Important symbols/configuration: `$EXTRACTRC` over `.ui` and `.kcfg` into `rc.cpp`; `$XGETTEXT *.cpp` outputs `kcm_device_automounter.pot`.
- Dependencies: KDE l10n tooling environment variables and gettext tools.
- Integration role: Keeps UI/config/CPP strings available to translators and aligned with `TRANSLATION_DOMAIN`.
- Risks: Shell glob/find assumptions; missing tools/env variables can silently skip catalog generation in custom environments.
- Study notes: Domain/pot naming matches CMake domain definition.

## [device_automounter_kcm.json](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/solid-device-automounter/kcm/device_automounter_kcm.json)
- Purpose: Plugin metadata and System Settings categorization for the KCM.
- Important symbols/configuration: `KPlugin` block (`Name`, `Description`, `Icon`, bug URL, translations), `X-DocPath`, localized `X-KDE-Keywords`, `X-KDE-System-Settings-Parent-Category="removable-storage"`.
- Dependencies: KDE plugin loader, System Settings catalog, documentation path.
- Integration role: Drives discoverability/search, category placement, and localized presentation in UI.
- Risks: Metadata drift (wrong doc path/category/keywords) hurts discoverability; translation completeness impacts UX in non-English locales.
- Study notes: Confirms module identity string and user-facing taxonomy; pair with factory JSON loading in `DeviceAutomounterKCM.cpp`.

