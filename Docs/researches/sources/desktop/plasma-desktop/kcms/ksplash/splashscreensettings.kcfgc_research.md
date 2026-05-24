# Research: sources/desktop/plasma-desktop/kcms/ksplash/splashscreensettings.kcfgc

Source group: `group-011887-c4f043366653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/CMakeLists.txt`
- **Purpose:** Builds and installs the Splash Screen KCM (`kcm_splashscreen`) and its generated settings/data classes.
- **Important symbols/configuration:**
  - `TRANSLATION_DOMAIN="kcm_splashscreen"` for i18n catalog routing.
  - `kcmutils_add_qml_kcm(kcm_splashscreen SOURCES kcm.cpp)` defines a QML-based KCM plugin target.
  - `kcmutils_generate_module_data(...)` generates `SplashScreenData` wrapper around `SplashScreenSettings`.
  - `kconfig_add_kcfg_files(... splashscreensettings.kcfgc ...)` generates config class code from KConfigXT files.
  - Installs `splashscreensettings.kcfg` and `ksplash.knsrc` into KDE standard dirs.
- **Dependencies:** KF6 CoreAddons/ConfigGui/KCMUtilsQuick/I18n/NewStuffCore/Package, Plasma/PlasmaQuick, Qt DBus.
- **Integration role:** Wiring layer between source code, generated config code, and runtime metadata/distribution files.
- **Risks:** Build breaks if generated files or install paths drift; runtime feature loss if `ksplash.knsrc` is not installed.
- **Study notes:** Track how `kcmutils_generate_module_data` output is consumed in `kcm.cpp` (`SplashScreenData` usage).

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/Messages.sh`
- **Purpose:** Extracts translatable strings for this KCM into `kcm_splashscreen.pot`.
- **Important symbols/configuration:**
  - `EXTRACTRC` runs on `*.kcfg` and appends to `rc.cpp`.
  - `XGETTEXT` scans `*.cpp` and `*.qml`.
- **Dependencies:** KDE translation tooling (`$EXTRACTRC`, `$XGETTEXT`), shell `find`.
- **Integration role:** Part of l10n pipeline; ensures UI/config labels are available to translators.
- **Risks:** Missed files if naming/layout changes; stale POT if script not run by translation workflow.
- **Study notes:** Confirm QML files actually exist in this module path, since script expects them.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/kcm.cpp`
- **Purpose:** Core KCM runtime logic for listing, selecting, testing, installing/uninstalling splash themes.
- **Important symbols/configuration:**
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_splashscreen.json" ...)` exports plugin + `SplashScreenData`.
  - `s_nonePluginName("None")` sentinel for “no splash screen”.
  - `SplashScreenSortModel::lessThan(...)` custom sort keeps “None” as last visible item.
  - Roles on `QStandardItemModel`: `PluginNameRole`, `ScreenshotRole`, `DescriptionRole`, `UninstallableRole`, `PendingDeletionRole`.
  - `availablePackages("splashmainscript")` discovers LookAndFeel packages with splash component.
  - `ghnsEntryChanged(...)` handles KNewStuff install/delete updates in model.
  - `save()` applies pending deletions via `KPackage::PackageJob::uninstall` and writes engine (`none` vs `KSplashQML`).
  - `test(plugin)` runs `ksplashqml <plugin> --test` through `QProcess`.
- **Dependencies:** Qt model/process/path APIs; KF i18n/plugin infra; KPackage loader/job; KNS entry status; generated `SplashScreenData`/`SplashScreenSettings`.
- **Integration role:** Bridge between QML UI, persistent settings (`ksplashrc`), KPackage theme storage, and GHNS events.
- **Risks:**
  - Uses string sentinel `"None"` in multiple places; accidental mismatch would break “disable splash” behavior.
  - `m_packageRoot` updated during package ingestion; uninstall root correctness depends on model population path.
  - External process `ksplashqml` failures surfaced only via stderr/error signals.
  - Package discovery trusts directory names from generic data locations; malformed packages can appear in list.
