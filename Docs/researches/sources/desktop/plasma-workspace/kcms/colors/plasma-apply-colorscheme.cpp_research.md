# Research: sources/desktop/plasma-workspace/kcms/colors/plasma-apply-colorscheme.cpp

Source group: `group-012546-4257c50451cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/colors/CMakeLists.txt`
- **Purpose:** Build and install the Colors KCM stack: QML KCM plugin (`kcm_colors`), CLI tool (`plasma-apply-colorscheme`), and KDED plugin (`plasma_accentcolor_service`).
- **Important symbols/config:** `kcmutils_add_qml_kcm`, `kcmutils_generate_module_data` (generates `ColorsData`/settings glue), `kconfig_add_kcfg_files` for `colorssettings`, DBus adaptor generation via `qt_add_dbus_adaptor`, DBus XML generation via `qt_generate_dbus_interface`.
- **Dependencies:** Heavy KDE/Qt linkage (`KF6::KCMUtils`, `KF6::ColorScheme`, `KIO`, `DBus`, `WindowSystem`, `krdb`), optional X11-specific linkage with `HAVE_X11`.
- **Integration role:** Central build orchestrator connecting UI module, runtime apply helper, and accent-color DBus service.
- **Risks/study notes:** `message(WARNING "${plasma-accentcolor-service_DBUS_SRCS}")` looks like debug noise in builds; X11 libs are linked unconditionally for some targets even though only one block is guarded.

## `sources/desktop/plasma-workspace/kcms/colors/Messages.sh`
- **Purpose:** i18n extraction script for UI/XML/QML/C++ strings.
- **Important symbols/config:** Uses `$EXTRACTRC` on `*.ui`/`*.kcfg`, `$XGETTEXT` on `*.cpp`/`*.qml`, outputs `kcm_colors.pot`.
- **Dependencies:** KDE translation tooling environment variables.
- **Integration role:** Keeps translation catalog updated for this KCM.
- **Risks/study notes:** `find` pattern is broad; extraction quality depends on correct shell environment and toolchain setup.

## `sources/desktop/plasma-workspace/kcms/colors/README.i18n`
- **Purpose:** Translator guidance for compact preview labels in the color KCM.
- **Important symbols/config:** Defines semantic meaning of roles (`Active`, `Inactive`, `Negative`, etc.) and strict length guidance for two preview sets (`color-kcm-preview`, `color-kcm-set-preview`).
- **Dependencies:** Human translation workflow, disambiguation contexts in code.
- **Integration role:** Prevents UI breakage and semantic confusion in localized previews.
- **Risks/study notes:** If ignored, translated strings can inflate dialog width or misrepresent color-role semantics.

## `sources/desktop/plasma-workspace/kcms/colors/colors.cpp`
- **Purpose:** Main KCM controller implementation (`KCMColors`) handling model wiring, settings sync, install/edit/apply flows, and save/delete behavior.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, QML type registrations, `loadSelectedColorScheme`, `installSchemeFromFile/installSchemeFile`, `editScheme`, `save/saveColors`, wallpaper accent via DBus (`org.kde.PlasmaShell.color`).
- **Dependencies:** Qt DBus/Quick/Process, KConfig/KCM infra, KIO jobs, KWaylandExtras/KWindowSystem, `applyScheme` from `colorsapplicator`, `krdb`.
- **Integration role:** Runtime bridge between UI interactions, persistent config (`kdeglobals`), and system-wide palette application/notifications.
- **Risks/study notes:**  
  - `tinted(const QColor&, const QColor&, ...)` ignores its `accent` parameter and uses `accentColor()` internally.  
  - Pending deletions use blocking `job->exec()` during save path.  
  - Async download/edit workflows rely on state flags/process pointers; concurrency guard exists but should be tested for edge races.

