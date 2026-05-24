# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatagswithglobaltags/tst_printdatatagswithglobaltags.cpp

Source group: `group-016537-424e6582175e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatagswithglobaltags/CMakeLists.txt`

- **Purpose:** Defines the selftest executable `printdatatagswithglobaltags` for Qt TestLib behavior validation.
- **Key build symbols/config:**
  - `qt_internal_add_executable(printdatatagswithglobaltags ...)`
  - `NO_INSTALL` keeps it test-only.
  - `EXCEPTIONS` enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}` places binary in the local build dir.
  - `SOURCES tst_printdatatagswithglobaltags.cpp`
  - `LIBRARIES Qt::Test`
  - `qt_internal_apply_testlib_coverage_options(...)` applies coverage/test instrumentation policies.
- **Dependencies:** Qt internal CMake API and `Qt::Test` module.
- **Integration role:** Registers one selftest binary within `qtbase/tests/auto/testlib/selftests`, using standard Qt internal test target conventions.
- **Risks/maintenance notes:** Relies on internal macros (`qt_internal_*`), so portability outside Qt’s own build system is limited.
- **Study notes:** This is a minimal canonical pattern for a Qt selftest target: one source, one testlib dependency, internal coverage hook.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatagswithglobaltags/tst_printdatatagswithglobaltags.cpp`

- **Purpose:** Selftest for TestLib data-tag printing behavior when both global dataset (`initTestCase_data`) and per-test datasets are present, with `-datatags` forced at runtime.
- **Important symbols/structure:**
  - Test class: `tst_PrintDataTagsWithGlobalTags : QObject` with `Q_OBJECT`.
  - Global data provider: `initTestCase_data()` adds columns `f`, `g` and rows `"global data tag 1 "` and `"global data tag 2"`.
  - Per-test data providers:
    - `a_data()` with columns `x`, `y`, rows `"data tag a1 "` and `"data tag a2"`.
    - `c_data()` with column `x`, rows `"data tag c1"`, `"data tag c2"`, `"data tag c3"`.
  - Test slots: `initTestCase()`, `a()`, `b()`, `c()` are empty; behavior under test is framework output/selection rather than assertions.
  - Entry macro: `QTEST_MAIN_WRAPPER(...)` mutates argv to append `"-datatags"` before `QTEST_MAIN_SETUP()`.
  - MOC include: `"tst_printdatatagswithglobaltags.moc"`.
- **Dependencies:** `#include <QTest>`, Qt meta-object system, TestLib data-driven APIs (`addColumn`, `newRow`), wrapper macro support.
- **Integration role:** Acts as a regression/behavior selftest in Qt TestLib’s selftest suite, validating CLI-driven datatag reporting paths.
- **Risks/edge cases:**
  - Row names include trailing spaces in some tags (`"global data tag 1 "`, `"data tag a1 "`), likely intentional; output normalization/trim behavior may affect expected logs.
  - Since test bodies are empty, failures will come from harness behavior changes, argument handling, or datatag formatting differences.
  - `argv` rewriting via `const_cast` is controlled but sensitive to wrapper/macro contract changes.
- **Study notes:** Focus on how global `_data` combines with per-test `_data`, and how `-datatags` alters emitted test identifiers; this file is primarily an output-format/runner-behavior probe, not logic verification.

