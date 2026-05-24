# Research: sources/desktop/qtbase/src/tools/macdeployqt/macdeployqt/CMakeLists.txt

Source group: `group-014721-a310374146c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/macdeployqt/macdeployqt/CMakeLists.txt`
- **Purpose**: Declares and wires the `macdeployqt` executable as a Qt internal/user-facing tool for macOS deployment.
- **Important symbols/config**:
  - `qt_get_tool_target_name(target_name macdeployqt)`: resolves canonical tool target name.
  - `qt_internal_add_tool(...)`: defines build/install behavior.
  - `TOOLS_TARGET Core`: grouped under Core tools.
  - `USER_FACING`, `INSTALL_VERSIONED_LINK`: exposed to users and installed with versioned link behavior.
  - `TARGET_DESCRIPTION "Qt macOS Deployment Tool"`.
  - `SOURCES`: `../shared/shared.cpp`, `main.cpp`.
  - `DEFINES`: `QT_NO_FOREACH`, `QT_USE_NODISCARD_FILE_OPEN`.
  - `LIBRARIES`: `${FWCoreFoundation}` (Apple CoreFoundation linkage).
  - `qt_internal_return_unless_building_tools()`: short-circuits when tool builds are disabled.
- **Dependencies**: Qt internal CMake APIs/macros and Apple framework linkage variable (`FWCoreFoundation`).
- **Integration role**: Build-system entry point that binds CLI frontend (`main.cpp`) with shared deployment logic (`shared.cpp`) into the distributed `macdeployqt` tool.
- **Risks**:
  - Heavy reliance on Qt internal CMake macros; behavior can shift with Qt build-system internals.
  - Platform/framework variable assumptions (`FWCoreFoundation`) can break on misconfigured Apple SDK/toolchain.
- **Study notes**:
  - Follow `../shared/shared.cpp/.h` for actual deployment/codesign/dmg logic.
  - Check top-level Qt tool-install rules to understand where/version-linking lands in packaging.

## `sources/desktop/qtbase/src/tools/macdeployqt/macdeployqt/main.cpp`
- **Purpose**: CLI orchestration layer for `macdeployqt`; parses arguments, validates inputs, and invokes shared deployment operations in order.
- **Important symbols/config**:
  - Entry: `QCoreApplication app(argc, argv)`.
  - Usage/help path when missing/invalid first arg.
  - Key flags: `-no-plugins`, `-dmg`, `-no-strip`, `-use-debug-libs`, `-verbose=`, `-executable=`, `-qmldir=`, `-qmlimport=`, `-always-overwrite`, `-codesign=`, `-no-codesign`, `-hardened-runtime`, `-timestamp`, `-sign-for-notarization=`, `-appstore-compliant`, `-libpath=`, `-fs=`.
  - Undocumented flag: `-deploy-framework`.
  - External globals from shared layer: `runStripEnabled`, `alwaysOwerwriteEnabled`, `librarySearchPath`, `runCodesign`, `hardenedRuntime`, `appstoreCompliant`, `deployFramework`, `secureTimestamp`, `logLevel`.
  - Main flow calls:
    - `deployQtFrameworks(...)`
    - optional `fixupFramework(...)`
    - optional `deployQmlImports(...)` + framework list refresh via `findAppFrameworkNames(...)`
    - plugin phase with `deployPlugins(...)` and `createQtConf(...)`
    - optional `stripAppBinary(...)`, `codesign(...)`, `createDiskImage(...)`
- **Dependencies**:
  - QtCore classes: `QCoreApplication`, `QDir`, `QDirListing`, `QLibraryInfo`, `QStringList`, `QSet`.
  - Shared deployment API via `../shared/shared.h`.
  - Runtime availability of Qt plugins path (`QLibraryInfo::PluginsPath`).
- **Integration role**: Connects user intent (CLI options) to low-level deployment routines; enforces option compatibility and controls operation sequencing (frameworks → QML imports → plugins → strip/sign/dmg).
- **Risks**:
  - Global mutable `extern` flags couple this file tightly to shared implementation and can complicate reasoning/testing.
  - Typo in symbol name `alwaysOwerwriteEnabled` suggests fragile cross-file contract.
  - Some argument parsing accepts prefixes only (`startsWith`), so malformed forms may be partially accepted depending on content.
  - `-deploy-framework` is explicitly undocumented and “may not work as intended”.
  - Codesign/notarization toggles are stateful and order-sensitive (`-no-codesign` conflict checks).
- **Study notes**:
  - Review `shared.h/.cpp` to map each global and called function to side effects.
  - Verify whether `-verbose` without `=` behaves as intended (`indexOf("=")` can be `-1`).
  - Trace plugin filtering behavior under `-appstore-compliant` in shared plugin deployment code.

