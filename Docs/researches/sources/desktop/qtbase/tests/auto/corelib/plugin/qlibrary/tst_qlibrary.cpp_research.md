# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/tst_qlibrary.cpp

Source group: `group-015339-cd56acb3c755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/.gitignore`
- **Purpose**: Keeps test-generated binaries/artifacts out of source control for the `QLibrary` autotest area.
- **Important entries**:
  - Test executable: `tst_qlibrary`
  - Windows/import artifacts: `mylib.dll`, `mylib.lib`, `mylib.exp`, `mylib2.*`, `system.qt.test.mylib.dll`
  - Alternate naming/suffix cases: `mylib.dl2`, `mylib_noextension`
- **Dependencies/Integration role**: Aligned with test cases in `tst_qlibrary.cpp` that exercise unusual library naming and suffix handling.
- **Risks**:
  - If helper artifact names change but `.gitignore` is not updated, generated files may pollute working trees.
- **Study notes**:
  - The ignore list itself documents key fixture names used by platform-specific load tests.

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/CMakeLists.txt`
- **Purpose**: Build entrypoint for the `tst_qlibrary` test suite and its helper libraries.
- **Important configuration**:
  - Standalone-test bootstrap path:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qlibrary LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Subdirectories:
    - `archlib`, `lib`, `lib2`, `tst`
- **Dependencies**:
  - Qt internal build infra (`Qt6BuildInternals`).
  - Local helper-library targets in sibling subdirs.
- **Integration role**:
  - Ensures helper shared libraries are built before the actual test binary so runtime loading/resolution scenarios are valid.
- **Risks**:
  - Test source contains skips noting helper-library CMake issues on some platforms; this file/subdirs are part of that fragility surface.
- **Study notes**:
  - Treat this as orchestration glue; the core test behavior lives in `tst_qlibrary.cpp` plus helper lib subdirs.

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/tst_qlibrary.cpp`
- **Purpose**: Cross-platform behavioral test suite for `QLibrary` loading/unloading, symbol resolution, filename heuristics, version selection, and error reporting.
- **Important symbols/configuration**:
  - Platform extension/prefix matrix via macros (`SUFFIX`, `PREFIX`, `*_VALID`) controls expectations for `isLibrary()` and path construction.
  - `tst_QLibrary` test class with major slots:
    - Load lifecycle: `load`, `unload`, `unload_after_implicit_load`, `multipleInstancesForOneLibrary`
    - Resolution and errors: `resolve`, `errorString`
    - Naming/versioning: `version`, `loadTwoVersions`, `archSpecificVersion`, `setFileNameAndVersion*`, `fileName`
    - Hints/metadata: `loadHints`, `isLibrary`
  - Helper: `sys_qualifiedLibraryName()`.
  - Internal API use: `QtCore/private/qlibrary_p.h` + `QLibraryPrivate::get(...)->unload()` in `cleanup()`.
- **Dependencies**:
  - Qt Test (`QTest`), Core (`QLibrary`, `QDir`, `QTemporaryDir`, `QFile`, `QRegularExpression`).
  - Runtime helper libs (`mylib`, versioned variants, `myarchlib`, dotted-name libraries).
  - CPU feature probe path in `archSpecificVersion()` (`__builtin_cpu_supports`) under glibc x86_64.
- **Integration role**:
  - Validates `QLibrary` contract under many OS-specific naming/linker conventions and multi-instance refcount behavior.
  - Acts as regression coverage for known bug patterns (e.g., load hints isolation `QTBUG-39642`).
- **Risks**:
  - Heavy platform conditionals and `QSKIP`s reduce coverage on Android/Windows/OHOS/AIX.
  - Some assertions depend on exact/regex-matched error string forms, potentially brittle across toolchains/loader implementations.
  - `cleanup()` force-unload logic using private API may hide lifecycle issues or diverge from public-API behavior.
  - Comments indicate known fixture/build inconsistencies (`### FIXME` skips).
- **Study notes**:
  - Track data-driven tests (`*_data`) first; they encode intended compatibility matrix.
  - Focus on differences between implicit load (`resolve`) and explicit load/unload semantics.
  - Versioning tests are central for Unix-like loader behavior; not universally applicable by design.

