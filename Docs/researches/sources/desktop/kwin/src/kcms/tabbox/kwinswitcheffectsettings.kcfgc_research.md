# Research: sources/desktop/kwin/src/kcms/tabbox/kwinswitcheffectsettings.kcfgc

Source group: `group-011275-5142e1f6a208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/tabbox/CMakeLists.txt`
- **Purpose:** Builds the TabBox KCM plugin (`kcm_kwintabbox`) plus a separate preview helper executable (`kwin-tabbox-preview`).
- **Important config/symbols:** `TRANSLATION_DOMAIN="kcm_kwintabbox"`, generated sources from `.ui`, DBus XML, and KConfigXT (`kwintabboxsettings`, `kwinswitcheffectsettings`), install namespace `plasma/kcms/systemsettings_qwidgets`.
- **Dependencies:** KF6 modules (`KCMUtils`, `GlobalAccel`, `NewStuffWidgets`, `Package`, etc.), Qt Quick for preview helper, optional `XCB::XCB` under `KWIN_BUILD_X11`.
- **Integration role:** Wiring point that connects UI/config/DBus/generated code into one KCM plugin; also installs KNS metadata (`kwinswitcher.knsrc`) and preview binary.
- **Risks/study notes:** Build toggles differ by platform (Wayland/X11); preview helper path/install location (`LIBEXECDIR`) must stay aligned with runtime lookup in `main.cpp`.

### `sources/desktop/kwin/src/kcms/tabbox/Messages.sh`
- **Purpose:** Translation extraction script for this KCM.
- **Important config/symbols:** Runs `extractrc` on `*.ui`, `xgettext` on `*.cpp`, outputs `kcm_kwintabbox.pot`.
- **Dependencies:** KDE l10n tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Feeds i18n pipeline for UI strings and C++ translatable text.
- **Risks/study notes:** If file patterns miss sources or env vars are unset, catalog can be incomplete.

### `sources/desktop/kwin/src/kcms/tabbox/kcm_kwintabbox.json`
- **Purpose:** Plugin metadata for System Settings discovery/presentation.
- **Important config/symbols:** `KPlugin` name/description/translations, `X-DocPath`, search keywords, parent category `windowmanagement`, weight `20`, `OnlyShowOnQtPlatforms=["wayland"]`.
- **Dependencies:** KDE plugin metadata loader and System Settings indexing.
- **Integration role:** Controls how/where the KCM appears and how users find it.
- **Risks/study notes:** Wayland-only visibility may surprise X11 users; keyword/localization maintenance burden is high.

### `sources/desktop/kwin/src/kcms/tabbox/kwinswitcheffectsettings.kcfg`
- **Purpose:** KConfigXT schema for enabling switcher effects per effect group.
- **Important config/symbols:** `kcfgfile name="kwinrc"` with parameterized `EffectGroup`; boolean entries `TabBox` and `TabBoxAlternative`.
- **Dependencies:** KConfigXT codegen/runtime.
- **Integration role:** Provides typed config storage in `kwinrc` for effect toggles.
- **Risks/study notes:** Uses dynamic group name (`$(EffectGroup)`), so caller-supplied group correctness is critical.

### `sources/desktop/kwin/src/kcms/tabbox/kwinswitcheffectsettings.kcfgc`
- **Purpose:** Codegen directives for `kwinswitcheffectsettings.kcfg`.
- **Important config/symbols:** `ClassName=SwitchEffectSettings`, namespace `KWin::TabBox`, mutators/default getters enabled, parent in constructor.
- **Dependencies:** `kconfig_add_kcfg_files` in CMake.
- **Integration role:** Generates C++ settings wrapper class consumed by KCM-side logic.
- **Risks/study notes:** Generated API shape is controlled here; changing flags can break call sites.