## `sources/desktop/plasma-workspace/kcms/colors/colors.h`
- **Purpose:** Public interface of `KCMColors` for QML and KCM lifecycle.
- **Important symbols/config:** Q_PROPERTY exposure for model/filter/settings/accent flags; invokables for install/edit/color math; overrides `load`, `save`, `isSaveNeeded`.
- **Dependencies:** `KQuickManagedConfigModule`, `KConfigWatcher`, generated `ColorsSettings`, `ColorsModel`, KIO `FileCopyJob`.
- **Integration role:** Contract layer consumed by QML UI and KCM framework.
- **Risks/study notes:** `resetAccentColor()` is declared but not implemented in shown sources; verify whether implemented elsewhere or stale API.

## `sources/desktop/plasma-workspace/kcms/colors/colorsapplicator.cpp`
- **Purpose:** Core algorithm to apply scheme data (and optional accent/tinting) into active config/session.
- **Important symbols/config:** OKLab-based tinting (`tintColor`), `applyScheme(...)`, selective accent application (`ForegroundActive`, `ForegroundLink`, decorations), WM/KDE group updates, color effects propagation, `runRdb(...)`.
- **Dependencies:** KConfig/KColorScheme/KColorUtils, Qt color-space transforms, `krdb` export pipeline, DBus indirectly via callers.
- **Integration role:** Shared backend used by both GUI KCM save path and CLI tool.
- **Risks/study notes:**  
  - Complex branching around accent/tint/titlebar can produce subtle visual regressions.  
  - Contrast mitigation for links is heuristic (single lighten/darken step).  
  - Uses `KConfig::SimpleConfig` intentionally; behavior depends on scheme file completeness (notably `Colors:Header`).

## `sources/desktop/plasma-workspace/kcms/colors/colorsapplicator.h`
- **Purpose:** Declares palette-application API and helper color math.
- **Important symbols/config:** `alphaBlend`, `accentBackground`, `accentForeground` (WCAG threshold 4.5), `applyScheme`, `DefaultTintFactor = 0.15`, `tintColor`.
- **Dependencies:** Qt `QColor`, KDE `KColorUtils`, `KConfig`.
- **Integration role:** Reusable interface for KCM and CLI components.
- **Risks/study notes:** `accentForeground` and alpha blending are central readability primitives; any change impacts accessibility and perceived contrast globally.

## `sources/desktop/plasma-workspace/kcms/colors/colorschemes.knsrc`
- **Purpose:** KNewStuff metadata for downloading/installing color schemes.
- **Important symbols/config:** `TargetDir=color-schemes`, `Uncompress=archive`, categories, `AdoptionCommand=plasma-apply-colorscheme %f`.
- **Dependencies:** KDE Store/KNS runtime and installed `plasma-apply-colorscheme`.
- **Integration role:** Connects online scheme distribution to local adoption flow.
- **Risks/study notes:** Adoption path depends on CLI parsing of `%f`; malformed package/file naming can fail handoff.

## `sources/desktop/plasma-workspace/kcms/colors/colorsmodel.cpp`
- **Purpose:** List model of installed color schemes with metadata for previews, filtering, selection, and pending deletion.
- **Important symbols/config:** roles (`SchemeNameRole`, `PaletteRole`, `TintFactor`, etc.), `load()`, `setData(PendingDeletionRole)`, sort with `QCollator`.
- **Dependencies:** `QStandardPaths` scanning `color-schemes/*.colors`, KConfig/KColorScheme for palette synthesis, `DefaultTintFactor`.
- **Integration role:** Primary data source for KCM views and filter proxy.
- **Risks/study notes:** Deduping file paths via `QStringList::contains` is O(n); acceptable scale is likely small but worth noting. Writable-file check (`fi.isWritable`) drives removable state.

## `sources/desktop/plasma-workspace/kcms/colors/colorsmodel.h`
- **Purpose:** Defines `ColorsModelData` structure and `ColorsModel` API/signals.
- **Important symbols/config:** `selectedScheme`/`selectedSchemeIndex` properties, role enum, pending-deletion APIs.
- **Dependencies:** Qt model/view framework.
- **Integration role:** Stable model contract for QML and proxy model.
- **Risks/study notes:** Role semantics are tightly coupled with QML expectations; role ID/order changes are breaking.

