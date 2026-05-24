# Research: sources/desktop/qtbase/tests/auto/corelib/text/qlocale/test/CMakeLists.txt

Source group: `group-015979-3a9d7d177475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/test/CMakeLists.txt`

### Purpose
Build configuration for the `tst_qlocale` Qt auto-test. It defines how the locale test executable is built, conditionally extended, and linked to an auxiliary dependency (`syslocaleapp`) when process support exists.

### Important symbols / configuration
- `qt_internal_add_test(tst_qlocale ...)`
  - Creates the test target `tst_qlocale`.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test output one level above the current binary dir.
  - `SOURCES ../tst_qlocale.cpp` points to the test implementation source.
  - `LIBRARIES Qt::CorePrivate Qt::TestPrivate` links private Qt internals and private test APIs.
- `qt_internal_extend_target(... CONDITION embedded ...)`
  - On `embedded`, adds `Qt::Gui` linkage.
- `qt_internal_extend_target(... CONDITION NOT QT_FEATURE_doubleconversion AND NOT QT_FEATURE_system_doubleconversion ...)`
  - Adds compile define `QT_NO_DOUBLECONVERSION` when neither bundled nor system double-conversion support is present.
- `if(QT_FEATURE_process) add_dependencies(tst_qlocale syslocaleapp) endif()`
  - Enforces build order: test depends on helper app `syslocaleapp` only when process feature is enabled.

### Dependencies
- Direct link dependencies:
  - `Qt::CorePrivate`
  - `Qt::TestPrivate`
  - Conditionally `Qt::Gui` (embedded builds)
- Build-time target dependency:
  - `syslocaleapp` (conditional on `QT_FEATURE_process`)
- Feature gates:
  - `embedded`
  - `QT_FEATURE_doubleconversion`
  - `QT_FEATURE_system_doubleconversion`
  - `QT_FEATURE_process`

### Integration role
This file wires `tst_qlocale.cpp` into Qt’s internal test infrastructure and adapts behavior across platform/feature matrices. It ensures locale tests compile with the right feature defines and runtime helper availability for process-based locale probing.

### Risks / edge cases
- Uses private Qt libs (`CorePrivate`, `TestPrivate`): tighter coupling to Qt internals; fragile across internal refactors.
- Conditional define `QT_NO_DOUBLECONVERSION` can change code paths materially; missing parity tests across both conversion modes may hide regressions.
- `syslocaleapp` dependency only when `QT_FEATURE_process` is true; test code must gracefully handle no-process environments.
- Embedded-only `Qt::Gui` linkage suggests platform-specific behavior differences that may be under-tested on non-embedded CI.

### Study notes
- Cross-check `../tst_qlocale.cpp` for `#ifdef QT_NO_DOUBLECONVERSION` and process-launch logic to understand why these build conditions exist.
- Inspect where `syslocaleapp` is defined (`../syslocaleapp`) to map inter-test communication and expected runtime artifacts.
- Verify CI coverage matrix includes:
  - embedded vs non-embedded
  - with/without double-conversion
  - with/without process feature

