# Research: sources/desktop/qtbase/src/tools/qtpaths/CMakeLists.txt

Source group: `group-014734-f34001f6fe35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/tools/qtpaths/CMakeLists.txt`

- **Purpose**: Defines build/install rules for the `qtpaths` CLI tool (reports `QStandardPaths`/`QLibraryInfo` data).
- **Important symbols/configuration**:
  - `qt_get_tool_target_name(target_name qtpaths)` resolves canonical tool target name.
  - `qt_internal_add_tool(...)` creates tool target with:
    - `TRY_RUN`
    - `TOOLS_TARGET Core`
    - `INSTALL_VERSIONED_LINK`
    - source `qtpaths.cpp`
    - compile define `QTPATHS_VERSION_STR="2.0"`.
  - `qt_internal_return_unless_building_tools()` gates further configuration if tools are disabled.
  - `qt_internal_extend_target(... CONDITION QT_FEATURE_settings LIBRARIES QtLibraryInfo)` links `QtLibraryInfo` only when `settings` feature exists.
  - Windows override: `WIN32_EXECUTABLE FALSE` (console app behavior).
- **Dependencies**: Qt internal CMake APIs, Core tools target, optional `QtLibraryInfo` based on feature flag.
- **Integration role**: Build-system bridge that ensures `qtpaths` is compiled as a Qt tool, feature-gated, and platform-adjusted.
- **Risks**:
  - Feature mismatch (`QT_FEATURE_settings`) can alter available CLI capabilities at runtime.
  - Internal Qt CMake macros are not public-stable APIs for external consumers.
- **Study notes**:
  - Cross-check with `qtpaths.cpp` feature guards (`QT_CONFIG(settings)`) for build/runtime behavior alignment.
  - Verify install/link behavior from `INSTALL_VERSIONED_LINK` in packaging flows.

### `sources/desktop/qtbase/src/tools/qtpaths/qtpaths.cpp`

- **Purpose**: Implements `qtpaths` command-line frontend for querying standard locations, locating files/dirs, finding executables, and (optionally) querying Qt properties.
- **Important symbols/configuration**:
  - Utility functions: `message()`, `error()` (fatal exit), `types()`, `parseLocationOrError()`, `searchStringOrError()`.
  - `StringEnum` + `lookupTableData[]` maps user-facing type strings to `QStandardPaths::StandardLocation`, with `hasappname`-based `<APPNAME>` normalization via `mapName()`.
  - Command-line options include:
    - Path/location operations: `--types`, `--paths`, `--writable-path`, `--locate-*`, `--find-exe`, `--display`, `--testmode`.
    - Hidden compatibility/introspection: `--qt-version`, `--install-prefix`, `--binaries-dir`, `--plugin-dir`.
    - Qt property query path: `--qt-query`, `--query-format` (`qmake` default, `json` supported), `--qtconf`.
  - Path list separator is OS-specific (`;` on Windows, `:` elsewhere).
  - `QT_CONFIG(settings)` gate controls availability of `--qt-query/--qtconf/--query-format`; unsupported builds emit explicit error.
- **Dependencies**:
  - Qt Core APIs: `QCoreApplication`, `QCommandLineParser`, `QStandardPaths`, `QLibraryInfo`.
  - Optional private/internal pieces under `QT_CONFIG(settings)`: `qlibraryinfo_p.h`, `qmakelibraryinfo.h`, `propertyprinter.h`, `property.h`.
  - C stdio for output.
- **Integration role**:
  - User-facing diagnostic/tooling binary used by developers/scripts to inspect environment-dependent Qt paths and Qt installation properties.
  - Coupled to build-time feature flags from CMake (`QT_FEATURE_settings`).
- **Risks**:
  - Option exclusivity: most modes require exactly one effective action; multiple result-producing options trigger `"Several options given..."`.
  - `--query-format` currently has a default and may be seen as “set”; logic depends on parser semantics and could be fragile across parser behavior changes.
  - For locate/find operations, empty result prints empty string and returns failure (`EXIT_FAILURE`), which scripts must handle.
  - Uses private Qt API for `qt.conf` override (`QLibraryInfoPrivate::setQtconfManualPath`), increasing internal coupling risk.
- **Study notes**:
  - Review `QCommandLineParser::isSet` behavior for defaulted options to confirm `--query-format` validation path.
  - Compare `lookupTableData` with current `QStandardPaths` enum set for drift.
  - Inspect `QMakeProperty::queryProperty` return/format expectations when integrating into automation.

