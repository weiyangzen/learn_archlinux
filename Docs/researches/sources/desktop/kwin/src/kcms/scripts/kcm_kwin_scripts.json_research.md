# Research: sources/desktop/kwin/src/kcms/scripts/kcm_kwin_scripts.json

Source group: `group-011273-931ac2ebbcbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kwin/src/kcms/scripts/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/CMakeLists.txt)
- **Purpose:** Build and install the `kcm_kwin_scripts` QML KCM (System Settings module) for managing KWin scripts.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_kwin_scripts"`, `kcmutils_add_qml_kcm(... INSTALL_NAMESPACE plasma/kcms/systemsettings)`, `target_sources(module.cpp, kwinscriptsdata.cpp)`, install of `kwinscripts.knsrc` into `KNSRCDIR`.
- **Dependencies:** Qt DBus and KDE Frameworks modules (`I18n`, `KCMUtils*`, `Package`), matching runtime behavior in `module.cpp`.
- **Integration role:** Registers this KCM into Plasma System Settings and ensures KNewStuff source config (`kwinscripts.knsrc`) is shipped for script discovery/import.
- **Risks:** Build/link coupling is tight to KF6 APIs; namespace or framework version drift can break loading or UI integration.
- **Study notes:** Cross-check with `kcm_kwin_scripts.json` and plugin factory in `module.cpp` to verify metadata/build naming alignment.

### [sources/desktop/kwin/src/kcms/scripts/Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/Messages.sh)
- **Purpose:** Extract translatable strings from UI/resources/C++/QML into `kcm_kwin_scripts.pot`.
- **Important symbols/config:** Uses `$EXTRACTRC` for `.rc/.ui/.kcfg`, `$XGETTEXT` for `.cc/.cpp/.h/.qml`, temporary `rc.cpp`.
- **Dependencies:** KDE translation tooling environment variables and Unix `find`.
- **Integration role:** Feeds localization pipeline for this KCM’s strings.
- **Risks:** Shebang is `#!bin/sh` (missing leading `/`), which may fail if executed directly; relies on shell expansion and tool vars being correctly set by build tooling.
- **Study notes:** Confirm whether this script is invoked via interpreter explicitly (which would mask shebang issue).

### [sources/desktop/kwin/src/kcms/scripts/kcm_kwin_scripts.json](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/kcm_kwin_scripts.json)
- **Purpose:** KPlugin metadata for the KCM (name, description, icon, keywords, category placement).
- **Important symbols/config:** `BugReportUrl`, localized `Name`/`Description`, `X-KDE-Keywords`, `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `windowmanagement`, weight `50`.
- **Dependencies:** Consumed by KDE plugin/KCM loading (`K_PLUGIN_FACTORY_WITH_JSON` in `module.cpp`).
- **Integration role:** Controls discoverability in System Settings and search indexing across locales.
- **Risks:** Wayland-only visibility means users on non-Wayland Qt platforms won’t see this KCM; metadata/key mismatches can prevent plugin load or search hits.
- **Study notes:** Validate consistency between JSON plugin id/name and CMake target/factory registration.

### [sources/desktop/kwin/src/kcms/scripts/kwinscripts.knsrc](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/kwinscripts.knsrc)
- **Purpose:** KNewStuff source definition for downloadable KWin scripts.
- **Important symbols/config:** `ProvidersUrl=https://autoconfig.kde.org/ocs/providers.xml`, `ContentWarning=Executables`, `Categories=Kwin Scripts Plasma 6`, `Uncompress=kpackage`, `KPackageStructure=KWin/Script`.
- **Dependencies:** KNewStuff/OCS provider infrastructure and KPackage installer semantics.
- **Integration role:** Enables GHNS-backed script acquisition inside the KCM.
- **Risks:** Remote provider availability/trust is external; executable content warning is security-relevant by design.
- **Study notes:** Check category naming against KDE Store taxonomy to ensure results appear as expected.