- **Study notes:** Review accompanying QML to see how roles/properties are consumed and where `PendingDeletionRole` is toggled.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/kcm.h`
- **Purpose:** Declares `KCMSplashScreen` API exposed to QML and KCM infrastructure.
- **Important symbols/configuration:**
  - Q_PROPERTIES: `splashScreenSettings`, `splashSortedModel`, `testing`.
  - Public `Roles` enum maps model data keys.
  - Q_INVOKABLE: `sortModelPluginIndex`, `ghnsEntryChanged`.
  - Slots override lifecycle: `load`, `save`, `defaults`; plus `test`.
  - Signals: `testingChanged`, `testingFailed`, `error`.
- **Dependencies:** `KQuickManagedConfigModule`, `KNSCore::Entry`, `KPackage::Package`, Qt proxy/model/process forward declarations.
- **Integration role:** Contract for UI bindings and internal lifecycle operations.
- **Risks:** API stability for QML consumers depends on role/property naming staying consistent.
- **Study notes:** Cross-check enum roles with QML role names set in constructor to avoid mismatch regressions.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/kcm_splashscreen.json`
- **Purpose:** Plugin metadata for System Settings discovery, categorization, and localization.
- **Important symbols/configuration:**
  - `KPlugin` block: bug URL, icon, localized name/description.
  - `X-DocPath`: documentation entry point.
  - `X-KDE-Keywords` (+ localized variants): search indexing terms.
  - `X-KDE-System-Settings-Parent-Category="themes"` and `X-KDE-Weight=100`: placement/ordering.
- **Dependencies:** KDE plugin metadata parsing and System Settings shell behavior.
- **Integration role:** Makes KCM discoverable, searchable, and correctly categorized in the settings UI.
- **Risks:** Metadata drift (keywords/category/doc path) can reduce discoverability or misplace module.
- **Study notes:** Large localization block is data-heavy; edits should preserve JSON validity and translator-managed content.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/ksplash.knsrc`
- **Purpose:** KNewStuff source definition for downloadable splash screen content.
- **Important symbols/configuration:**
  - `Name` translations for store UI.
  - `Categories=Plasma 6 Splashscreens` selects content channel.
  - `ContentWarning=Executables` flags risk profile.
  - `Uncompress=kpackage`, `KPackageStructure=Plasma/LookAndFeel` define install format/structure.
  - `StandardResource=tmp` temporary resource handling.
- **Dependencies:** KNewStuff3 and KPackage subsystems.
- **Integration role:** Enables “Get New…” flow to fetch/install splash themes compatible with module logic.
- **Risks:** Category/structure mismatch would make downloads unusable or invisible.
- **Study notes:** `ContentWarning=Executables` is security-relevant; review trust and review pipeline expectations.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/splashscreensettings.kcfg`
- **Purpose:** KConfigXT schema for persistent splash settings in `ksplashrc`.
- **Important symbols/configuration:**
  - Config file: `<kcfgfile name="ksplashrc" />`, group `KSplash`.
  - `engine` entry default computed from `theme()` (`none` for `"None"`, else `KSplashQML`).
  - `theme` entry default `org.kde.breeze.desktop`.
- **Dependencies:** KConfig/KSharedConfig/KConfigGroup includes; consumed by generated `SplashScreenSettings`.
- **Integration role:** Canonical settings schema used by generated code and KCM save/load behavior.
- **Risks:** String coupling to `"None"` and engine token values; schema changes can break compatibility with existing `ksplashrc`.
- **Study notes:** Compare runtime `save()` assignment with schema default logic to ensure no divergence.

---

### FILE: `sources/desktop/plasma-desktop/kcms/ksplash/splashscreensettings.kcfgc`
- **Purpose:** KConfigXT codegen configuration for `SplashScreenSettings` class.
- **Important symbols/configuration:**
  - `File=splashscreensettings.kcfg`
  - `ClassName=SplashScreenSettings`
  - `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`
- **Dependencies:** `kconfig_add_kcfg_files` in CMake.
- **Integration role:** Controls generated API surface used by `SplashScreenData`/`KCMSplashScreen`.
- **Risks:** Codegen option changes can silently alter ABI/API and QML property behavior.
- **Study notes:** `GenerateProperties=true` is important for QML-friendly access patterns in this module.

