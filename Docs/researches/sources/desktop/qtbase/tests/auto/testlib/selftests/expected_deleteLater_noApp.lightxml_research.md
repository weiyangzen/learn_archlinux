# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.lightxml

Source group: `group-016486-e44afbcca1cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.xml`
- **Purpose:** Golden XML output for `tst_Cmptest`, validating QtTest comparison diagnostics across many data types and assertion styles.
- **Important symbols/config:** `TestCase/TestFunction/Incident/Message/DataTag/Duration`; placeholders `@INSERT_QT_VERSION_HERE@`; incident types include `pass/fail/xfail`.
- **Dependencies & integration role:** Consumed by selftest harness comparing actual runner XML against expected canonical text; references `cmptest/tst_cmptest.cpp`.
- **Risks & study notes:** Extremely broad coverage (enums, flags, QObject pointers, containers, pixmaps/images, palette, try-verify timeouts); fragile to formatter/message wording changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.junitxml`
- **Purpose:** Expected JUnit report for command-line data selection behavior in `tst_DataTable`.
- **Important symbols/config:** `<testsuite tests="9" failures="0">`, duplicated `fiveTablePasses(...)` entries showing row-level execution; `system-out` carries `QVERIFY(test)`.
- **Dependencies & integration role:** Verifies JUnit backend mapping of Qt data rows to testcase names.
- **Risks & study notes:** Name/row filtering semantics are encoded in exact testcase count/order; brittle to naming policy changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.lightxml`
- **Purpose:** LightXML golden output for same command-line data scenario.
- **Important symbols/config:** Repeated `TestFunction name="fiveTablePasses"` blocks; `Message type="info"` with `DataTag` row names.
- **Dependencies & integration role:** Confirms lightxml reporter preserves row tags and message emission.
- **Risks & study notes:** Duplicate function blocks indicate multiple invocations/filters; ordering must stay deterministic.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.tap`
- **Purpose:** TAP-format expected output for command-line data run.
- **Important symbols/config:** `TAP version 13`, `ok` lines per row, `# inform: QVERIFY(test)`, plan `1..8`.
- **Dependencies & integration role:** Validates TAP adapter emits row-scoped test IDs and informational diagnostics.
- **Risks & study notes:** TAP numbering and plan count are strict; any extra diagnostics can break parser comparisons.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.teamcity`
- **Purpose:** TeamCity service message golden output for command-line data.
- **Important symbols/config:** `##teamcity[testStarted/testFinished/testStdOut]`; `flowId='tst_DataTable'`.
- **Dependencies & integration role:** Ensures CI integration backend escapes and reports row-level test events correctly.
- **Risks & study notes:** TeamCity escaping (`|[`, `|]`, `|n`) and event ordering are high-friction failure points.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.txt`
- **Purpose:** Plain text expected log for command-line data scenario.
- **Important symbols/config:** `INFO/PASS` lines, `Loc:` blocks, totals `8 passed`.
- **Dependencies & integration role:** Baseline for human-readable reporter behavior.
- **Risks & study notes:** Sensitive to wording/punctuation/layout changes in console reporter.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_commandlinedata.xml`
- **Purpose:** Full XML expected output for command-line data run.
- **Important symbols/config:** Environment metadata + per-row `Message`/`Incident` with `DataTag`.
- **Dependencies & integration role:** Canonical XML serializer validation for data-driven test filtering.
- **Risks & study notes:** Structural parity with lightxml but wrapped in `<TestCase>`; drift between formats is a regression signal.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.junitxml`
- **Purpose:** JUnit golden for counting pass/fail/skip combinations in `tst_Counting`.
- **Important symbols/config:** `tests="32" failures="8" skipped="8"`; mixed row-level outcomes and cleanup/init-induced statuses.
- **Dependencies & integration role:** Confirms aggregate counters and testcase-level status mapping.
- **Risks & study notes:** Counting logic is easy to regress when lifecycle (`init/cleanup`) behavior changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.lightxml`
- **Purpose:** LightXML baseline for the same counting matrix.
- **Important symbols/config:** `Incident type="pass|fail|skip"` with row `DataTag`; includes `qdebug` messages from cleanup.
- **Dependencies & integration role:** Verifies incident typing and per-row sequencing.
- **Risks & study notes:** Distinguishes skip vs fail precedence in row execution; critical for report correctness.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.tap`
- **Purpose:** TAP baseline for counting behavior.
- **Important symbols/config:** `ok/not ok`, TAP YAML blocks for failures, `# SKIP` tags, totals `pass 16 fail 8`.
- **Dependencies & integration role:** Tests rich TAP diagnostics and skip/fail encoding.
- **Risks & study notes:** YAML diagnostic fields (`wanted/found/at/file/line`) must remain stable for consumers.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.teamcity`
- **Purpose:** TeamCity expected output for counting matrix.
- **Important symbols/config:** `testFailed`, `testIgnored`, `testStdOut` events mapped from Qt outcomes.
- **Dependencies & integration role:** Validates CI-event mapping for mixed lifecycle and row statuses.
- **Risks & study notes:** Duplicate start/finish around ignored tests and message escaping are integration-sensitive.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.txt`
- **Purpose:** Human-readable expected text for counting matrix.
- **Important symbols/config:** `PASS/FAIL!/SKIP/QDEBUG` lines and final totals `16/8/8`.
- **Dependencies & integration role:** Baseline for default text reporter semantics.
- **Risks & study notes:** Useful quick oracle for whether counter logic or lifecycle hooks changed.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_counting.xml`
- **Purpose:** Full XML baseline for counting matrix.
- **Important symbols/config:** Detailed per-function incidents with row tags and descriptions.
- **Dependencies & integration role:** Source-of-truth XML serialization for mixed outcomes.
- **Risks & study notes:** Mirrors lightxml content; divergence between them suggests reporter inconsistency.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_crashes_1.txt`
- **Purpose:** Partial expected text output for crash selftest phase 1.
- **Important symbols/config:** Contains startup + `initTestCase` pass only.
- **Dependencies & integration role:** Likely checks behavior when process terminates before normal footer.
- **Risks & study notes:** Intentionally incomplete transcript; harness must compare prefix, not full-run totals.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_crashes_2.txt`
- **Purpose:** Expected text output when `tst_Crashes::crash()` is caught as unhandled exception.
- **Important symbols/config:** `FAIL! ... Caught unhandled exception`, synthetic location `.\\qtestcase.cpp(984)`.
- **Dependencies & integration role:** Verifies crash/exception trapping path in QtTest runtime.
- **Risks & study notes:** Hardcoded source location may be version-sensitive if internal file shifts.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.junitxml`
- **Purpose:** JUnit baseline for rich data-driven row execution patterns in `tst_DataTable`.
- **Important symbols/config:** `tests="34" failures="13"`; multiple row naming styles and failure distributions.
- **Dependencies & integration role:** Validates row-to-testcase flattening and failure counting in JUnit backend.
- **Risks & study notes:** Row name formatting (`data 1` vs `data1`) is semantically significant for filtering tools.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.lightxml`
- **Purpose:** LightXML baseline for same datatable behaviors.
- **Important symbols/config:** Function-scoped row incidents, all fails pointing to `datatable/tst_datatable.cpp`.
- **Dependencies & integration role:** Confirms per-row pass/fail sequencing and description text.
- **Risks & study notes:** Coverage includes clustered failures (start/middle/end/isolated), useful for regression localization.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.tap`
- **Purpose:** TAP expected output for datatable scenario.
- **Important symbols/config:** 34 planned tests with detailed YAML `QVERIFY` diagnostics on failures.
- **Dependencies & integration role:** Ensures TAP adapter preserves row names and detailed assertion metadata.
- **Risks & study notes:** TAP parsers rely on strict numbering; row reorderings will cascade failures.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.teamcity`
- **Purpose:** TeamCity baseline for datatable selftest.
- **Important symbols/config:** Event stream for 34 row/slot testcases with `testFailed` details.
- **Dependencies & integration role:** Verifies QtTest TeamCity plugin semantics for data-driven runs.
- **Risks & study notes:** High-volume deterministic order check; CI backend changes can invalidate many lines.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.txt`
- **Purpose:** Plain text baseline for datatable scenario.
- **Important symbols/config:** Mixed `PASS` and `FAIL!` row lines, totals `21 passed, 13 failed`.
- **Dependencies & integration role:** Human-facing reporter canonical output.
- **Risks & study notes:** Good quick sanity for row ordering and failure distribution.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datatable.xml`
- **Purpose:** Full XML baseline for datatable behavior.
- **Important symbols/config:** `<TestFunction>` buckets with row-tagged incidents.
- **Dependencies & integration role:** Validates XML serializer’s handling of data-driven rows and failure metadata.
- **Risks & study notes:** Paired with lightxml; both should stay semantically aligned.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.junitxml`
- **Purpose:** JUnit baseline for `tst_DateTime` compare diagnostics.
- **Important symbols/config:** 7 tests, 3 failures; includes multiline CDATA for `QDateTime` and `QUrl` mismatch text.
- **Dependencies & integration role:** Confirms failure message payloads for temporal/stringified URL types.
- **Risks & study notes:** Locale/timezone-sensitive formatting could destabilize output if not normalized.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.lightxml`
- **Purpose:** LightXML counterpart for datetime selftest.
- **Important symbols/config:** Failing `dateTime` and two `qurl` rows; pass rows `empty urls`, `same urls`.
- **Dependencies & integration role:** Validates row tagging and formatted compare descriptions in lightxml.
- **Risks & study notes:** `Invalid URL:` text exactness is important for downstream parser expectations.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.tap`
- **Purpose:** TAP baseline for datetime compare behavior.
- **Important symbols/config:** `not ok` YAML blocks with `wanted/found` for datetime and URL values.
- **Dependencies & integration role:** Tests TAP emission of structured compare diagnostics.
- **Risks & study notes:** Floating formatting differences in values can break strict golden comparisons.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.teamcity`
- **Purpose:** TeamCity baseline for datetime selftest.
- **Important symbols/config:** `testFailed` details include escaped multiline compare text (`|n`, `|[`, `|]`).
- **Dependencies & integration role:** Ensures proper escaping and message transport to TeamCity.
- **Risks & study notes:** Escape regressions are common and hard to spot without this golden file.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.txt`
- **Purpose:** Plain text baseline for datetime selftest.
- **Important symbols/config:** Multiline `FAIL!` compare diagnostics for datetime and URL mismatches.
- **Dependencies & integration role:** Default reporter regression oracle.
- **Risks & study notes:** Temporal formatting output is a compatibility surface.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_datetime.xml`
- **Purpose:** Full XML baseline for datetime scenario.
- **Important symbols/config:** `qurl` function includes mixed pass/fail row incidents with `DataTag`.
- **Dependencies & integration role:** XML reporter canonicalization of compare failures.
- **Risks & study notes:** Exact message text and whitespace in CDATA are deliberately checked.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.junitxml`
- **Purpose:** JUnit expected output for event-loop `deleteLater` flushing with app present.
- **Important symbols/config:** 5 tests, all pass; setup/check naming encodes behavior under test.
- **Dependencies & integration role:** Verifies lifecycle housekeeping between tests and at exit.
- **Risks & study notes:** Functional semantics live in test code; golden only confirms all-pass external behavior.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.lightxml`
- **Purpose:** LightXML all-pass baseline for `tst_DeleteLater`.
- **Important symbols/config:** Simple pass incidents for each lifecycle function.
- **Dependencies & integration role:** Confirms no unexpected diagnostics are emitted.
- **Risks & study notes:** Any new warning/debug emission would break this strict expected output.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.tap`
- **Purpose:** TAP all-pass baseline for `tst_DeleteLater`.
- **Important symbols/config:** `ok 1..5`, `pass 5 fail 0`.
- **Dependencies & integration role:** Ensures stable TAP pass-path formatting.
- **Risks & study notes:** Mostly smoke test for reporter stability.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.teamcity`
- **Purpose:** TeamCity all-pass baseline for `tst_DeleteLater`.
- **Important symbols/config:** Strict started/finished sequence for each test.
- **Dependencies & integration role:** CI reporting smoke test for pass-only runs.
- **Risks & study notes:** Event duplication/omission would be caught immediately.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.txt`
- **Purpose:** Text all-pass baseline for `tst_DeleteLater`.
- **Important symbols/config:** Totals line `5 passed, 0 failed`.
- **Dependencies & integration role:** Default output sanity check.
- **Risks & study notes:** Minimal, but useful sentinel for accidental logging noise.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater.xml`
- **Purpose:** Full XML all-pass baseline for `tst_DeleteLater`.
- **Important symbols/config:** Pass-only incidents under each named function.
- **Dependencies & integration role:** Validates XML pass-path serializer.
- **Risks & study notes:** Strictly sensitive to added metadata fields/order.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.junitxml`
- **Purpose:** JUnit baseline for `deleteLater` behavior without application object.
- **Important symbols/config:** 5 tests, all pass; names encode “ShouldNotFlush” expectations.
- **Dependencies & integration role:** Complements app-present variant to validate conditional cleanup policy.
- **Risks & study notes:** External report is identical pass shape; semantics depend on internal assertions only.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.lightxml`
- **Purpose:** LightXML all-pass baseline for no-app deleteLater test.
- **Important symbols/config:** Same structure as app variant, different function names.
- **Dependencies & integration role:** Guards reporter consistency across sibling suites.
- **Risks & study notes:** Naming drift between tests and expected file would fail matching.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.tap`
- **Purpose:** TAP all-pass baseline for `tst_DeleteLater_noApp`.
- **Important symbols/config:** `ok` for all 5 lifecycle steps.
- **Dependencies & integration role:** TAP smoke-check for this suite variant.
- **Risks & study notes:** Low complexity; catches accidental status flips.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.teamcity`
- **Purpose:** TeamCity all-pass baseline for no-app variant.
- **Important symbols/config:** Standard suite/test start-finish events with flowId.
- **Dependencies & integration role:** CI formatter parity with other suites.
- **Risks & study notes:** Escape/event formatting regression detector.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.txt`
- **Purpose:** Plain text all-pass baseline for no-app variant.
- **Important symbols/config:** `PASS` lines + totals `5 passed`.
- **Dependencies & integration role:** Console reporter sanity check.
- **Risks & study notes:** Minimal; mostly assures no incidental warnings.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_deleteLater_noApp.xml`
- **Purpose:** Full XML all-pass baseline for no-app variant.
- **Important symbols/config:** Same schema as other XML expected files.
- **Dependencies & integration role:** Confirms XML serializer consistency.
- **Risks & study notes:** Useful for schema/order regression checks.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_differentexec.txt`
- **Purpose:** Expected text transcript for multiple executable/test-suite invocations in one scenario.
- **Important symbols/config:** Repeated full run blocks for `tst_TestA` (twice) and `tst_TestB` (once), all pass.
- **Dependencies & integration role:** Validates orchestrator behavior when chaining executions and aggregating outputs.
- **Risks & study notes:** Boundary detection between runs is important; parsers must not merge totals across suites.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.junitxml`
- **Purpose:** JUnit baseline for event-loop cleanup semantics under pass/fail/skip.
- **Important symbols/config:** `tests=5 failures=1 skipped=1`; fail and skip messages are intentional behavior checks.
- **Dependencies & integration role:** Confirms lifecycle cleanup runs even on fail/skip paths.
- **Risks & study notes:** Correct skip/fail accounting across event-loop teardown is core coverage point.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.lightxml`
- **Purpose:** LightXML baseline for `tst_EventLoop`.
- **Important symbols/config:** One fail incident, one skip incident, remaining pass.
- **Dependencies & integration role:** Verifies incident typing and descriptions for event-loop tests.
- **Risks & study notes:** Any cleanup regression may alter statuses and totals.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.tap`
- **Purpose:** TAP baseline for event-loop scenario.
- **Important symbols/config:** `not ok` for fail with YAML details; skip represented as `ok ... # SKIP`.
- **Dependencies & integration role:** Checks TAP mapping for fail vs skip in lifecycle context.
- **Risks & study notes:** TAP skip-on-ok convention must be preserved for parser compatibility.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.teamcity`
- **Purpose:** TeamCity baseline for event-loop tests.
- **Important symbols/config:** `testFailed` and `testIgnored` events with location payloads.
- **Dependencies & integration role:** CI adapter correctness for mixed statuses.
- **Risks & study notes:** Mis-mapping skip to fail/pass would break CI dashboards.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.txt`
- **Purpose:** Plain text baseline for event-loop suite.
- **Important symbols/config:** Shows `FAIL! fail()` and `SKIP skip()` plus pass cleanup.
- **Dependencies & integration role:** Human-readable regression check for cleanup semantics.
- **Risks & study notes:** Totals `3/1/1` are the key invariant.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_eventloop.xml`
- **Purpose:** Full XML baseline for event-loop suite.
- **Important symbols/config:** Function-scoped pass/fail/skip incidents and descriptions.
- **Dependencies & integration role:** XML serializer parity for mixed outcomes.
- **Risks & study notes:** Comparison is strict on textual message content.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.junitxml`
- **Purpose:** JUnit baseline for unhandled exception in `tst_Exception`.
- **Important symbols/config:** 2 tests, 1 failure with message `Caught unhandled exception`.
- **Dependencies & integration role:** Validates exception-to-failure conversion in runner.
- **Risks & study notes:** Ensures exceptions are reported, not silently terminating.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.lightxml`
- **Purpose:** LightXML expected output for same exception scenario.
- **Important symbols/config:** Failure file points to `qtbase/src/testlib/qtestcase.cpp` (framework-level origin).
- **Dependencies & integration role:** Confirms failure attribution to runtime infrastructure.
- **Risks & study notes:** Internal source-file path changes can require fixture updates.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.tap`
- **Purpose:** TAP baseline for exception handling.
- **Important symbols/config:** `not ok throwException()` with comment/YAML location in `qtestcase.cpp`.
- **Dependencies & integration role:** Ensures TAP reporter encodes exception failures consistently.
- **Risks & study notes:** Critical for CI parsing when crashes become handled failures.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.teamcity`
- **Purpose:** TeamCity baseline for exceptionthrow test.
- **Important symbols/config:** Single `testFailed` with framework location and message.
- **Dependencies & integration role:** CI reporting path for exception failures.
- **Risks & study notes:** Escape correctness and file path stability matter.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.txt`
- **Purpose:** Text reporter baseline for exceptionthrow.
- **Important symbols/config:** `FAIL! ... Caught unhandled exception`, totals `1 passed, 1 failed`.
- **Dependencies & integration role:** User-facing confirmation that exceptions surface as test failure.
- **Risks & study notes:** Prevents regressions to abrupt process exit without summary.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_exceptionthrow.xml`
- **Purpose:** Full XML baseline for exceptionthrow scenario.
- **Important symbols/config:** One pass init + one fail throwException incident.
- **Dependencies & integration role:** XML serializer behavior for framework-originated failure.
- **Risks & study notes:** Depends on stable failure text and source path.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.junitxml`
- **Purpose:** Large JUnit baseline for `QEXPECT_FAIL`/`XPASS` semantics across many modes (abort/continue, data-driven, verify/compare).
- **Important symbols/config:** `tests=44 failures=17 skipped=4`; uses `failure type="xpass"` and `system-out` traces for debug/xfail context.
- **Dependencies & integration role:** Core oracle for nuanced expected-failure accounting and message propagation.
- **Risks & study notes:** High complexity and many edge cases (`xfailTwice`, `xfailWithoutCheck`, skip counting); easy to regress totals and status mapping.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.lightxml`
- **Purpose:** LightXML baseline for full expect-fail matrix.
- **Important symbols/config:** Rich mix of `xfail/xpass/fail/skip/pass` incidents plus `qdebug` messages and row `DataTag`s.
- **Dependencies & integration role:** Validates internal state-machine behavior of expect-fail handling in detailed incident form.
- **Risks & study notes:** Especially sensitive to sequencing (e.g., Continue vs Abort), and whether certain incidents contribute to totals.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.tap`
- **Purpose:** TAP baseline for expect-fail matrix with TODO/SKIP semantics.
- **Important symbols/config:** `not ok ... # TODO` for XFAIL/XPASS paths, YAML `extensions.messages` for debug/xfail payloads.
- **Dependencies & integration role:** Ensures TAP-specific representation of expected failures and XPASS continuation semantics.
- **Risks & study notes:** Nontrivial numbering and repeated test IDs (e.g., duplicate index around `xpassContinueSkip`) are intentional and parser-sensitive.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.teamcity`
- **Purpose:** TeamCity baseline for expect-fail behavior.
- **Important symbols/config:** Heavy use of `testFailed`, `testIgnored`, `testStdOut` to encode xfail/xpass/debug flows.
- **Dependencies & integration role:** Validates CI event mapping for Qt’s expected-failure model.
- **Risks & study notes:** Complex ordering and duplicate `testFinished` for some cases can expose adapter edge bugs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.txt`
- **Purpose:** Plain text canonical log for full expect-fail matrix.
- **Important symbols/config:** Explicit `XFAIL`, `XPASS`, `FAIL!`, `SKIP`, `QDEBUG`; final invariant `23 passed, 17 failed, 4 skipped`.
- **Dependencies & integration role:** Human-verifiable ground truth for status-accounting behavior.
- **Risks & study notes:** Best single file to understand semantic intent of each expect-fail edge case.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_expectfail.xml`
- **Purpose:** Full XML baseline for expect-fail matrix.
- **Important symbols/config:** Encodes all statuses/messages with row tags and debug messages inside XML schema.
- **Dependencies & integration role:** XML serializer oracle for nuanced expected-failure semantics.
- **Risks & study notes:** Large, brittle fixture; any change in runtime wording/order likely requires coordinated updates across all output formats.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.junitxml`
- **Purpose:** JUnit baseline for `tst_ExtendedCompare`, exhaustively validating relation-based compare macros (`EQ/NE/LT/LE/GT/GE`) over many types.
- **Important symbols/config:** `tests=148 failures=74`; row names encode operator + operand relation; messages distinguish “equal/different/less/greater” expectations with rendered values (ints, floats hex, pointers/nullptr, enums, custom types).
- **Dependencies & integration role:** Central oracle for extended comparison diagnostics and type-specific stringification in JUnit output.
- **Risks & study notes:** Very high maintenance surface; tiny formatting/type-printing changes can trigger massive fixture diffs. Focus study on operator semantics matrix and special cases (`nullptr`, registered enums, temporary objects, timeout-based compare).

