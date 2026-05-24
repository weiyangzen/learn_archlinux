# Research: sources/desktop/plasma-desktop/kcms/baloo/filteredfoldermodel.cpp

Source group: `group-011866-1347adf5c285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/baloo/CMakeLists.txt`
- **Purpose:** Build definition for the Baloo File Search KCM (`kcm_baloofile`) as a QML KCM plugin.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_baloofile"`, `kcmutils_add_qml_kcm(kcm_baloofile)`, source list (`kcm.cpp`, `fileexcludefilters.cpp`, `filteredfoldermodel.cpp`, `baloodata.cpp`).
- **Dependencies:** KDE Frameworks (`CoreAddons`, `KCMUtils`, `I18n`, `Solid`, `Baloo`, `KCMUtilsQuick`, `KIOCore`), Qt (`DBus`, `Widgets`).
- **Integration role:** Central wiring point that turns this directory into a loadable System Settings module.
- **Risks:** Build/link fragility if KF6 component names or Qt module boundaries change.

## `sources/desktop/plasma-desktop/kcms/baloo/Messages.sh`
- **Purpose:** Extract translatable strings from `.cpp` and `.qml` into `kcm_baloofile.pot`.
- **Important symbols/config:** `$XGETTEXT` + `find . -name "*.cpp" -o -name "*.qml"`.
- **Dependencies:** Translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** i18n pipeline hook used by KDE translation workflows.
- **Risks:** Shell expression is simple and broad; unusual file naming/layout could affect extraction coverage.

## `sources/desktop/plasma-desktop/kcms/baloo/baloodata.cpp`
- **Purpose:** Implement `BalooData`, a `KCModuleData` holder around `BalooSettings`.
- **Important symbols/config:** Constructor allocates `BalooSettings` and calls `autoRegisterSkeletons()`.
- **Dependencies:** `baloo/baloosettings.h`, KCM data infrastructure (`KCModuleData`).
- **Integration role:** Provides managed settings object used by the KCM UI/controller.
- **Risks:** Minimal logic here; behavior depends heavily on upstream `BalooSettings` skeleton semantics.

## `sources/desktop/plasma-desktop/kcms/baloo/baloodata.h`
- **Purpose:** Declaration of KCM data wrapper class.
- **Important symbols/config:** `BalooData : KCModuleData`, `settings()` accessor, `m_settings` ownership.
- **Dependencies:** `kcmoduledata.h`, forward-declared `BalooSettings`.
- **Integration role:** Type boundary between config module and settings backend.
- **Risks:** Raw pointer member relies on QObject parenting for lifetime; safe in current construction pattern.

## `sources/desktop/plasma-desktop/kcms/baloo/fileexcludefilters.cpp`
- **Purpose:** Define default file/folder exclusion patterns and source-code MIME exclusions for indexing.
- **Important symbols/config:**  
  - `s_defaultFileExcludeFilters`, `s_defaultFolderExcludeFilters`, `s_sourceCodeMimeTypes`  
  - version constants (`...Version`)  
  - exported helpers: `defaultExcludeFilterList()`, `defaultExcludeMimetypes()`, version accessors.
- **Dependencies:** Qt containers/strings; namespace-level static C-string tables.
- **Integration role:** Canonical defaults likely consumed by Baloo config/UI initialization and migration logic.
- **Risks:** Version bumps are manual; forgetting to increment versions can prevent defaults from propagating correctly.

## `sources/desktop/plasma-desktop/kcms/baloo/fileexcludefilters.h`
- **Purpose:** Public declarations for exclusion default helpers.
- **Important symbols/config:** Function API for exclude filters/mimetypes plus version getters.
- **Dependencies:** `QStringList`.
- **Integration role:** Stable interface used by KCM or related indexing config code.
- **Risks:** API is tiny but global; behavior changes in `.cpp` affect all callers.

## `sources/desktop/plasma-desktop/kcms/baloo/filteredfoldermodel.cpp`
- **Purpose:** QAbstractListModel backing include/exclude folder UI, merging persisted settings with runtime auto-excludes.
- **Important symbols/config:**  
  - Normalization helpers (`normalizeTrailingSlashes`, `addTrailingSlashes`, `makeHomePretty`)  
  - `updateDirectoryList()` merge/sort logic  
  - roles (`Url`, `Folder`, `EnableIndex`, `Deletable`) in `data()`/`roleNames()`  
  - mutators: `addFolder`, `removeFolder`, `syncFolderConfig`.
