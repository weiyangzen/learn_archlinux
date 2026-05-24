# Research: sources/desktop/kwin/src/kcms/virtualkeyboard/virtualkeyboardsettings.kcfgc

Source group: `group-011279-ddce6858c368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/CMakeLists.txt`
- **Purpose:** Build-definition for the Virtual Keyboard KCM (KConfig Module) in KWin/System Settings.
- **Important symbols/config:** `TRANSLATION_DOMAIN`, `kcmutils_generate_module_data(...)`, `kconfig_add_kcfg_files(...)`, `qt_add_dbus_interface(...)`, `kcmutils_add_qml_kcm(...)`.
- **Dependencies:** KDE Frameworks (`KF6::I18n`, `KF6::KCMUtils`, `KF6::Service`, `KF6::KCMUtilsQuick`) and `Qt::DBus`.
- **Integration role:** Wires generated settings classes (`VirtualKeyboardData`, `VirtualKeyboardSettings`) and generated DBus proxy (`virtualkeyboard_interface`) into the QML KCM plugin target `kcm_virtualkeyboard`.
- **Risks:** Build can break if DBus XML path (`${CMAKE_BINARY_DIR}/src/org.kde.kwin.VirtualKeyboard.xml`) or kcfg generation inputs drift; generated code coupling is high.
- **Study notes:** This file is the authoritative map of codegen pipeline (kcfg + DBus) and runtime linkage for this module.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/Messages.sh`
- **Purpose:** Extract translatable strings into `kcm_virtualkeyboard.pot`.
- **Important symbols/config:** `$XGETTEXT`, `find . -name *.cpp -o -name *.h -o -name *.qml`.
- **Dependencies:** KDE i18n extraction tooling/environment (`$XGETTEXT`, `$podir`).
- **Integration role:** Translation maintenance hook for this KCM’s C++/QML/UI text.
- **Risks:** Shell `find` expression has broad matching and no explicit parentheses; usually fine but can be fragile across shell/tool variants.
- **Study notes:** Confirms translation scope includes both backend and QML UI files.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/kcm_virtualkeyboard.json`
- **Purpose:** KPlugin metadata for discovery, presentation, localization, categorization, and platform gating.
- **Important symbols/config:** `KPlugin` block (`Name`, `Description`, `Icon`, `BugReportUrl`), `FormFactors`, `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, `X-KDE-System-Settings-Parent-Category: "keyboard"`, `X-DocPath`.
- **Dependencies:** KDE plugin loader/System Settings metadata conventions.
- **Integration role:** Controls how/where the KCM appears and on which platform (Wayland only), with extensive i18n strings and keywords.
- **Risks:** Metadata drift (wrong category/doc path/keywords) impacts discoverability; Wayland-only gate means module intentionally hidden on non-Wayland.
- **Study notes:** This is policy/UI metadata, not runtime logic, but critical for user-facing integration.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/kcmvirtualkeyboard.cpp`
- **Purpose:** Core implementation of the KCM backend and virtual-keyboard selection model.
- **Important symbols/config:**  
  - `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `KcmVirtualKeyboard` and `VirtualKeyboardData`.  
  - `KcmVirtualKeyboard` ctor registers QML types and initializes DBus mode state from KWin.  
  - `save()` persists config via base class then applies mode through DBus `setMode(...)`.  
  - `VirtualKeyboardsModel` queries services with `X-KDE-Wayland-VirtualKeyboard` property and prepends a `None` entry.
- **Dependencies:** `KQuickManagedConfigModule`, `VirtualKeyboardData/Settings` (generated), `KApplicationTrader`/`KService`, i18n (`i18n`), `QStandardPaths`, DBus proxy `KWinVirtualKeyboard`.
- **Integration role:** Bridge between System Settings UI, persisted `kwinrc` config, service discovery of input methods, and live KWin DBus control.
- **Risks:**  
  - `data()` bounds check uses `index.row() > m_services.count()`; this allows `== count` through and may index out of range (likely bug risk).  
  - Mode is applied on `save()` only; runtime mode changes before save are staged, not immediate.  
  - Matching input methods by `endsWith(<desktopEntryName>.desktop)` depends on path/string shape.
- **Study notes:** Key control flow is “load current mode from DBus -> let UI edit settings/mode -> save config + push mode to KWin”.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/kcmvirtualkeyboard.h`
- **Purpose:** Public declarations for the KCM class and `QAbstractListModel` used by QML.
- **Important symbols/config:**  
  - `VirtualKeyboardsModel::DesktopFileNameRole`.  
  - `KcmVirtualKeyboard` Q_PROPERTIES: `settings`, `model`, `dbusInterface`, `mode`.  
  - `modeChanged` signal and `save()` override.
