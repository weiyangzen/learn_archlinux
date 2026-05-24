# Research: sources/desktop/kwin/src/kcms/decoration/kwin-applywindowdecoration.cpp

Source group: `group-011262-4283773892e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/decoration/CMakeLists.txt`
- **Purpose:** Builds the KWin decoration KCM (`kcm_kwindecoration`) and helper CLI (`kwin-applywindowdecoration`), wires generated settings/data code, and installs runtime metadata.
- **Important symbols/configuration:** `TRANSLATION_DOMAIN`, `kcmutils_generate_module_data(...)`, `kconfig_add_kcfg_files(...)`, `kcmutils_add_qml_kcm(...)`, `configure_file(window-decorations.knsrc.cmake ...)`.
- **Dependencies:** `KDecoration3`, `KF6::I18n`, `KF6::KCMUtils`, `KF6::KCMUtilsQuick`, `Qt::Quick`, `Qt::DBus`.
- **Integration role:** Central build manifest tying C++ sources, KConfig schema generation, QML KCM packaging, KNS config installation, and helper executable install path.
- **Risks:** Shared sources (`decorationmodel.cpp`, `utils.cpp`) are compiled into both targets; API or behavior changes affect both UI KCM and CLI apply tool.

### `sources/desktop/kwin/src/kcms/decoration/Messages.sh`
- **Purpose:** Extracts translatable strings from `.cpp` and `.qml` into `kcm_kwindecoration.pot`.
- **Important symbols/configuration:** `$XGETTEXT`, `find . -name "*.cpp" -o -name "*.qml"`.
- **Dependencies:** KDE translation tooling environment (`$XGETTEXT`, `$podir`).
- **Integration role:** i18n pipeline hook used by localization workflows.
- **Risks:** If new translatable file types are added and not matched, strings may be missed.

### `sources/desktop/kwin/src/kcms/decoration/decorationmodel.cpp`
- **Purpose:** Implements `DecorationsModel` listing available decoration plugins/themes for UI and CLI consumers.
- **Important symbols/configuration:** `s_pluginName = "org.kde.kdecoration3"`, custom roles (`PluginNameRole`, `ThemeNameRole`, etc.), `init()`, `findDecoration(...)`, `m_knsProviders`.
- **Dependencies:** `KPluginMetaData::findPlugins`, `KPluginFactory::instantiatePlugin<DecorationThemeProvider>`, `KDecoration3::DecorationThemeMetaData`, `Utils` border-size converters.
- **Integration role:** Discovery layer between installed decoration plugins/theme engines and higher-level selection UIs/tools.
- **Risks:** Theme engine path depends on plugin metadata keys (`themes`, `themeListKeyword`, `KNewStuff`); malformed metadata can hide entries or reduce functionality. Deprecated `kcmodule` key still tolerated with warning.

### `sources/desktop/kwin/src/kcms/decoration/decorationmodel.h`
- **Purpose:** Declares list model API and roles for decoration/theme data.
- **Important symbols/configuration:** `DecorationRole` enum, `init()` slot, `findDecoration(...)`, `knsProviders()`.
- **Dependencies:** `QAbstractListModel`, `KDecoration3/DecorationThemeProvider` types.
- **Integration role:** Stable interface exposed to both KCM logic and CLI theme application.
- **Risks:** Role contract must stay aligned with QML/C++ callers; role renames or semantic drift would break bindings.