### [sources/desktop/kwin/src/kcms/scripts/kwinscriptsdata.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/kwinscriptsdata.cpp)
- **Purpose:** Data helper (`KCModuleData`) for script metadata enumeration and “defaults state” calculation.
- **Important symbols/config:** Opens `kwinrc`; searches packages in both `kwin-wayland/scripts/` and `kwin/scripts/`; checks `[Plugins]` entries `<pluginId>Enabled` against `isEnabledByDefault()`.
- **Dependencies:** `KSharedConfig`, `KConfigGroup`, `KPackage::PackageLoader`, `KPluginMetaData`.
- **Integration role:** Supplies plugin list and default-state logic to the KCM/module layer.
- **Risks:** Duplicate plugin IDs across the two directories could create ambiguous behavior; defaults logic depends on stable key naming convention.
- **Study notes:** Confirm runtime precedence/order when same plugin appears in both lookup paths.

### [sources/desktop/kwin/src/kcms/scripts/kwinscriptsdata.h](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/kwinscriptsdata.h)
- **Purpose:** Declares `KWinScriptsData` API used by the KCM.
- **Important symbols/config:** `isDefaults() override`, `pluginMetaDataList()`, `KSharedConfigPtr m_kwinConfig`.
- **Dependencies:** `KCModuleData`, `KPluginMetaData`, `KSharedConfig`.
- **Integration role:** Clean separation of config/package discovery logic from UI/controller code.
- **Risks:** Constructor is non-explicit about config path variability; behavior is tied to `kwinrc`.
- **Study notes:** Review how `isDefaults()` is propagated to `setRepresentsDefaults` in `Module`.

### [sources/desktop/kwin/src/kcms/scripts/module.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/module.cpp)
- **Purpose:** Main KCM controller (`KQuickConfigModule`) handling model lifecycle, import/configure/delete/save flows.
- **Important symbols/config:**  
  - UI state: `setButtons(Apply | Default)`, `setNeedsSave`, `setRepresentsDefaults`.  
  - Model config source: `kwinrc` group `"Plugins"`.  
  - Import: `KPackage::PackageJob::update("KWin/Script", selectedFile)`.  
  - Delete: pending list + `PackageJob::uninstall("KWin/Script", pluginId, rootPath)`.  
  - Post-save runtime refresh: DBus call to `org.kde.KWin /Scripting org.kde.kwin.Scripting.start`.
- **Dependencies:** Qt DBus/widgets, KCM/KPluginModel, KPackage jobs, KConfig/KLocalizedString.
- **Integration role:** Bridges QML UI actions to package operations, config persistence, and KWin scripting restart.
- **Risks:**  
  - Multiple async uninstall jobs each can call `load()`, causing repeated reloads/race-like UI churn.  
  - Uninstall error handling checks `errorString().isEmpty()` instead of error code, which may be less robust.  
  - `setNeedsSave(false)` after import may hide unrelated pending state if not carefully sequenced.
- **Study notes:** Inspect corresponding QML to verify how `errorMessage/infoMessage/pendingDeletions` are surfaced and whether concurrent operations are guarded.

### [sources/desktop/kwin/src/kcms/scripts/module.h](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/src/kcms/scripts/module.h)
- **Purpose:** Declares KCM module interface, QML-facing properties/invokables, and message/deletion signals.
- **Important symbols/config:** Q_PROPERTY exports `model`, `pendingDeletions`, `errorMessage`, `infoMessage`; Q_INVOKABLEs for import, GHNS refresh, configure, deletion toggle.
- **Dependencies:** `KQuickConfigModule`, `KPluginModel`, `KPluginMetaData`, `KPackage`, Qt meta-object system.
- **Integration role:** Public contract between backend logic and QML frontend.
- **Risks:** `pendingDeletions()` returns by value (copy); `canDeleteEntry()` uses writability heuristic only (not full uninstall capability check).
- **Study notes:** Verify whether QML relies on value semantics for `pendingDeletions` and whether additional capability checks are needed before exposing delete actions.

