# Research: sources/desktop/qtbase/src/tools/androiddeployqt/CMakeLists.txt

Source group: `group-014713-ecdad6d46c68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/androiddeployqt/CMakeLists.txt`
**Purpose**
Builds and registers the `androiddeployqt` executable as a Qt user-facing tool.

**Important symbols/configuration**
- `qt_get_tool_target_name(target_name androiddeployqt)`: resolves final target name.
- `qt_internal_add_tool(...)`:
  - Source: `main.cpp`
  - Links: `Qt::Core`
  - Includes shared helpers from `../shared`
  - Defines strict Qt API guards (`QT_NO_CAST_*`, `QT_NO_FOREACH`, etc.).
  - `INSTALL_VERSIONED_LINK`, `USER_FACING`, `TOOLS_TARGET Core`.
- `qt_internal_return_unless_building_tools()`: hard gate; tool only builds in tool-enabled configurations.
- `set_target_properties(... WIN32_EXECUTABLE FALSE)`: console app on Windows.
- Windows-only compile tweak: `-U__STRICT_ANSI__`.

**Dependencies**
- Qt internal CMake API/macros from qtbase build system.
- Qt Core module.

**Integration role**
- Entry point for wiring this deploy tool into the Qt tools build/install pipeline.

**Risks**
- Internal Qt CMake macros are not stable public API; external reuse is fragile.
- Windows compile flag adjustment (`-U__STRICT_ANSI__`) can affect compiler behavior subtly.

**Study notes**
- Treat this file as build wiring only; behavioral logic is entirely in `main.cpp`.


## `sources/desktop/qtbase/src/tools/androiddeployqt/main.cpp`
**Purpose**
Implements end-to-end Android packaging/deployment for Qt apps: read deployment JSON, resolve/copy dependencies, patch templates, build via Gradle, optionally sign/install/copy artifacts.

**Important symbols/configuration**
- Core state:
  - `Options`: central config/state (CLI flags, SDK/NDK/JDK, arch map, dependency sets, packaging/sign/install toggles).
  - `QtDependency`, `QtInstallDirectoryWithTriple`.
- Main pipeline (`main`):
  1. `parseOptions`
  2. `readInputFile`
  3. per-architecture loop: dependency scan/copy (`readDependencies`, `copyQtFiles`, extras, STL)
  4. template/resources update (`copyAndroidTemplate`, `updateAndroidFiles`, `createRcc`)
  5. build/sign/install (`buildAndroidProject`, `signPackage`, `installApk`)
- Key helpers:
  - ELF/arch: `llvmReadobjPath`, `fileArchitecture`, `getQtLibsFromElf`, `readDependenciesFromElf`.
  - QML scan: `scanImports` via `qmlimportscanner`.
  - Template patching: `updateLibsXml`, `updateAndroidManifest`, `updateFile`.
  - Packaging/signing: `buildAndroidProject`, `zipalignPath`, `signPackage`, `signAAB`.
- Input contract:
  - Heavy reliance on deployment JSON keys (`sdk`, `qt`, `architectures`, `ndk`, `toolchain-prefix`, `stdcpp-path`, `application-binary`, etc.).
- Error model:
  - `ErrorCode` enum maps pipeline failure stages to exit codes.

**Dependencies**
- QtCore facilities (`QJson*`, `QXmlStreamReader`, `QDirListing`, `QSettings`, `QProcess`, etc.).
- Shared local headers: `depfile_shared.h`, `shellquote_shared.h`.
- External tools invoked through shell:
  - NDK `llvm-readobj`
  - `qmlimportscanner`, `rcc`
  - `gradlew`
  - Android SDK: `adb`, `zipalign`, `apksigner`
  - JDK: `jarsigner` (AAB path)

**Integration role**
- This is the operational bridge between Qt build metadata (`android-*-deployment-settings.json`) and Android artifacts (`apk/aab/aar`), including ABI-aware dependency assembly and manifest/libs template realization.

**Risks**
- `parseCmakeBoolean` appears logically wrong (uses `QString::compare` results directly with `||`), likely evaluating most strings as truthy; this can mis-handle flags like `android-no-deploy-qt-libs`.
- Extensive shell command assembly, mostly quoted, but still sensitive to path/content correctness and external tool availability.
- File mutation/copy behavior can overwrite generated/user-adjusted outputs in package dir; cleanup logic is broad.
- Architecture inference depends on filename pattern or `llvm-readobj`; failures silently skip some assets in non-verbose mode.
- Many operations depend on current working directory changes (`QDir::setCurrent`), increasing fragility in unusual execution contexts.

**Study notes**
- Best way to understand behavior is by following `main` and mapping each step to the corresponding `Options` fields it consumes/mutates.
- For debugging packaging issues, focus first on:
  1. `readInputFile` JSON parsing and arch enablement
  2. `readDependenciesFromElf` recursion
  3. `updateLibsXml`/`updateAndroidManifest` output substitutions
  4. Gradle/signing command construction and tool path resolution.

