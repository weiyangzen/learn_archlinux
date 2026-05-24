# Research: sources/desktop/qtbase/tests/manual/iconbrowser/CMakeLists.txt

Source group: `group-017197-98465764b9e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/iconbrowser/CMakeLists.txt`
- **Purpose**: Builds `iconbrowser` as a Qt manual test app, with optional Qt Quick tab and Android font resource bundling.
- **Important symbols/config**
  - `qt_internal_add_manual_test(iconbrowser ...)`: registers manual GUI test target.
  - Links both public and private APIs: `Qt::GuiPrivate`, `Qt::WidgetsPrivate`.
  - Optional Quick path gated by `if (TARGET Qt::Quick)` and `find_package(Qt6 COMPONENTS QuickWidgets REQUIRED)`.
  - Android-only resource logic guarded by `if (ANDROID)`, with optional remote fetch gated by `QT_ALLOW_DOWNLOAD`.
  - `ICONBROWSER_RESOURCE` compile definition enables `Q_INIT_RESOURCE(icons)` path in C++.
- **Dependencies**
  - Required: `Qt6::Gui`, `Qt6::Widgets`.
  - Optional: `Qt6::QuickWidgets`.
  - Android fetch path: CMake `FetchContent`, GitHub-hosted Material Symbols font.
- **Integration role**
  - Controls feature flags seen in runtime (`QT_QUICKWIDGETS_LIB`, `ICONBROWSER_RESOURCE`) and whether `Main.qml` is packaged.
- **Risks**
  - Build depends on private Qt APIs (can break across internal changes).
  - Android download path is network-dependent and optional; missing font only triggers warning.
  - URI `main` for QML module is generic and could conflict in larger module graphs.
- **Study notes**
  - Check how Qt manual tests are standardized via `qt_internal_add_manual_test`.
  - Trace `ICONBROWSER_RESOURCE` from CMake define to runtime initialization in `main.cpp`.

### `sources/desktop/qtbase/tests/manual/iconbrowser/Main.qml`
- **Purpose**: Minimal Qt Quick UI to interactively test `ToolButton.icon.name` behavior for normal/checked/disabled states.
- **Important symbols/config**
  - `iconNameOff` / `iconNameOn` `TextField`s drive icon names.
  - Three `ToolButton`s show state variants:
    - `normalButton` (toggleable),
    - `checkedButton` (starts checked),
    - `disabledButton` (disabled).
  - `icon.name: checked ? iconNameOn.text : iconNameOff.text` is the core binding under test.
- **Dependencies**
  - `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- **Integration role**
  - Loaded from `qrc:/Main.qml` in `main.cpp` via `QQuickWidget` when QuickWidgets is available.
- **Risks**
  - No validation/fallback for invalid icon names; visual result depends entirely on runtime icon theme.
  - Relies on Quick tab being compiled in (optional path).
- **Study notes**
  - Useful to compare icon-name rendering between Qt Quick controls and QWidget-based icon views in the same app.

### `sources/desktop/qtbase/tests/manual/iconbrowser/main.cpp`
- **Purpose**: Main manual test harness for comparing icon resolution paths (`QIcon::fromTheme`, `QStyle`, `QPlatformTheme`, file-icon provider, and optional Qt Quick view).
- **Important symbols/config**
  - `IconModel` (`QAbstractItemModel`): exposes icon names/types across columns:
    - `Name`, `StyleIcon`, `StylePixmap`, `File`, `Theme`, `Icon`.
  - `themedIcons`: large static catalog of freedesktop-style icon names.
  - `fileIconTypes` + `QTemporaryFile`: probes extension-based icons (`txt`, `pdf`, `png`).
  - `data(..., Qt::DecorationRole)`: central icon retrieval logic per column.
  - `missingIcon`: magenta fallback icon for null results.
  - `ColumnModel<Column>` and `IconView<Column>`: per-column filtered list views.
  - `IconInspector`: custom paint of icon variants across `QIcon::Mode`/`State`; includes ligature-font check using `QIcon::themeName()`.
  - `Window`: tabbed UI + “Open theme” action; optional Quick tab behind `QT_QUICKWIDGETS_LIB`.
  - `main`: parses `--theme/-t`, sets `QIcon::setThemeSearchPaths({"/"})`, optional `Q_INIT_RESOURCE(icons)`.
- **Dependencies**
  - Qt Widgets/Core, private headers (`qapplication_p.h`, `qplatformtheme.h`), optional `QQuickWidget`.
- **Integration role**
  - Primary executable logic for the CMake target; consumes optional Android resource and optional QML module.
- **Risks**
  - Uses private Qt APIs (`QApplicationPrivate::platformTheme`), increasing internal API fragility.
  - `index()` bounds checks use `>` instead of `>=`, which can allow out-of-range indexes.
  - Theme search path set to root (`"/"`) is broad and environment-dependent.
  - `openTheme()` sets theme name to directory path (`themeFile.path()`), which may not match expected theme naming conventions.
  - Several row/column gating checks are non-obvious (`themedIcons.size()` vs `QStyle::NStandardPixmap`) and could hide/skip entries unexpectedly.
- **Study notes**
  - Verify intended row semantics: model mixes themed-icon rows and standard-pixmap rows in one table.
  - Compare behavior across tabs to diagnose theme vs style vs platform icon source differences.
  - Inspect how Android font resource (`ICONBROWSER_RESOURCE`) affects icon rendering/language ligatures in `IconInspector`.

