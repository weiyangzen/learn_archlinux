# Research: sources/desktop/plasma-workspace/kcms/icons/iconssettingsbase.kcfgc

Source group: `group-012567-18dcfe147db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/CMakeLists.txt`
- **Purpose**: Build and install the Icons KCM (`kcm_icons`) plus helper executable `plasma-changeicons`; generate settings/data glue code.
- **Important symbols/config**:
  - `kcmutils_add_qml_kcm(kcm_icons)` registers QML KCM target.
  - `kcmutils_generate_module_data(... IconsData ... IconsSettings ...)` wires managed config module data layer.
  - `kconfig_add_kcfg_files(... iconssettingsbase.kcfgc ...)` generates `IconsSettingsBase`.
  - `file(GENERATE ... config.h ...)` injects `CMAKE_INSTALL_FULL_LIBEXECDIR` for runtime use.
  - `configure_file(... icons.knsrc ...)` bakes install path into KNS config.
- **Dependencies**: Qt Widgets/Svg/Quick/DBus; KF6 KCMUtils, KCMUtilsQuick, I18n, IconThemes, Archive, KIOCore/KIOWidgets.
- **Integration role**: Connects build-time codegen + runtime artifacts (`icons.knsrc`, `plasma-changeicons`) needed for theme install/adoption flow.
- **Risks**:
  - `plasma-changeicons` install path mismatch would break `AdoptionCommand`.
  - Generated headers (`iconsdata.h`, kcfg outputs) are hard build prerequisites.
- **Study notes**: This file defines the module boundary and explains why both a KCM plugin and a libexec helper exist.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/Messages.sh`
- **Purpose**: i18n extraction script for this KCM.
- **Important symbols/config**:
  - `$EXTRACTRC` over `*.kcfg` into `rc.cpp`.
  - `$XGETTEXT` over `*.cpp` and `*.qml` into `kcm_icons.pot`.
- **Dependencies**: KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role**: Feeds localization pipeline for UI strings and config-defined labels.
- **Risks**: Shell `find` patterns can miss files if extensions/paths change.
- **Study notes**: Confirms strings come from both C++ and QML layers.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/changeicons.cpp`
- **Purpose**: Small CLI used by KNewStuff adoption command to set icon theme after install.
- **Important symbols/config**:
  - Expects exactly one argument (theme path/name).
  - Strips trailing path component (`lastIndexOf('/')`) to derive theme name.
  - Uses `IconsSettings` to compare and persist `Theme`.
  - Logs warning via `PLASMA_CHANGEICONS_DEBUG` if already selected.
- **Dependencies**: Qt `QApplication`; KDE i18n/logging/settings classes.
- **Integration role**: Runtime endpoint invoked by `icons.knsrc` `AdoptionCommand`.
- **Risks**:
  - Non-POSIX path separator handling is `/` only.
  - Returns `1` on bad argc with no user-facing error message.
- **Study notes**: This is intentionally minimal and side-effect-focused (set-and-save config).

### FILE: `sources/desktop/plasma-workspace/kcms/icons/icons.knsrc`
- **Purpose**: KNewStuff provider config for icon themes.
- **Important symbols/config**:
  - `Categories=KDE Icon Theme`, `TargetDir=icons`, `Uncompress=true`.
  - `RemoveDeadEntries=true` keeps registry clean.
  - `AdoptionCommand=@CMAKE_INSTALL_FULL_LIBEXECDIR@/plasma-changeicons %d`.
- **Dependencies**: KNS infrastructure; configured at build time to replace `@...@`.
- **Integration role**: Defines how downloaded themes are categorized, unpacked, and activated.
- **Risks**:
  - Broken configured path prevents automatic activation.
  - Category mismatch would reduce discoverability/install correctness.
- **Study notes**: Complements manual archive install path in `main.cpp`.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconsmodel.cpp`
- **Purpose**: QAbstractListModel exposing available icon themes, metadata, and pending deletion state.
- **Important symbols/config**:
  - `themesToIgnore`: `Adwaita`, `Adwaita Dark`, `HighContrast` filtered due to FDO naming incompatibility note.
  - Roles: display/themeName/description/removable/pendingDeletion.
  - `load()` pulls `KIconTheme::list()`, filters hidden/ignored themes, marks removable if writable and not default.
  - `setData(...PendingDeletionRole...)` updates selection if current theme is marked for deletion.
  - Sorting via case-insensitive `QCollator`.
- **Dependencies**: Qt model API, `KIconTheme`, filesystem writability checks, generated `IconsSettings`.
- **Integration role**: Primary data model consumed by QML KCM UI and deletion workflow in module save.
- **Risks**:
  - Deletion eligibility based on directory writability may not reflect all policy constraints.
  - Direct `qDebug` noise for filtered themes.
- **Study notes**: Pending-deletion behavior is safety-oriented: avoids leaving selected theme deleted.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconsmodel.h`
- **Purpose**: Declares model API and row data structure for icon theme listing.
- **Important symbols/config**:
  - `IconsModelData` fields: `display`, `themeName`, `description`, `removable`, `pendingDeletion`.
  - `Q_DECLARE_TYPEINFO(..., Q_RELOCATABLE_TYPE)` optimizes QList relocations.
  - Signal `pendingDeletionsChanged`.
