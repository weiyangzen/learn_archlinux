# Research: sources/desktop/qtbase/tests/auto/tools/rcc/CMakeLists.txt

Source group: `group-016635-a348c4b0b3b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/rcc/.gitignore`
- **Purpose**: Keeps generated test artifacts out of version control.
- **Important entries**:
  - `tst_rcc`: built test executable.
  - `data/binary/*.rcc`: binary resource bundles produced during `binary_data()` setup.
- **Integration role**: Supports clean test-tree hygiene for local/CI runs where `rcc` outputs files under test data directories.
- **Risks**:
  - Pattern is narrow (`*.rcc` only under `data/binary`), so other generated files must be cleaned elsewhere (handled in test cleanup for `.d`/`.qrc.cpp`).
- **Study notes**: Confirms the test intentionally writes artifacts into source-adjacent test data paths.

### `sources/desktop/qtbase/tests/auto/tools/rcc/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_rcc` auto-test target and compile-time embedded resources.
- **Important symbols/configuration**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_rcc SOURCES tst_rcc.cpp)`.
  - Multiple `qt_internal_add_resource(...)` blocks (`images`, `size-0`, `size-2-0-35-1`, `size-1`) with `PREFIX "/"` and `BASE` roots.
  - Explicit dependency: `add_dependencies(tst_rcc Qt::rcc)`.
- **Dependencies**:
  - Qt internal CMake APIs and Qt build internals package.
  - `Qt::rcc` tool target availability at test runtime.
- **Integration role**:
  - Provides static resources consumed by `readback()` tests.
  - Ensures `rcc` executable is built before runtime process-invocation tests (`rcc()`, `binary()`, `depFileGeneration()`, `python()`).
- **Risks**:
  - Resource list drift between CMake and expected files can break readback assertions.
  - Internal Qt CMake macros imply this is tightly coupled to Qt’s build system, not generic CMake.
- **Study notes**: There are two resource pipelines in this suite: compile-time embedded resources (via CMake) and runtime-generated resources (via invoking `rcc` in test code).

### `sources/desktop/qtbase/tests/auto/tools/rcc/tst_rcc.cpp`
- **Purpose**: End-to-end validation suite for `rcc` behavior: C++ output stability, binary resource generation/lookup, depfile generation, Python generator output, and resource readback integrity.
- **Important symbols/configuration**:
  - Test class: `tst_rcc` with slots `rcc`, `binary`, `readback`, `depFileGeneration`, `python`.
  - Setup:
    - `m_rcc` from `QLibraryInfo::LibraryExecutablesPath + "/rcc"`.
    - `m_dataPath` via `QFINDTESTDATA("data")`.
  - Process diagnostics helpers: `msgProcessStartFailed`, `msgProcessTimeout`, `msgProcessCrashed`, `msgProcessFailed`.
  - Core comparator: `doCompare(...)`:
    - supports `IGNORE:` lines,
    - Python-comment tolerant matching (`#`),
    - dynamic `TIMESTAMP:` expansion from filesystem metadata (UTC msecs -> byte list).
  - Architecture conditionals:
    - expected output switches on `sizeof(size_t)` (32/64-bit baselines).
  - Locale-sensitive binary tests:
    - loads optional `.locale` files and validates locale-specific `.expected` maps.
    - uses `QLocale::setDefault` with `qScopeGuard` restoration.
  - Cleanup:
    - removes generated `*.rcc`, depfiles `*.d`, and generated `*.qrc.cpp`.
- **Dependencies**:
  - Qt Test framework (`QTest`), QtCore I/O/process/resource/locale APIs.
  - External executable dependency on built `rcc`.
  - On-disk golden files under `data/` (`*.expected`, `*.qrc`, locale variants, depfile expectations).
- **Integration role**:
  - Validates both tool invocation contract (`rcc` CLI flags like `-no-compress`, `-binary`, `-d`, `-g python`) and runtime resource semantics (`QResource::registerResource`, lookup/content equality).
  - Acts as regression protection for format-sensitive outputs and locale resolution behavior.
- **Risks**:
  - High brittleness to formatting/order changes in generated outputs (intentional golden-file testing).
  - Timestamp-based assertions depend on file mtime and expected markers being synchronized.
  - Locale/environment differences could affect locale-specific expectations if test data is incomplete.
  - Writes generated artifacts into source tree test-data dirs; interrupted runs may leave residue (partially mitigated by cleanup).
- **Study notes**:
  - `-no-compress` is consistently used to stabilize outputs across compression backend changes.
  - `binary_data()` is data-driven by filesystem discovery (`*.qrc`), making new fixtures auto-enrolled.
  - The test covers both structural correctness (resource path sets) and byte-for-byte payload correctness.