## `sources/desktop/plasma-workspace/kcms/colors/colorssettings.kcfg`
- **Purpose:** Declarative settings schema for `kdeglobals` `General` group color entries.
- **Important symbols/config:** `ColorScheme`, `AccentColor`, `LastUsedCustomAccentColor`, `accentColorFromWallpaper`; defaults include `BreezeLight` and `transparent`.
- **Dependencies:** KDE KConfigXT generator/tooling.
- **Integration role:** Source of generated `ColorsSettings` class used by KCM and CLI.
- **Risks/study notes:** `transparent` is overloaded as “no accent/default”; callers must guard against semantic collisions (code already does in custom-accent setter).

## `sources/desktop/plasma-workspace/kcms/colors/colorssettings.kcfgc`
- **Purpose:** Generation config for `ColorsSettings` C++ class.
- **Important symbols/config:** `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `Notifiers=true`.
- **Dependencies:** KConfigXT codegen.
- **Integration role:** Ensures settings object supports QML-friendly properties/signals and mutation.
- **Risks/study notes:** Property/notifier generation is assumed by `KCMColors` signal wiring; toggling these flags would require code updates.

## `sources/desktop/plasma-workspace/kcms/colors/filterproxymodel.cpp`
- **Purpose:** Proxy model for search + light/dark filtering while tracking selected scheme index in filtered space.
- **Important symbols/config:** `query`, `filter` (`All/Light/Dark`), `selectedSchemeIndex()` mapping via source-model `match`, threshold `qGray(windowBg) < 192` for dark.
- **Dependencies:** Qt `QSortFilterProxyModel`, `ColorsModel` roles, `KCMColors::SchemeFilter`.
- **Integration role:** Drives filtered scheme list UX without mutating base model.
- **Risks/study notes:** Brightness threshold heuristic may misclassify some themes; `sourceModel()` assumptions require valid wiring before index lookup.

## `sources/desktop/plasma-workspace/kcms/colors/filterproxymodel.h`
- **Purpose:** Interface for filter proxy used by QML.
- **Important symbols/config:** Exposes `selectedScheme`, `selectedSchemeIndex`, `query`, `filter` as properties/signals.
- **Dependencies:** `colors.h` for filter enum.
- **Integration role:** UI-facing filtering contract.
- **Risks/study notes:** Contains unused private declaration `emitSelectedSchemeIndexChange()` in shown code; verify stale declaration.

## `sources/desktop/plasma-workspace/kcms/colors/kcm_colors.json`
- **Purpose:** KPlugin metadata for the Colors KCM (name, description, icon, category, docs, keywords, localization).
- **Important symbols/config:** `KPlugin` block, `X-DocPath`, `X-KDE-System-Settings-Parent-Category=themes`, `X-KDE-Weight=20`.
- **Dependencies:** KDE plugin discovery and System Settings metadata consumption.
- **Integration role:** Registers and presents this KCM in settings UI/search.
- **Risks/study notes:** Large localized keyword surface affects discoverability; metadata drift can break navigation or search ranking.

## `sources/desktop/plasma-workspace/kcms/colors/plasma-apply-colorscheme.cpp`
- **Purpose:** CLI utility to list schemes, apply a scheme, or apply an accent color in current Plasma session.
- **Important symbols/config:** Options `--list-schemes/-l`, `--accent-color/-a`; parses positional scheme name/path; calls `applyScheme`, sends KWin blend-change DBus start, triggers `notifyKcmChange`.
- **Dependencies:** `ColorsSettings`, `ColorsModel`, `colorsapplicator`, Qt DBus/CLI/QGuiApplication, KDE i18n.
- **Integration role:** Non-GUI entry point used directly and by KNS `AdoptionCommand`.
- **Risks/study notes:**  
  - Uses `QGuiApplication` for color handling though CLI-only; requires GUI-capable environment assumptions.  
  - Path parsing accepts only `.colors` suffix when positional includes `/`; invalid format yields error.  
  - Accent mode applies with `KConfig::Notify` and no explicit `settings->save()` call in shown path; relies on config write behavior in `applyScheme`.