- **Dependencies:** Qt model/object system, KDE config module base, `virtualkeyboard.h` DBus wrapper.
- **Integration role:** Exposes C++ state and model to QML declaratively.
- **Risks:** `mode` property type is enum class exposed through DBus int property elsewhere; conversion consistency must remain aligned.
- **Study notes:** Header cleanly separates persisted settings (`VirtualKeyboardSettings`) vs runtime control (`KWinVirtualKeyboard`).

## `sources/desktop/kwin/src/kcms/virtualkeyboard/virtualkeyboard.cpp`
- **Purpose:** Construct DBus interface wrapper bound to KWin service/object.
- **Important symbols/config:** `OrgKdeKwinVirtualKeyboardInterface("org.kde.KWin", "/VirtualKeyboard", sessionBus())`.
- **Dependencies:** Generated DBus interface class (`virtualkeyboard_interface.h`) and Qt DBus session bus.
- **Integration role:** Single point creating the transport proxy used by the KCM.
- **Risks:** Hardcoded service/path requires DBus contract stability with KWin.
- **Study notes:** Very thin wrapper; most behavior comes from generated interface + remote service.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/virtualkeyboard.h`
- **Purpose:** Type-safe wrapper class for KWin virtual keyboard DBus interface, exposed to QML.
- **Important symbols/config:**  
  - `QML_ELEMENT` registration marker.  
  - Properties mirrored from DBus (`active`, `mode`, `visible`, `available`, `activeClientSupportsTextInput`).  
  - `enum class VirtualKeyboardMode { Off, TouchOnly, On }`.
- **Dependencies:** `qqmlregistration.h`, generated `virtualkeyboard_interface.h`.
- **Integration role:** Provides QML-friendly API and enum semantics on top of generated DBus interface.
- **Risks:** Enum numeric ordering must remain compatible with DBus `mode` integer semantics in KWin.
- **Study notes:** The class itself adds minimal logic; primary value is API shaping for QML and stronger typing in KCM code.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/virtualkeyboardsettings.kcfg`
- **Purpose:** Declarative config schema for this KCM’s persisted setting in `kwinrc`.
- **Important symbols/config:** file `kwinrc`, group `Wayland`, entry `InputMethod` of type `Path`.
- **Dependencies:** KDE KConfigXT generation pipeline.
- **Integration role:** Source of generated `VirtualKeyboardSettings` read/write API used by `VirtualKeyboardData`.
- **Risks:** Schema/key renames would break compatibility with existing user config unless migrated.
- **Study notes:** Only `InputMethod` is persisted here; mode appears handled live via DBus rather than this kcfg schema.

## `sources/desktop/kwin/src/kcms/virtualkeyboard/virtualkeyboardsettings.kcfgc`
- **Purpose:** Codegen control file for `VirtualKeyboardSettings` class generation.
- **Important symbols/config:** `ClassName=VirtualKeyboardSettings`, `GenerateProperties=true`, `Mutators=true`, `Notifiers=true`, `ParentInConstructor=true`.
- **Dependencies:** KConfigXT generator (`kconfig_add_kcfg_files`).
- **Integration role:** Ensures generated settings class is Qt-property friendly for QML/KCM binding and change tracking.
- **Risks:** Generator-option changes can alter ABI/API expectations in `kcmvirtualkeyboard.cpp`.
- **Study notes:** Confirms design intent: generated settings object is actively bound into Qt/QML patterns, not just plain getters/setters.

