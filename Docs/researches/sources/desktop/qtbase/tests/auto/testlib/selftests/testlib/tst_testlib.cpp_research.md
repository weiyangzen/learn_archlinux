# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/testlib/tst_testlib.cpp

Source group: `group-016553-b88ef521f6a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/testlib/CMakeLists.txt`

**Purpose**
- Defines a Qt selftest executable named `testlib` for Qt TestLib internals/edge behavior checks.

**Important symbols / configuration**
- `qt_internal_add_executable(testlib ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: exceptions enabled for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps artifact in build tree.
  - `SOURCES tst_testlib.cpp`
  - `LIBRARIES Qt::Test`
- `qt_internal_apply_testlib_coverage_options(testlib)`: applies internal coverage/test instrumentation settings.

**Dependencies**
- Build-system-level dependence on Qt internal CMake APIs (`qt_internal_*` functions).
- Link dependency on `Qt::Test`.

**Integration role**
- Registers this selftest target in `qtbase/tests/auto/testlib/selftests`, making it runnable by Qt’s test infrastructure and coverage pipeline.

**Risks**
- Uses internal CMake helpers; portability outside Qt’s build environment is low.
- Coverage behavior can vary if `qt_internal_apply_testlib_coverage_options` semantics change.

**Study notes**
- Good minimal reference for wiring a Qt selftest target with internal macros.
- Demonstrates expected pattern: add executable + apply coverage options.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/testlib/tst_testlib.cpp`

**Purpose**
- Exercises QTest functionality not covered elsewhere: app name/object handling, delay defaults, and floating-point comparisons (including NaN/Inf/trig-derived values).

**Important symbols / configuration**
- `class tst_TestLib : public QObject` with slots:
  - `basics()`, `delays()`, `reals_data()`, `reals()`.
- Constructor sets `setObjectName("TestObject")` so failure output is deterministic/human-readable.
- `basics()`:
  - `QVERIFY(QByteArray(QTest::currentAppName()).contains("testlib"));`
  - `QCOMPARE(QTest::testObject(), nullptr);` intentionally expected to fail in this selftest context (comment indicates this).
- Internal declarations in `namespace QTest`:
  - `int defaultKeyDelay();`
  - `int defaultMouseDelay();`
  - Used though not in public header.
- `delays()` validates non-negative delay defaults.
- Data-driven float test:
  - `reals_data()` creates columns `actual`, `expected`, rows for `0`, `qQNaN()`, `qInf()`, `-qInf()`, and trig expressions.
  - Uses both `newRow` and `addRow` API forms.
- `reals()` uses `QFETCH` + `QCOMPARE(actual, expected)`.
- Entry point: `QTEST_APPLESS_MAIN(tst_TestLib)`.

**Dependencies**
- `QTest` framework and macros.
- QtCore math/numeric utilities: `qSin`, `qCos`, `qInf`, `qQNaN`, constants like `M_PI`.
- MOC via `#include "tst_testlib.moc"` and `Q_OBJECT`.

**Integration role**
- Acts as a selftest validating TestLib behavior and output characteristics for Qt’s own regression/confidence suite.
- Helps ensure QTest comparison logic for special floating-point values remains stable.

**Risks**
- Relies on non-public `QTest` functions (`defaultKeyDelay`, `defaultMouseDelay`): brittle against internal API changes.
- Floating-point rows using trig identities (`qSin(9*M_PI_2)`, `qCos(15*M_PI)`) may be sensitive to platform/precision differences if exact comparison semantics change.
- Intentional failure-oriented checks can confuse maintainers if test intent is not remembered.

**Study notes**
- Useful example of Qt data-driven tests with special IEEE-754 cases.
- Shows why deterministic object naming matters for golden-output/selftest comparisons.
- Worth tracing alongside other selftests that validate expected-failure output behavior.

