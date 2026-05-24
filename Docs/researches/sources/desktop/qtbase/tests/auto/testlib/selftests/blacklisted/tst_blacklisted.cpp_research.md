# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/blacklisted/tst_blacklisted.cpp

Source group: `group-016503-96ec38ebb5a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/blacklisted/BLACKLIST`

**Purpose**
- Defines blacklist rules for the `blacklisted` selftest, forcing every test function into each blacklist outcome bucket (`pass`, `skip`, `fail`, `xfail`, `xpass`, and multi/continue variants).

**Important configuration**
- `obscure # no such platform; is ignored`: validates unknown platform tags are ignored.
- Each section (`[pass]`, `[skip]`, etc.) has `*`, so all matching tests are blacklisted under that mode.

**Dependencies**
- Consumed by Qt Test’s blacklist parser at test runtime (not by CMake directly).

**Integration role**
- Drives expected “blacklisted vs skipped vs passed” accounting in `tst_blacklisted.cpp`.
- Acts as fixture data for Qt TestLib blacklist behavior validation.

**Risks**
- Highly coupled to Qt Test blacklist semantics; parser/precedence changes can break expectations.
- `*` wildcard is broad; adding new test slots in the same binary automatically changes exercised cases.

**Study notes**
- This file is intentionally exhaustive to test classification logic, not realistic product blacklist usage.


### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/blacklisted/CMakeLists.txt`

**Purpose**
- Builds the `blacklisted` selftest executable.

**Important symbols/configuration**
- `qt_internal_add_executable(blacklisted ...)`
  - `NO_INSTALL`: test-only artifact.
  - `EXCEPTIONS`: exceptions enabled for this test target.
  - `SOURCES`: `tst_blacklisted.cpp`.
  - `LIBRARIES`: `Qt::TestPrivate` (internal testlib APIs).
- `qt_internal_apply_testlib_coverage_options(blacklisted)`: applies coverage instrumentation settings used by testlib selftests.

**Dependencies**
- Qt internal CMake functions/macros.
- `Qt::TestPrivate` rather than only public `Qt::Test`.

**Integration role**
- Registers this selftest in qtbase’s test build graph; runtime behavior then depends on adjacent `BLACKLIST` file.

**Risks**
- Internal APIs/macros can change across Qt refactors, causing build breakage.
- Using `Qt::TestPrivate` increases fragility versus public API-only tests.

**Study notes**
- Minimal build glue; behavior is almost entirely in `tst_blacklisted.cpp` + `BLACKLIST`.


### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/blacklisted/tst_blacklisted.cpp`

**Purpose**
- Verifies Qt Test blacklist accounting and result classification across pass/fail/skip/xfail/xpass scenarios, including repeated skip/fail and `QEXPECT_FAIL(..., Continue)` flows.

**Important symbols/configuration**
- `#undef QTEST_THROW_ON_FAIL` / `#undef QTEST_THROW_ON_SKIP`: explicitly disabled due to known failing interaction (comment says “fails ### investigate”).
- Class `tst_Blacklisted` with slots:
  - Lifecycle: `init()`, `cleanupTestCase()`.
  - Cases: `pass`, `skip`, `fail`, `xfail`, `multiSkip`, `multiFail`, `xfailContinueSkip`, `xfailContinueFail`, `xpass`, `xpassContinueSkip`, `xpassContinueFail`.
- Counters:
  - `casesTested` starts at `2` (accounts for init/cleanup tests).
  - `passed`, `skipped`, `blacklisted` model expected totals; `cleanupTestCase()` prints expected summary.
- `QTest::ThrowOnFailDisabler` / `ThrowOnSkipDisabler` used in multi-fail/multi-skip to allow repeated `QFAIL`/`QSKIP` emissions in one test body.

**Dependencies**
- `QtCore/QCoreApplication`, `QTest`, and private `<private/qtestlog_p.h>`.
- Runtime blacklist rules from sibling `BLACKLIST`.

**Integration role**
- Core logic test for Qt TestLib selftests: ensures blacklist affects counting and result interpretation as expected, including edge cases where XPASS precedes later skip/fail.

**Risks**
- Depends on private header/API (`qtestlog_p.h`), so internal logging/result behavior changes may cause brittle failures.
- Assertions are partly indirect (counter increments + debug text), so diagnosing regressions may require reading full test output.
- Semantics around `Continue` after `QEXPECT_FAIL` are subtle; behavior changes could alter counted category unexpectedly.

**Study notes**
- Useful to build a quick mapping table when reading:
  - `skip`, `multiSkip`, `xfailContinueSkip` contribute to `skipped`.
  - Most others increment `blacklisted`, including XPASS + subsequent fail/skip continuation paths.
- `QTEST_MAIN(tst_Blacklisted)` makes this a standalone QtTest executable.