### `sources/desktop/kwin/src/kcms/decoration/kcm.cpp`
- **Purpose:** Main KCM controller: load/save/defaults, theme/border/button state management, QML-facing properties, and live reload signaling.
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON(...)`, `KQuickManagedConfigModule`, `m_themesModel` + `QSortFilterProxyModel`, DBus `/KWin` `reloadConfig`, `borderSizeAuto`/`recommendedBorderSize` logic, exclude-from-capture button tracking.
- **Dependencies:** Generated `KWinDecorationSettings`/`KWinDecorationData`, `DecorationsModel`, `ButtonsModel`, `Utils`, Qt DBus/Quick/model classes.
- **Integration role:** Bridges generated config backend and QML frontend; applies validated state changes and notifies running KWin.
- **Risks:** Many signal chains; ordering issues can cause stale UI state. `recommendedBorderSize()` depends on current theme index resolution and fallback behavior.

### `sources/desktop/kwin/src/kcms/decoration/kcm.h`
- **Purpose:** Declares `KCMKWinDecoration` public QML/API surface and internal slots/state.
- **Important symbols/configuration:** Q_PROPERTY set for settings, models, border/theme indices, exclude-from-capture state; overrides `load/save/defaults/isSaveNeeded`.
- **Dependencies:** `KQuickManagedConfigModule`, forward declarations for settings/data/models.
- **Integration role:** Contract for QML module consumption and KCM lifecycle integration.
- **Risks:** Property semantics (`borderIndex` vs `borderSize`) are subtle; misuse can desync auto/manual border behavior.

### `sources/desktop/kwin/src/kcms/decoration/kcm_kwindecoration.json`
- **Purpose:** Plugin metadata for System Settings discovery, categorization, icon/name/description/i18n keywords, and platform constraints.
- **Important symbols/configuration:** `KPlugin` block, `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`, parent category `themes`, weight `60`, doc path.
- **Dependencies:** KDE plugin metadata loader/systemsettings integration.
- **Integration role:** Registers KCM in settings UI and search index; controls visibility and user-facing metadata.
- **Risks:** Wayland-only flag excludes other Qt platform backends; metadata inconsistency affects discoverability.

### `sources/desktop/kwin/src/kcms/decoration/kwin-applywindowdecoration.cpp`
- **Purpose:** CLI helper to list/apply window decoration theme safely, including KNS adoption path handling.
- **Important symbols/configuration:** positional `theme`, `--list-themes`, special handling of `/*` suffix, aurorae path resolution to `__aurorae__svg__<name>`, DBus `reloadConfig`.
- **Dependencies:** `DecorationsModel`, generated `KWinDecorationSettings`, Qt command-line/DBus/core APIs, `KLocalizedString`.
- **Integration role:** Used by KNewStuff adoption command and manual scripting/automation outside GUI KCM.
- **Risks:** Path-to-theme resolution is heuristic (aurorae-specific). User-facing success string says “pointer theme” (likely copy wording artifact). Failure modes return `-1` with text-only diagnostics.

### `sources/desktop/kwin/src/kcms/decoration/kwindecorationsettings.kcfg`
- **Purpose:** KConfig schema for persisted decoration settings in `kwinrc`.
- **Important symbols/configuration:** group `org.kde.kdecoration2`, entries `pluginName/library`, `theme`, `BorderSize`, `BorderSizeAuto`, button layout strings, `AlwaysShowExcludeFromCapture`.
- **Dependencies:** KDE KConfigXT code generation/runtime.
- **Integration role:** Single source of truth for stored settings consumed by KCM and apply tool.
- **Risks:** Group naming uses `kdecoration2` while plugin discovery uses `kdecoration3`; likely intentional compatibility but can confuse maintainers.

### `sources/desktop/kwin/src/kcms/decoration/kwindecorationsettings.kcfgc`
- **Purpose:** KConfigXT generation directives for `KWinDecorationSettings`.
- **Important symbols/configuration:** `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`, `Notifiers=buttonsOnLeft,buttonsOnRight,theme`.
- **Dependencies:** `kconfig_add_kcfg_files` generation step.
- **Integration role:** Controls generated C++/Qt property/signals API used heavily by `kcm.cpp`.
- **Risks:** Notifier list is selective; consumers must not assume every property has dedicated notifier.

### `sources/desktop/kwin/src/kcms/decoration/utils.cpp`
- **Purpose:** Utility conversions for border sizes and decoration button layouts.
- **Important symbols/configuration:** `s_borderSizes`, localized `s_borderSizeNames`, `s_buttonNames` char mapping, `buttonsToString/buttonsFromString`, `stringToBorderSize`.
- **Dependencies:** `KDecoration3` enums, `KConfigGroup`, `KLocalizedString`.
- **Integration role:** Shared encoding/decoding logic used by both KCM UI logic and CLI helper.
- **Risks:** Unknown border strings silently map to `Normal`; tolerant but may mask config corruption. Button parsing is O(n*m) over chars and map entries (acceptable at small scale).

### `sources/desktop/kwin/src/kcms/decoration/utils.h`
- **Purpose:** Declares shared utility API and `DecorationButtonsList` alias.
- **Important symbols/configuration:** conversion helpers, `getBorderSizeNames()` returning localized map reference.
- **Dependencies:** `KDecoration3/DecorationButton`, `KSharedConfig`, Qt containers.
- **Integration role:** Shared header across module components for consistent config serialization semantics.
- **Risks:** Returning map references assumes static lifetime consistency (true here, but coupling remains).

### `sources/desktop/kwin/src/kcms/decoration/window-decorations.knsrc.cmake`
- **Purpose:** Template KNewStuff source definition for downloadable window decorations.
- **Important symbols/configuration:** `ProvidersUrl`, `Categories=Plasma 6 Window Decorations`, `TargetDir=aurorae/themes`, `AdoptionCommand=@KDE_INSTALL_FULL_LIBEXECDIR@/kwin-applywindowdecoration %f`, `ContentWarning=Executables`.
- **Dependencies:** KDE Store OCS providers and KNS runtime.
- **Integration role:** Enables “Get New…” flow and post-install adoption via helper executable.
- **Risks:** Adoption depends on `%f` format compatibility with helper resolution logic; provider/category changes upstream can break content discovery.