- **Dependencies**: Qt model base classes; forward dependency on `IconsSettings`.
- **Integration role**: Stable interface between backend logic and QML views.
- **Risks**: Raw pointer `IconsSettings *m_settings` assumes external lifetime management.
- **Study notes**: Roles align 1:1 with QML-facing properties from `roleNames()`.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconssettings.cpp`
- **Purpose**: Extends generated settings with side effects when icon theme changes.
- **Important symbols/config**:
  - `m_themeDirty` tracks whether saved theme differs from `KIconTheme::current()`.
  - `updateIconTheme()` triggers `KIconTheme::reconfigure()`, deletes `icon-cache`, emits icon loader group changes.
  - Connected to `configChanged` and `ThemeChanged`.
- **Dependencies**: `KIconTheme`, `KSharedDataCache`, `KIconLoader`, generated `IconsSettingsBase`.
- **Integration role**: Applies config changes to live icon infrastructure, not just disk state.
- **Risks**:
  - Global cache invalidation can be heavy.
  - Reliance on signal ordering (`ThemeChanged` before `configChanged` effects) is implicit.
- **Study notes**: This class is where “save settings” becomes “system icon refresh”.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconssettings.h`
- **Purpose**: Declares settings wrapper class and update slots.
- **Important symbols/config**:
  - Inherits `IconsSettingsBase`.
  - Slots: `updateIconTheme()`, `updateThemeDirty()`.
  - Private state: `bool m_themeDirty`.
- **Dependencies**: Generated `iconssettingsbase.h`.
- **Integration role**: Bridge type used by both KCM module and helper executable.
- **Risks**: Minimal; behavior mostly in cpp.
- **Study notes**: Thin wrapper by design around kcfg-generated class.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconssettingsbase.kcfg`
- **Purpose**: Declarative config schema for icon theme setting.
- **Important symbols/config**:
  - Config file: `kdeglobals`.
  - Group: `Icons`.
  - Entry: `Theme` (String), default `breeze`.
- **Dependencies**: KConfigXT codegen.
- **Integration role**: Single source of truth for persistent theme value.
- **Risks**: Default assumes Breeze availability.
- **Study notes**: Explains why helper and KCM both can read/write same setting.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/iconssettingsbase.kcfgc`
- **Purpose**: Codegen directives for `IconsSettingsBase`.
- **Important symbols/config**:
  - `ClassName=IconsSettingsBase`
  - `Mutators=true`, `GenerateProperties=true`, `DefaultValueGetters=true`
  - `Notifiers=Theme` enables `ThemeChanged`.
- **Dependencies**: `kconfig_add_kcfg_files` in CMake.
- **Integration role**: Produces QObject-style settings API consumed by C++/QML.
- **Risks**: Renaming notifier/property here can silently break signal/slot bindings.
- **Study notes**: Critical to understanding where `ThemeChanged` comes from.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/kcm_icons.json`
- **Purpose**: KPlugin metadata for System Settings module discovery, labeling, and search keywords.
- **Important symbols/config**:
  - `KPlugin.Name`, `Description`, `Icon`, localized strings.
  - `FormFactors`: tablet/handset/desktop.
  - `X-KDE-System-Settings-Parent-Category: "themes"`, `X-KDE-Weight: 70`.
  - `X-DocPath` and extensive `X-KDE-Keywords` localization.
- **Dependencies**: KDE plugin loader and System Settings indexing.
- **Integration role**: Defines how/where the KCM appears and is searchable.
- **Risks**:
  - Metadata drift (name/category/keywords) harms discoverability.
  - Large localized keyword set increases maintenance burden.
- **Study notes**: No runtime logic, but high UX impact.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/main.cpp`
- **Purpose**: Core KCM backend implementation (`IconModule`) for listing, previewing, installing, selecting, and deleting icon themes.
- **Important symbols/config**:
  - Plugin factory: `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_icons.json" ...)`.
  - Registers `IconsSettings`/`IconsModel` to QML private URI.
  - `load()/save()/defaults()` integrate managed config + pending deletions.
  - `installThemeFromFile()` supports local/remote archives (remote via `KIO::file_copy` to temp file).
  - `findThemeDirs()` validates archive by checking top-level dirs for `index.theme` or `index.desktop`.
  - `installThemes()` extracts selected theme dirs to user `GenericDataLocation/icons`.
  - `previewIcons()` + `getBestIcon()` resolve PNG/SVG/SVGZ previews with theme inheritance and pixmap cache.
- **Dependencies**: Qt (DBus/Quick/SVG/Pixmap/Process), KF6 (KCM, KConfig, KIO, KIconTheme, KArchive), generated settings/data/config headers.
- **Integration role**: Central orchestrator between UI, config, filesystem, icon cache refresh, and KNS/manual install paths.
- **Risks**:
  - `processPendingDeletions()` uses blocking `job->exec()`; potential UI stall.
  - Archive extraction trusts directory names; limited hardening against unusual archive structures.
  - Preview cache key includes rounded DPR (`'f',1`), possible collisions across close DPR values.
- **Study notes**: Key file for behavior; most functional pathways terminate here.

### FILE: `sources/desktop/plasma-workspace/kcms/icons/main.h`
- **Purpose**: Public/Qt metaobject surface of `IconModule` for QML and KCM framework.
- **Important symbols/config**:
  - Q_PROPERTIES: `iconsSettings`, `iconsModel`, `downloadingFile`.
  - Q_INVOKABLE API: reload, GHNS refresh, install from URL, index lookup, previews.
  - Signals for progress/success/error messaging and download state.
  - Private helpers for install/deletion/preview internals.
- **Dependencies**: `KQuickManagedConfigModule`, Qt core types, forward declarations for KIO/KIconTheme.
- **Integration role**: Contract boundary between QML frontend and backend logic in `main.cpp`.
- **Risks**:
  - Declares `QCache<QString, KIconTheme> m_kiconThemeCache` but not used in shown cpp (possible stale/unused design artifact).
  - API surface includes operations with blocking internals (`save` path).
- **Study notes**: Good map of callable UI actions and state exposure.

