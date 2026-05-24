# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qrect/CMakeLists.txt

Source group: `group-016068-8b67b85276ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qrect/.gitignore`
- **Purpose**: Ignores the local test binary `tst_qrect` so build artifacts from this test do not pollute version control status.
- **Important symbols/config**: Single entry `tst_qrect`; assumes executable name matches target name.
- **Dependencies**: Indirectly tied to build system output naming (CMake target `tst_qrect`).
- **Integration role**: Keeps this test directory clean during local/CI builds and aligns with repo hygiene for auto tests.
- **Risks**: If output naming changes (platform suffixes, config-specific dirs, renamed target), ignore rule may become incomplete or stale.
- **Study notes**: Minimal file; verify whether higher-level ignore patterns already cover binaries to avoid duplication.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qrect/CMakeLists.txt`
- **Purpose**: Defines the `tst_qrect` auto test build setup for Qt CoreLib tools (`qrect`) tests.
- **Important symbols/configuration**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` initializes a standalone CMake project when outside full Qt build.
    - Requires `cmake_minimum_required(VERSION 3.16)`.
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qrect ...)`
    - `SOURCES tst_qrect.cpp`
    - `LIBRARIES Qt::TestPrivate`
- **Dependencies**:
  - Qt build internals (`Qt6BuildInternals`, `STANDALONE_TEST` component) for standalone mode.
  - Private Qt test library `Qt::TestPrivate` (non-public API surface).
  - Source file `tst_qrect.cpp` (not shown here) contains actual test logic.
- **Integration role**: Bridges this test into Qt’s internal test infrastructure while also allowing independent execution in standalone test contexts.
- **Risks**:
  - Reliance on `Qt::TestPrivate` can break with internal API changes.
  - Conditional build logic can mask configuration issues if environment flags are mis-set.
  - CMake minimum version pinned to 3.16 may constrain older environments.
- **Study notes**:
  - This is infrastructure-only; behavior validation requires reading `tst_qrect.cpp`.
  - Check neighboring Qt test directories for consistent standalone guard patterns and library linkage conventions.

