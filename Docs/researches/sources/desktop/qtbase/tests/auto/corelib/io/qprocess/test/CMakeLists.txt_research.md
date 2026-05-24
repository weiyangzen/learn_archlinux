# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/test/CMakeLists.txt

Source group: `group-015195-e9728d4cbb1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/test/CMakeLists.txt`

**Purpose**
- Defines the `tst_qprocess` auto-test target for Qt’s `QProcess` behavior and ensures all helper executables are built before the test runs.

**Important symbols / configuration**
- `qt_internal_add_test(tst_qprocess ...)`: creates the test target.
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"`: places test binary one level above current binary dir, likely to align with helper program lookup conventions in the test code.
- `SOURCES ../tst_qprocess.cpp`: main test implementation file.
- `add_dependencies(tst_qprocess ...)`: hard build-time dependency list of many helper test executables.
- Conditional dependencies:
  - `if(TARGET Qt::Widgets)`: adds `testGuiProcess` only when Widgets is available.
  - `if(WIN32)`: adds Windows-specific helpers (`testProcessEchoGui`, `testSetNamedPipeHandleState`).
  - `if(UNIX)`: adds `testUnixProcessParameters`.

**Dependencies**
- Linked libraries:
  - `Qt::CorePrivate`
  - `Qt::Network`
  - `Qt::TestPrivate`
- Build dependencies include many companion binaries (`testProcessCrash`, `testDetached`, `nospace/onespace/twospaces`, etc.) used as child processes during tests.

**Integration role**
- Acts as the orchestration layer for a process-testing suite: one test binary (`tst_qprocess`) plus many auxiliary executables that simulate edge cases (crash, hang, EOF, output, working directory, spacing in names, platform-specific behaviors).

**Risks / maintenance concerns**
- Tight coupling to helper target names; renames or removals can silently break build graph.
- Platform-conditional coverage differs (`WIN32`, `UNIX`, `Qt::Widgets`), so behavior parity across CI matrices depends on runner configuration.
- Nonstandard output directory assumptions may break if test code expects relative paths and CMake layout changes.

**Study notes**
- Cross-reference `../tst_qprocess.cpp` to see exactly how each helper executable is discovered/launched.
- Verify where each helper target is defined to understand full dependency graph and platform splits.
- Check CI configs to confirm Windows/Unix/Widgets branches are all exercised.