- **Dependencies:** `BalooSettings`, `Baloo::IndexerConfig` runtime excludes, KIO icon resolution, Qt model APIs.
- **Integration role:** Main model exposed to QML for folder indexing controls; synchronizes UI toggles back to Baloo settings.
- **Risks:**  
  - `removeFolder(int row)` does not guard invalid row before `at(row)` access.  
  - Repeated append+sort flows can allow duplicates unless upstream settings de-duplicate.  
  - Trailing-slash normalization is critical; inconsistent external inputs could still cause edge mismatches.

## `sources/desktop/plasma-desktop/kcms/baloo/filteredfoldermodel.h`
- **Purpose:** Model class declaration for folder include/exclude listing and edits.
- **Important symbols/config:** `Q_INVOKABLE addFolder/removeFolder`, `updateDirectoryList()` slot, `FolderInfo` struct, `m_deletedSettings` suppression cache.
- **Dependencies:** `QAbstractListModel`, `Baloo/IndexerConfig`, forward-declared `BalooSettings`.
- **Integration role:** C++/QML bridge type registered by the KCM.
- **Risks:** State correctness depends on callers triggering `updateDirectoryList()` at appropriate times.

## `sources/desktop/plasma-desktop/kcms/baloo/kcm.cpp`
- **Purpose:** Implement File Search KCM controller (`ServerConfigModule`) and plugin entrypoint.
- **Important symbols/config:**  
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_baloofile.json" ...)`  
  - `balooDatabaseLocation()` (`BALOO_DB_PATH` override)  
  - constructor wiring: QML type registration, settings/model signal connections  
  - `save()` side effects: refresh/start `baloo_file`, DBus quit when disabled, update `krunnerrc` plugin flag  
  - maintenance actions: `deleteIndex()`, index size getters.
- **Dependencies:** KCM framework (`KQuickManagedConfigModule`), Baloo settings/config, DBus, process launch, KConfig, KFormat.
- **Integration role:** Operational core: persists user config and coordinates Baloo service lifecycle/runner integration.
- **Risks:**  
  - `deleteIndex()`/`rawIndexFileSize()` assume index path is file-like; may be inaccurate if backend layout differs.  
  - `startDetached` ignores launch errors.  
  - Runtime behavior depends on DBus service names/interfaces remaining stable.

## `sources/desktop/plasma-desktop/kcms/baloo/kcm.h`
- **Purpose:** Public interface for the File Search KCM class.
- **Important symbols/config:** QML-visible properties `filteredModel` and `balooSettings`; invokables for index deletion/size; overridden `load()`/`save()`.
- **Dependencies:** `KQuickManagedConfigModule`, `FilteredFolderModel`, forward declarations.
- **Integration role:** Contract consumed by QML UI and plugin loader.
- **Risks:** Exposes imperative index deletion to UI; caller-side safeguards matter.

## `sources/desktop/plasma-desktop/kcms/baloo/kcm_baloofile.json`
- **Purpose:** Plugin metadata for System Settings discovery, naming, categorization, docs path, and search keywords.
- **Important symbols/config:** `KPlugin` block (name/description/icon/translations), `X-DocPath`, `X-KDE-Keywords`(+localized), parent category `search`, weight `10`.
- **Dependencies:** KDE plugin metadata schema and System Settings indexing.
- **Integration role:** Determines how/where this KCM appears and how it is searchable/localized.
- **Risks:** Large localization surface; stale keywords/translations can degrade discoverability and UX consistency.

## Cross-file study notes
- Config lifecycle splits cleanly: `BalooData` (settings ownership) -> `FilteredFolderModel` (folder UX model) -> `ServerConfigModule` (save/load + service control).
- Two exclusion domains exist: static default patterns (`fileexcludefilters.*`) and user/runtime folder rules (`filteredfoldermodel.*`); they should be studied together when debugging indexing scope.
- Service orchestration uses both process startup and DBus shutdown paths; testing should include enabled/disabled transitions and runner plugin sync (`krunnerrc`).