### `sources/desktop/kwin/src/kcms/tabbox/kwinswitcher.knsrc`
- **Purpose:** KNewStuff source definition for downloading Task Switcher styles.
- **Important config/symbols:** Provider URL, `ContentWarning=Executables`, category `Kwin Switching Layouts Plasma 6`, `KPackageStructure=KWin/WindowSwitcher`.
- **Dependencies:** KNS/OCS infrastructure and KPackage format.
- **Integration role:** Powers “Get New Task Switcher Styles…” button in the KCM.
- **Risks/study notes:** Executable content warning implies stronger trust/safety considerations for downloaded packages.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxconfigform.cpp`
- **Purpose:** Main form-controller logic for one tabbox profile (Main or Alternative).
- **Important symbols/config:** `KWinTabBoxConfigForm`, per-control handlers (`onFilter*`, `onSwitchingMode`, `onEffectCombo`), shortcut binding via `KKeySequenceWidget`, default-indicator highlighting (`_kde_highlight_neutral`).
- **Dependencies:** `TabBoxSettings`, `ShortcutSettings`, generated `Ui::KWinTabBoxConfigForm`, `TabBoxConfig` enums.
- **Integration role:** Bridges UI widgets to config objects and emits `configChanged` for KCModule state tracking.
- **Risks/study notes:** `onFilterActivites` typo is benign but easy to miss in searches; enum/int conversions rely on stable enum ordering; effect change ignored when `ShowTabBox` is off.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxconfigform.h`
- **Purpose:** Public/private API declaration for form controller.
- **Important symbols/config:** `TabboxType` (Main/Alternative), custom combo role `LayoutPath`, signals `configChanged` and `effectPreviewClicked`.
- **Dependencies:** Qt widgets/model APIs and `tabboxconfig.h` enum types.
- **Integration role:** Contract used by `main.cpp` to host two form instances and connect module-level behavior.
- **Risks/study notes:** Many getters/setters encode config<->UI mapping; changes must stay synchronized with `main.ui` object names.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxdata.cpp`
- **Purpose:** Central `KCModuleData` owner for settings skeletons.
- **Important symbols/config:** Creates `TabBoxSettings("TabBox")`, `TabBoxSettings("TabBoxAlternative")`, and `ShortcutSettings`; registers all skeletons.
- **Dependencies:** KCModuleData framework, generated `TabBoxSettings`, custom `ShortcutSettings`.
- **Integration role:** Single source of truth for load/save/default state aggregation.
- **Risks/study notes:** Constructor group names must match kcfg schema expectations in `kwinrc`.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxdata.h`
- **Purpose:** Declaration of data container used by KCM.
- **Important symbols/config:** Accessors for primary/alternative tabbox configs and shortcut config.
- **Dependencies:** `KCModuleData` API.
- **Integration role:** Decouples UI/controller classes from direct skeleton construction.
- **Risks/study notes:** Forward-declares `SwitchEffectSettings` but this header does not use it directly.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxsettings.kcfg`
- **Purpose:** Core TabBox KConfigXT schema for behavior/visualization options.
- **Important config/symbols:** Parameterized group `$(TabBoxGroup)` in `kwinrc`; entries for filtering, switching mode, layout, `ShowTabBox`, `HighlightWindows`, and `DelayTime`.
- **Dependencies:** `TabBoxConfig::default*()` static defaults from `tabboxconfig.h`.
- **Integration role:** Backing store for both Main and Alternative profiles.
- **Risks/study notes:** Most entries are integer-encoded enums; enum changes in `TabBoxConfig` can cause migration/compat concerns.

### `sources/desktop/kwin/src/kcms/tabbox/kwintabboxsettings.kcfgc`
- **Purpose:** Codegen config for `TabBoxSettings` wrapper.
- **Important config/symbols:** Includes `tabbox/tabboxconfig.h`, mutators/default getters enabled, constructor parent support.
- **Dependencies:** KConfigXT generator.
- **Integration role:** Produces typed settings class consumed throughout this KCM.
- **Risks/study notes:** Generated defaults depend on linked static default functions; ABI/API coupling to `tabboxconfig.h`.

### `sources/desktop/kwin/src/kcms/tabbox/layoutpreview.cpp`
- **Purpose:** Standalone preview app and runtime for switcher QML layouts.
- **Important symbols/config:** CLI (`path`, `--show-desktop`), `LayoutPreview`, registered QML types (`WindowThumbnail`, `TabBoxSwitcher`, `DesktopBackground`), keyboard handling (Esc/Enter/Space close; Tab/Backtab cycle).
- **Dependencies:** Qt QML/Quick, `KLocalizedQmlContext`, preview model/types from this directory.
- **Integration role:** Spawned by KCM to preview selected layout without applying global config.
- **Risks/study notes:** Component-loading failures return error; relies on focus/keyboard grab behavior; assumes model is `ExampleClientModel` (`static_cast`).

### `sources/desktop/kwin/src/kcms/tabbox/layoutpreview.h`
- **Purpose:** Declarations for preview runtime objects and mock model.
- **Important symbols/config:** `LayoutPreview`, `ExampleClientModel` roles, `SwitcherItem` QML-facing properties, `DesktopBackground`.
- **Dependencies:** Qt model/QML types and `thumbnailitem.h`.
- **Integration role:** Defines QML API surface expected by previewed switcher QML files.
- **Risks/study notes:** Property contract stability matters for third-party switcher packages used in preview.

### `sources/desktop/kwin/src/kcms/tabbox/main.cpp`
- **Purpose:** KCModule implementation, UI assembly, data lifecycle, layout list population, and preview launching.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, two tabs (Main/Alternative), GHNS button using `kwinswitcher.knsrc`, `initLayoutLists()`, `showPreview()`, DBus `org.kde.KWin.reloadConfig`.
- **Dependencies:** KF6 KCModule/KPackage/KNS/DBus, `KWinTabboxData`, form classes, preview helper executable.
- **Integration role:** Top-level orchestrator connecting config skeletons, forms, package discovery, save/load/default state, and runtime reload.
- **Risks/study notes:** Package discovery merges Look-and-Feel and `KWin/WindowSwitcher` roots; missing `kwin-tabbox-preview` breaks preview path; focus policy check can disable entire tab widget.

### `sources/desktop/kwin/src/kcms/tabbox/main.h`
- **Purpose:** Declaration of `KWinTabBoxConfig` KCModule.
- **Important symbols/config:** Overrides `save/load/defaults`, private slots `updateUnmanagedState`, `showPreview`, state members for two forms, switcher model, config/data, preview process.
- **Dependencies:** KCModule and Qt model/process types.
- **Integration role:** Defines lifecycle/state ownership boundaries for module implementation.
- **Risks/study notes:** `std::unique_ptr<QProcess>` lifecycle prevents multiple concurrent previews by design.

### `sources/desktop/kwin/src/kcms/tabbox/main.ui`
- **Purpose:** Designer UI layout for one tab page of tabbox settings.
- **Important config/symbols:** Sections for Visualization, Content, Filters, Shortcuts; wired enable/disable connections (e.g., `kcfg_ShowTabBox -> widget_6`); custom `KKeySequenceWidget`.
- **Dependencies:** Qt Widgets UI loader and generated `ui_main.h`.
- **Integration role:** Structural definition consumed by `KWinTabBoxConfigForm` logic.
- **Risks/study notes:** Object names are hard-coupled to C++ handlers; UI connections enforce some state transitions independent of C++.

### `sources/desktop/kwin/src/kcms/tabbox/shortcutsettings.cpp`
- **Purpose:** Implements shortcut persistence via KGlobalAccel using a custom `KConfigSkeletonItem`.
- **Important symbols/config:** `ShortcutItem` overrides read/write/default APIs; `ShortcutSettings` creates 8 actions (main + alternative, forward/reverse/current-app variants) with translated labels and defaults.
- **Dependencies:** `KActionCollection`, `KGlobalAccel`, `KConfigSkeleton`, Qt `QAction`.
- **Integration role:** Makes global shortcut settings participate in KCModule save/default/dirty-state flow, despite not being plain file-based entries.
- **Risks/study notes:** Action names are string keys used by UI property `shortcutAction`; mismatch breaks lookups/asserts.

### `sources/desktop/kwin/src/kcms/tabbox/shortcutsettings.h`
- **Purpose:** Public API for shortcut settings wrapper.
- **Important symbols/config:** Accessors for action collection, primary/alternate shortcut retrieval, mutator, default-check helper.
- **Dependencies:** `KConfigSkeleton`, `QKeySequence`.
- **Integration role:** Interface consumed by form and data classes.
- **Risks/study notes:** API assumes action existence (`Q_ASSERT` in cpp); callers must use canonical action names.

### `sources/desktop/kwin/src/kcms/tabbox/thumbnailitem.cpp`
- **Purpose:** QQuickItem rendering mock thumbnails for preview helper.
- **Important symbols/config:** `WindowThumbnailItem::findImage()` maps enum IDs to resource images; desktop thumbnail uses current wallpaper fallback; `updatePaintNode()` creates/scales texture.
- **Dependencies:** Qt Quick scene graph, Qt resource system, `QStandardPaths`.
- **Integration role:** Visual backing for `WindowThumbnail` QML type used in preview layouts.
- **Risks/study notes:** Wallpaper path is hardcoded to `wallpapers/Next/...`; if missing, fallback resource is used; texture recreated from image on updates.

### `sources/desktop/kwin/src/kcms/tabbox/thumbnailitem.h`
- **Purpose:** Declaration of preview thumbnail item.
- **Important symbols/config:** QML properties `wId`, `sourceSize`; enum `Thumbnail` ids (`Konqueror`, `KMail`, `Systemsettings`, `Dolphin`, `Desktop`).
- **Dependencies:** Qt Quick/QImage.
- **Integration role:** Defines minimal API consumed by preview QML and model data.
- **Risks/study notes:** Enum values are part of implicit contract with model and `findImage()` switch mapping.

