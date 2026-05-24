# Research: sources/desktop/plasma-workspace/kcms/desktoptheme/plasma-apply-desktoptheme.cpp

Source group: `group-012559-b044ac381911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/CMakeLists.txt`
- **Purpose:** Build and install the Plasma Style KCM plugin plus a companion CLI tool (`plasma-apply-desktoptheme`).
- **Important symbols/config:** `kcmutils_add_qml_kcm(kcm_desktoptheme ...)`, `kcmutils_generate_module_data(...)`, `kconfig_add_kcfg_files(...)`, translation domain `kcm_desktoptheme`.
- **Dependencies:** Qt Quick and multiple KF6 modules (`KCMUtils`, `KIO*`, `I18n`, `Svg`, `Package`, `ColorScheme`) plus `Plasma::Plasma` for CLI tool.
- **Integration role:** Defines source composition, generated settings/data classes, binary installation, and retrocompat KNS file install.
- **Risks:** Build/link fragility if KF6 component set changes; shared `themesmodel.cpp` used by both GUI KCM and CLI can couple behavior unexpectedly.
- **Study notes:** Track how generated `desktopthemedata.h` and `desktopthemesettings.*` are consumed in `kcm.cpp`.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/Messages.sh`
- **Purpose:** Extract translatable strings for the module.
- **Important symbols/config:** `$EXTRACTRC` over `*.kcfg`, `$XGETTEXT` over `*.cpp` and `*.qml`, output pot `kcm_desktoptheme.pot`.
- **Dependencies:** KDE l10n tooling environment variables and shell utilities (`find`, `rm`).
- **Integration role:** Part of translation pipeline for KCM UI and CLI messages.
- **Risks:** Backtick command substitution and unquoted `find` results can break on unusual paths.
- **Study notes:** Confirm translation domain consistency with CMake define and runtime `KLocalizedString` usage.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/desktopthemesettings.kcfg`
- **Purpose:** Declare persistent config schema for desktop theme selection.
- **Important symbols/config:** Config file `plasmarc`, group `Theme`, entry `name` (`String`, default `default`).
- **Dependencies:** KConfigXT schema system.
- **Integration role:** Source of generated strongly-typed settings class used by KCM.
- **Risks:** Single-key schema; any future theme-related settings require schema migration/extension.
- **Study notes:** `name=default` semantics are mirrored in CLI logic and save/default handling.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/desktopthemesettings.kcfgc`
- **Purpose:** Configure KConfigXT code generation.
- **Important symbols/config:** `ClassName=DesktopThemeSettings`, `Mutators=true`, `GenerateProperties=true`, `Notifiers=true`, `ParentInConstructor=true`.
- **Dependencies:** `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role:** Produces QObject-style settings API consumed in QML/KCM (`nameChanged`, property binding).
- **Risks:** Generator flag changes can break signal/property expectations in `kcm.cpp`.
- **Study notes:** Generated notifiers are central to model-settings synchronization.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/filterproxymodel.cpp`
- **Purpose:** Implement search/type filtering and selected-theme index mapping over `ThemesModel`.
- **Important symbols/config:** `selectedTheme`, `query`, `filter` (`AllThemes`, `LightThemes`, `DarkThemes`, `ThemesFollowingColors`), `filterAcceptsRow`.
- **Dependencies:** Qt model/proxy APIs and `ThemesModel` custom roles (`PluginNameRole`, `ColorTypeRole`).
- **Integration role:** Exposes filtered model state for QML selection UI while preserving source-model theme identity.
- **Risks:** `sourceModel()` is assumed non-null in `selectedThemeIndex()`; invalid setup order could crash. Signal emission logic suppresses first `selectedThemeChanged`, which may surprise consumers.
- **Study notes:** Uses `beginFilterChange/endFilterChange` to preserve model correctness during filter updates.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/filterproxymodel.h`
- **Purpose:** Declare QSortFilterProxyModel subclass with QML-facing properties/signals.
- **Important symbols/config:** `Q_PROPERTY` for `selectedTheme`, `selectedThemeIndex`, `query`, `filter`; `ThemeFilter` enum exported via `Q_ENUM`.
- **Dependencies:** Qt meta-object system, `kcm.h` include chain, `ThemesModel` roles at runtime.
- **Integration role:** Bridge between raw theme list and filtered UI state in KCM.
- **Risks:** API coupling to role names/types in `ThemesModel`; role changes can silently break filtering.
- **Study notes:** Property design separates “selected theme id” from “visible row index,” useful under active filtering.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/kcm.cpp`
- **Purpose:** Main KCM controller: load/save defaults, install themes, preview/apply theme assets, and process deletions.
- **Important symbols/config:** `KCMDesktopTheme`, plugin factory registration, `DesktopThemeData`, `ThemesModel`, `FilterProxyModel`, DBus blend-change call to KWin, `kpackagetool6 --type Plasma/Theme --install`.
- **Dependencies:** KF6 KCM/KIO/KPackage/I18n/Svg, Qt DBus/Process/QML, generated settings/data classes.
- **Integration role:** Central orchestrator between UI, persistent config (`plasmarc` via generated settings), filesystem package management, and runtime visual refresh.
- **Risks:**  
  - Async lifecycle complexity (`QTemporaryFile`, `KIO::FileCopyJob`, package uninstall callbacks).  
  - External tool/runtime dependencies (`kpackagetool6`, `plasmathemeexplorer`, KWin DBus interface).  
  - Deletion flow mutates model while jobs complete asynchronously; relies on persistent indexes.
- **Study notes:** Save path intentionally blocks on KWin blend start before client-side updates; this is a UX smoothness guard.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/kcm.h`
- **Purpose:** Public interface of the desktop theme KCM module.
- **Important symbols/config:** QML-exposed properties for settings/model/filter model, download state, theme editing capability; invokables for install/apply/edit.
- **Dependencies:** `KQuickManagedConfigModule`, generated `DesktopThemeSettings`, `ThemesModel`, forward declarations for `KSvg::ImageSet`, `KIO::FileCopyJob`.
- **Integration role:** Contract consumed by QML UI and plugin loader.
- **Risks:** Stateful members (`m_tempCopyJob`, `m_themes` cache) require careful lifetime handling; no explicit cache eviction for image sets.
- **Study notes:** `isSaveNeeded()` is extended to include pending deletions, not only config changes.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/kcm_desktoptheme.json`
- **Purpose:** KPlugin metadata for System Settings registration, presentation, and search indexing.
- **Important symbols/config:** `KPlugin` name/description/icon, form factors, parent category `themes`, weight, doc path, keyword corpus.
- **Dependencies:** KDE plugin discovery and System Settings metadata consumers.
- **Integration role:** Makes KCM discoverable, localized, and categorized in UI.
- **Risks:** Large translation surface can drift; metadata inconsistencies can affect search relevance or panel placement.
- **Study notes:** No behavior logic here, but critical for UX discoverability and i18n quality.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/plasma-apply-desktoptheme.cpp`
- **Purpose:** CLI utility to set/list Plasma desktop themes safely.
- **Important symbols/config:** Positional arg `themename`, `--list-themes`, reads/writes `plasmarc` group `Theme` key `name`, validates against `ThemesModel`.
- **Dependencies:** Qt app/CLI APIs, KConfig, KLocalizedString, shared `ThemesModel`.
- **Integration role:** Non-GUI entry point for applying themes and used by KNS adoption command.
- **Risks:** Uses `QApplication` for a CLI binary (intentional due Plasma theme requirements); any `ThemesModel` behavior changes directly affect CLI semantics.
- **Study notes:** Handles path-like theme input by taking last segment, reducing common user input errors.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/plasma-themes.knsrc`
- **Purpose:** KNewStuff source configuration for downloading Plasma themes.
- **Important symbols/config:** `Categories=Plasma Theme`, `KPackageStructure=Plasma/Theme`, tag filters, `AdoptionCommand=plasma-apply-desktoptheme %f`.
- **Dependencies:** KNS infrastructure, package uncompress via `kpackage`, installed CLI tool.
- **Integration role:** Connects online theme acquisition to local application of selected package.
- **Risks:** Version tag filters (`plasma##version==5`) may need policy review for future ecosystem transitions.
- **Study notes:** Installed for compatibility (`sycoca`) per CMake comment; still active in ecosystem tooling.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/themesmodel.cpp`
- **Purpose:** Backing list model for available desktop themes, including metadata, color classification, and pending deletion state.
- **Important symbols/config:** Roles (`PluginNameRole`, `DescriptionRole`, `ColorTypeRole`, `IsLocalRole`, `PendingDeletionRole`), `load()`, `selectedTheme`, `pendingDeletions`, custom `removeRow`.
- **Dependencies:** Qt model APIs, filesystem scanning (`QStandardPaths`, `QDir`), KDE metadata/config (`KPluginMetaData`, `KDesktopFile`, `KColorScheme`, `KSharedConfig`).
- **Integration role:** Shared core model for both KCM UI and CLI, making it a key cross-entry abstraction.
- **Risks:**  
  - Theme discovery parses both `metadata.json` and legacy `.desktop`; malformed metadata may degrade entries.  
  - Duplicate plugin-name suppression is first-seen wins across search paths.  
  - `removeRow(int)` has no bounds guard (assumes validated callers).
- **Study notes:** Color type inference is heuristic (`qGray(window background) < 192 => dark`), so classification may not match user perception for edge palettes.

### FILE: `sources/desktop/plasma-workspace/kcms/desktoptheme/themesmodel.h`
- **Purpose:** Declare theme list model API and data structure.
- **Important symbols/config:** Q_PROPERTIES for `selectedTheme` and `selectedThemeIndex`, roles and `ColorType` enums, signals for selection and pending deletion.
- **Dependencies:** Qt model/meta-object system.
- **Integration role:** Stable interface for QML/KCM/CLI consumers of theme inventory and selection state.
- **Risks:** Declared roles include `ThemeNameRole` and `FollowsSystemColorsRole` but implementation does not expose them in `data()/roleNames()`; potential API drift/confusion. `selectedThemeIndex` property notifier references `selectedThemeChanged` instead of `selectedThemeIndexChanged`.
- **Study notes:** `ThemesModelData` is plain struct storage; model relies on explicit signal discipline for UI consistency.

