# Research: sources/desktop/qtbase/src/tools/harmonydeployqt/CMakeLists.txt

Source group: `group-014719-dd826991d804`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/harmonydeployqt/CMakeLists.txt`

**Purpose**
Build definition for the `harmonydeployqt` host-side deployment tool in QtBase tools.

**Important symbols/config**
- `qt_get_tool_target_name(target_name harmonydeployqt)`: resolves canonical target naming.
- `qt_internal_add_tool(...)`:
  - `TARGET_DESCRIPTION "Qt HarmonyOS Deployment Tool"`
  - `TOOLS_TARGET Core`, `USER_FACING`, `INSTALL_VERSIONED_LINK`
  - source: `main.cpp`
  - defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`
  - links: `Qt::Core`
  - include path: `../shared` (for shared depfile helpers)
- `qt_internal_return_unless_building_tools()`: guard to avoid building tool in non-tools configurations.
- `set_target_properties(... WIN32_EXECUTABLE FALSE)`: keeps console behavior on Windows.

**Dependencies**
- Qt internal CMake APIs (`qt_internal_add_tool`, etc.).
- Qt Core module and shared helper headers from sibling `../shared`.

**Integration role**
- Registers and installs a user-facing Qt tooling executable consumed by HarmonyOS deployment flows (likely from Qt CMake deployment macros).

**Risks / notes**
- Tool is tightly coupled to Qt internal CMake functions; portability outside Qt build system is low.
- Only `Qt::Core` linked: any future expansion needing other Qt modules must update CMake.

---

## `sources/desktop/qtbase/src/tools/harmonydeployqt/main.cpp`

**Purpose**
Implements a full HarmonyOS packaging/deployment pipeline for Qt apps/tests:
1. Read JSON deployment config + CLI flags.
2. Copy/customize HarmonyOS template project.
3. Collect/copy app/test binaries, Qt libs/plugins/QML assets, transitive ELF deps.
4. Optionally configure signing (`hap-sign.py`), build with `hvigorw`, install via `hdc`.
5. Optionally emit CMake DEPFILE.

**Important symbols/config**
- Global: `dependenciesForDepfile` accumulates input files affecting output HAP.
- Core config struct: `Options` (CLI flags, JSON fields, Qt dirs, metadata, test-bundle mode, depfile settings, timing).
- Parsing/config:
  - `parseCommandLine()`, `readInputConfiguration()`
  - JSON keys include `application-binary`, `harmonyos-package-source-directory`, `qtLibsDirectory`, `qtPluginsDirectory`, `qtQmlDirectory`, `extra-libs-dirs`, `permissions`, metadata keys, etc.
- Template and manifest mutation:
  - `copyTemplate()`, `customizeTemplate()`
  - Sentinel/regex replacement for `app.json5` and `module.json5`
  - Helpers: `reasonNeedsPromotion()`, `synthesizePermissionReasonId()`, `jsonStringEscape()`
- Dependency deployment:
  - ELF tools: `findLlvmReadobj()`, `readElfDependencies()`, `readElfSoname()`
  - Graph walk: `detectAndCopyDependencies()`
  - Plugin/QML handling: `copyPlugins()`, `scanQmlImports()`, `copyQmlImports()`, `copyAllQmlModules()`
- Build/install/sign:
  - `updateSigningConfig()`, `buildHap()`, `installToDevice()`
- Test mode:
  - `scanTestBinariesDir()`, `copyTestBinaries()`, `writeTestBinariesList()`

**Dependencies**
- Qt Core APIs: file/process/json/CLI/path utilities (`QProcess`, `QJsonDocument`, `QCommandLineParser`, etc.).
- External tools at runtime:
  - `qmlimportscanner`, `llvm-readobj`
  - HarmonyOS toolchain: `hvigorw`, `hdc`
  - Python + `hap-sign.py`
- Shared Qt helper header: `../shared/depfile_shared.h`.

**Integration role**
- Acts as deployment backend analogous to `androiddeployqt` pattern, fed by Qt CMake-generated JSON.
- Produces HarmonyOS project/HAP artifacts and depfile data for incremental CMake builds.
- Supports both normal app packaging and “test bundle” packaging.

**Risks**
- Manifest customization uses targeted regex/sentinel substitution; template format drift can silently break substitutions.
- `releaseMode` currently does not change build task (`assembleHap` for both modes), so release/debug distinction may be incomplete.
- Dependency tracking list may include duplicates (no dedup before depfile write).
- Extensive fallback path heuristics (template/tool/Qt dir discovery) can behave differently across build layouts.
- ELF parsing depends on `llvm-readobj` output format assumptions.
- In `--no-build` cases, depfile target path is synthesized; mismatch risk if expected output naming changes.

**Study notes**
- The code is organized as a linear phase pipeline in `main()`, good entry point for tracing behavior.
- Two operation modes (`testBundleMode` vs standard) diverge significantly; analyze both when modifying deployment logic.
- The most fragile areas are template mutation and runtime dependency resolution; changes should include template/schema/tool-output compatibility checks.

