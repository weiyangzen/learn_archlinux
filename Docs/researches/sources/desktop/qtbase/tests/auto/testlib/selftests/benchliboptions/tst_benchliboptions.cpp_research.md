# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/benchliboptions/tst_benchliboptions.cpp

Source group: `group-016500-5fb1db375061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/benchliboptions/CMakeLists.txt`

**Purpose**
- Defines a selftest executable `benchliboptions` for Qt Test benchmark option behavior.

**Important symbols / configuration**
- `qt_internal_add_executable(benchliboptions ...)`
  - `NO_INSTALL`: test binary is build-only.
  - `EXCEPTIONS`: explicitly enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to this test build dir.
  - `SOURCES tst_benchliboptions.cpp`
  - `LIBRARIES Qt::Test`
- `qt_internal_apply_testlib_coverage_options(tst_selftests)`: applies testlib coverage-related build options in the selftests scope.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper macro).
- `Qt::Test` module linkage.

**Integration role**
- Build glue for one selftest binary under `tests/auto/testlib/selftests`, ensuring it is compiled consistently with Qt’s internal test infrastructure.

**Risks**
- Relies on internal Qt CMake macros; portability outside Qt’s build system is low.
- If coverage options target naming/scoping changes, this test may silently lose intended instrumentation.

**Study notes**
- Useful as a minimal template for adding new Qt selftest executables with benchmark coverage settings.


### `sources/desktop/qtbase/tests/auto/testlib/selftests/benchliboptions/tst_benchliboptions.cpp`

**Purpose**
- Self-validates Qt benchmark CLI option handling (`-eventcounter`, `-iterations`, `-minimumvalue`) by running benchmark-based test cases under different argument sets.

**Important symbols / behavior**
- `TestEventDispatcher : QAbstractEventDispatcherV2`
  - Stubbed dispatcher methods intentionally avoid real event processing to keep benchmark inputs deterministic and free of spontaneous events.
- `tst_BenchlibOptions::threeEvents()`
  - Uses `QBENCHMARK` and calls `filterNativeEvent` three times; this creates a predictable event count per benchmark iteration.
- Three test classes:
  - `tst_BenchlibOptions` (baseline run),
  - `tst_BenchlibFifteenIterations` (`-iterations 15`),
  - `tst_BenchlibOneHundredMinimum` (`-minimumvalue 100`).
- `main(...)`
  - Appends `-eventcounter` to argv for all runs.
  - Executes the same benchmark logic three times with different benchmark control flags via `QTest::qExec`.
  - Aggregates return codes.

**Dependencies**
- Qt Core / Test: `QCoreApplication`, `QTest`, `QAbstractEventDispatcher`.
- Platform-conditional Win event notifier support (`QWinEventNotifier`) for Windows builds.
- Qt meta-object system (`Q_OBJECT`, generated `moc` include).

**Integration role**
- Part of Qt Test selftests suite verifying benchmark framework option semantics, not product runtime logic.
- Exercises test runner argument parsing and benchmark loop termination criteria.

**Risks / quirks**
- `TestEventDispatcher dispatcher;` is constructed but not explicitly installed; effectiveness depends on ambient dispatcher behavior and may be less explicit than intended.
- Benchmark depends on `filterNativeEvent` behavior; if internals change, event-count assumptions could drift.
- Arg vector uses `const_cast<char**>` for `qExec`, which is common but inherently mutable-interface bridging.

**Study notes**
- This file is primarily about *test framework contract checks* (CLI benchmark controls), not microbenchmark performance.
- Good reference for multi-pass `qExec` patterns with varied per-run arguments in one binary.

