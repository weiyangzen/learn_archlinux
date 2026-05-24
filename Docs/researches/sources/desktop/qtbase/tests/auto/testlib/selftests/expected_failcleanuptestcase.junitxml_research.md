# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.junitxml

Source group: `group-016487-1a5041e85f29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.lightxml`
- **Purpose:** Golden LightXML fragment for `tst_ExtendedCompare`; validates QtTest’s extended-comparison diagnostics across many operators and data types.
- **Important symbols/config:** `Environment` with `@INSERT_QT_VERSION_HERE@`; `TestFunction`, `Incident`, `DataTag`, `Description`, and zeroed `Duration`; comparisons cover `EQ/NE/LT/LE/GT/GE` for ints, floats, doubles, pointers, `nullptr`, enums, custom types, temporaries, timeout behavior.
- **Dependencies/integration:** Tied to `tst_extendedcompare.cpp` output shape; consumed by selftest harness that compares reporter output against expected fixture.
- **Risks/study notes:** Extremely brittle to wording/spacing/value formatting (notably float hex forms and `"nullptr"` rendering); many expected failures are intentional (negative testing), so pass/fail count interpretation must be contextual.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.tap`
- **Purpose:** TAP v13 golden output for the same `tst_ExtendedCompare` run.
- **Important symbols/config:** TAP header/footer, numbered `ok/not ok`, YAML blocks with `type` (`QCOMPARE_*`), `wanted/found/expected/actual`, `at/file/line`; totals show `158` tests, `80` pass, `78` fail.
- **Dependencies/integration:** Validates TAP formatter mapping of Qt compare operators and rich failure metadata.
- **Risks/study notes:** Ordering and exact diagnostic field names are contract-critical for TAP consumers; any formatter key rename breaks this fixture.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.teamcity`
- **Purpose:** TeamCity service-message golden log for `tst_ExtendedCompare`.
- **Important symbols/config:** `##teamcity[testSuiteStarted/testStarted/testFailed/testFinished/testSuiteFinished]`, escaped payloads (`|n`, `|[`, `|]`, `|'`), `flowId='tst_ExtendedCompare'`.
- **Dependencies/integration:** Verifies TeamCity backend formatter and escaping rules from QtTest events.
- **Risks/study notes:** TeamCity escaping is fragile; single-character escaping regressions are common break points.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.txt`
- **Purpose:** Human-readable text reporter baseline for `tst_ExtendedCompare`.
- **Important symbols/config:** Classic QtTest banner/footer, `PASS/FAIL!`, `Loc: [...]`, totals (`80 passed, 78 failed`).
- **Dependencies/integration:** Checks default/plain-text formatter behavior and wording stability.
- **Risks/study notes:** Whitespace alignment (especially multi-line computed/baseline blocks) is part of expected output and can fail strict compares.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_extendedcompare.xml`
- **Purpose:** Full XML golden output (with `<TestCase>`) for extended comparisons.
- **Important symbols/config:** XML declaration, `TestCase name="tst_ExtendedCompare"`, `Environment` placeholders, per-function `Incident`/`DataTag`/`Description`.
- **Dependencies/integration:** Validates XML reporter schema-level stability for downstream parsing.
- **Risks/study notes:** Duplicates LightXML semantics but adds root wrapper; mismatch between `.xml` and `.lightxml` usually indicates serializer-layer drift.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.junitxml`
- **Purpose:** JUnit XML expected output for test where failure occurs during cleanup of a test function.
- **Important symbols/config:** `<testsuite name="tst_FailCleanup" tests="3" failures="1" errors="0">`; failure attached to `<testcase name="aTestFunction">`; placeholders `@TEST_START_TIME@`, `@HOSTNAME@`, `@TEST_DURATION@`, `@INSERT_QT_VERSION_HERE@`.
- **Dependencies/integration:** Verifies JUnit exporter’s mapping of Qt failure semantics into `<failure>` rather than `<error>`.
- **Risks/study notes:** Distinguishing failing body cleanup vs lifecycle cleanupTestCase is key; this fixture encodes the first case.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.lightxml`
- **Purpose:** LightXML baseline for `tst_FailCleanup`.
- **Important symbols/config:** Failure `Incident` under `aTestFunction` with description `Fail inside cleanup`; other functions pass.
- **Dependencies/integration:** Validates per-function incident placement in LightXML.
- **Risks/study notes:** Minimal fixture useful for pinpointing event attribution bugs.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.tap`
- **Purpose:** TAP baseline for `tst_FailCleanup`.
- **Important symbols/config:** `not ok 2 - aTestFunction()` with YAML `type: QVERIFY` and failure payload.
- **Dependencies/integration:** Confirms TAP formatter emits cleanup failure as normal failed test item.
- **Risks/study notes:** Message text (`Fail inside cleanup`) is asserted literally.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.teamcity`
- **Purpose:** TeamCity baseline for cleanup failure in test function.
- **Important symbols/config:** `testFailed` on `aTestFunction()` with escaped `|'false|' returned FALSE`.
- **Dependencies/integration:** Checks TeamCity message escaping and location embedding.
- **Risks/study notes:** Quote escaping is the fragile part here.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.txt`
- **Purpose:** Plain-text expected output for `tst_FailCleanup`.
- **Important symbols/config:** One `FAIL!` at `aTestFunction`, totals `2 passed, 1 failed`.
- **Dependencies/integration:** Verifies terminal reporter summary accounting.
- **Risks/study notes:** Good fixture for regression in totals calculation.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanup.xml`
- **Purpose:** Full XML baseline for `tst_FailCleanup`.
- **Important symbols/config:** Root `<TestCase>`, fail incident in `aTestFunction`, pass incidents elsewhere.
- **Dependencies/integration:** XML serializer parity check against `.lightxml`.
- **Risks/study notes:** Any mismatch with LightXML often indicates root/document-level handling issues.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.junitxml`
- **Purpose:** JUnit baseline where failure occurs in `cleanupTestCase`.
- **Important symbols/config:** `<failure>` is attached to testcase `cleanupTestCase`, not `aTestFunction`.
- **Dependencies/integration:** Validates lifecycle hook failure attribution in JUnit export.
- **Risks/study notes:** Easy to regress into misattribution to previous test; this file guards that.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.lightxml`
- **Purpose:** LightXML expected for cleanup-testcase failure scenario.
- **Important symbols/config:** Fail `Incident` only under `cleanupTestCase`; message `Fail inside cleanupTestCase`.
- **Dependencies/integration:** Ensures lifecycle finalizer failures are represented as function-level incidents.
- **Risks/study notes:** Distinct from `failcleanup`; compare both to verify event routing correctness.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.tap`
- **Purpose:** TAP expected output for failing `cleanupTestCase`.
- **Important symbols/config:** `not ok 3 - cleanupTestCase()` with `type: QVERIFY`.
- **Dependencies/integration:** TAP final test entry must reflect cleanupTestCase failure.
- **Risks/study notes:** End-of-suite failure position (last index) is contract-sensitive for some parsers.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.teamcity`
- **Purpose:** TeamCity baseline for cleanupTestCase failure.
- **Important symbols/config:** `testFailed` emitted for `cleanupTestCase()`.
- **Dependencies/integration:** Verifies lifecycle hook mapping to TeamCity test node.
- **Risks/study notes:** Escaping of quoted `'false'` remains key risk.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.txt`
- **Purpose:** Text reporter expected for cleanupTestCase failure.
- **Important symbols/config:** `FAIL!` on `cleanupTestCase`, totals `2 passed, 1 failed`.
- **Dependencies/integration:** Confirms cleanup hook appears as test function in textual output.
- **Risks/study notes:** Useful for confirming chronological print order at suite end.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failcleanuptestcase.xml`
- **Purpose:** XML expected output for failing `cleanupTestCase`.
- **Important symbols/config:** `<Incident type="fail"...>` under `TestFunction name="cleanupTestCase"`.
- **Dependencies/integration:** Serializer check for lifecycle hook semantics.
- **Risks/study notes:** Guards against dropping cleanup failures from XML export.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.junitxml`
- **Purpose:** JUnit baseline for fatal data-type mismatch in test data retrieval.
- **Important symbols/config:** `<errors="1">`; testcase `value` has `<error type="qfatal"...>` plus `<system-out>` with debug detail.
- **Dependencies/integration:** Validates conversion of fatal QtTest messages into JUnit error channel.
- **Risks/study notes:** Distinguishes assertion failure vs fatal error path; important for CI dashboards.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.lightxml`
- **Purpose:** LightXML expected for data-type fatal path.
- **Important symbols/config:** `Message type="qdebug"` then `Message type="qfatal"` followed by fail `Incident` at `qtbase/src/testlib/qtestdata.cpp`.
- **Dependencies/integration:** Ensures message stream and incident are both preserved.
- **Risks/study notes:** Message ordering (debug before fatal) is meaningful and tested.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.tap`
- **Purpose:** TAP expected output for fatal data-type mismatch.
- **Important symbols/config:** `not ok 2 - value()` with TAP extensions `messages` list (debug + fatal severities).
- **Dependencies/integration:** Validates TAP extension schema for out-of-band messages.
- **Risks/study notes:** If extension keys/severity names change, parsers and fixture both break.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.teamcity`
- **Purpose:** TeamCity baseline for fatal data-type mismatch.
- **Important symbols/config:** `testFailed` + `testStdOut` carrying both QDEBUG and QFATAL lines with escaping.
- **Dependencies/integration:** Checks that stdout/stderr-like diagnostics are mapped into TeamCity `testStdOut`.
- **Risks/study notes:** Multi-line escape handling (`|n`) and quote escaping are critical.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.txt`
- **Purpose:** Text expected output for fatal data-type mismatch case.
- **Important symbols/config:** `QDEBUG`, `QFATAL`, then `FAIL! ... Received a fatal error.`
- **Dependencies/integration:** Verifies message severity prefixes and fatal summary wording.
- **Risks/study notes:** Confirms fatal path still emits totals and suite footer.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_faildatatype.xml`
- **Purpose:** Full XML expected for faildatatype scenario.
- **Important symbols/config:** Same structure as LightXML with root wrapper and message nodes.
- **Dependencies/integration:** XML parser-facing contract for fatal+message combination.
- **Risks/study notes:** Good reference for consumers needing both structured failure and textual diagnostics.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.junitxml`
- **Purpose:** JUnit baseline for `QFETCH` type mismatch.
- **Important symbols/config:** `tests="2"`, `errors="1"`; testcase `fetch(bool)` contains `<error type="qfatal"...>`.
- **Dependencies/integration:** Ensures type mismatch is treated as error (fatal), not assertion failure.
- **Risks/study notes:** Data tag (`bool`) appears in other formats; JUnit keeps only function signature + message.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.lightxml`
- **Purpose:** LightXML expected for fetch-type mismatch.
- **Important symbols/config:** `Message type="qfatal"` and failing `Incident` both carry `DataTag` `bool`.
- **Dependencies/integration:** Verifies data-driven context propagation into messages and incidents.
- **Risks/study notes:** Missing datatag propagation would reduce diagnosability and fail this fixture.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.tap`
- **Purpose:** TAP baseline for fetch-type fatal.
- **Important symbols/config:** `not ok 2 - fetch(bool)` with extension message `Requested type 'QString' does not match available type 'bool'.`
- **Dependencies/integration:** TAP formatter must include fatal message under extensions.
- **Risks/study notes:** No `at/file/line` block here, so consumers rely on extension text.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.teamcity`
- **Purpose:** TeamCity expected for fetch-type fatal.
- **Important symbols/config:** `testFailed` generic failure + `testStdOut` with `QFATAL` message and escaped quotes.
- **Dependencies/integration:** Confirms separation between failure event and verbose fatal payload.
- **Risks/study notes:** Escaping and punctuation in fatal message are strict-compare sensitive.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.txt`
- **Purpose:** Text expected output for fetch-type mismatch.
- **Important symbols/config:** `QFATAL` line then `FAIL! ... Received a fatal error.`
- **Dependencies/integration:** Verifies textual fatal rendering for data-driven test rows.
- **Risks/study notes:** Compact fixture; good quick check for fatal-path regressions.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failfetchtype.xml`
- **Purpose:** Full XML baseline for fetch-type mismatch.
- **Important symbols/config:** Fatal `Message` + failing `Incident` with `DataTag` `bool`.
- **Dependencies/integration:** Mirrors LightXML with root wrapper for XML consumers.
- **Risks/study notes:** Confirms fatal-without-file-location is represented with empty `file`/`line`.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.junitxml`
- **Purpose:** JUnit baseline when `initTestCase` fails.
- **Important symbols/config:** `tests="2"`, `failures="1"`; failure is on `initTestCase`; `cleanupTestCase` still listed.
- **Dependencies/integration:** Validates lifecycle behavior: init failure still runs/records cleanup testcase entry.
- **Risks/study notes:** Important edge-case for CI stats where setup failure should not erase cleanup record.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.lightxml`
- **Purpose:** LightXML expected for failing init hook.
- **Important symbols/config:** Fail `Incident` at `tst_failinit.cpp` in `initTestCase`, pass in `cleanupTestCase`.
- **Dependencies/integration:** Ensures correct hook attribution and continued cleanup logging.
- **Risks/study notes:** Confirms no regular test functions are present after init failure.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.tap`
- **Purpose:** TAP expected output for init failure.
- **Important symbols/config:** `not ok 1 - initTestCase()` with `type: QVERIFY`; `ok 2 - cleanupTestCase()`.
- **Dependencies/integration:** Verifies TAP numbering/order in early-failure lifecycle case.
- **Risks/study notes:** Some runners mishandle setup failure as suite abort; this fixture asserts continued reporting.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.teamcity`
- **Purpose:** TeamCity baseline for init failure case.
- **Important symbols/config:** `testFailed` for `initTestCase()` followed by normal start/finish for `cleanupTestCase()`.
- **Dependencies/integration:** Checks suite flow continuity after initial failure.
- **Risks/study notes:** Flow event ordering is the key invariant.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.txt`
- **Purpose:** Text expected output for failinit.
- **Important symbols/config:** `FAIL!` in init, `PASS` in cleanup, totals `1 passed, 1 failed`.
- **Dependencies/integration:** Validates lifecycle text rendering when setup fails.
- **Risks/study notes:** Useful sanity check for early-fail suite summaries.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinit.xml`
- **Purpose:** Full XML baseline for failinit.
- **Important symbols/config:** Fail `Incident` in `initTestCase`; pass incident in `cleanupTestCase`.
- **Dependencies/integration:** XML contract for hook failures.
- **Risks/study notes:** Confirms serializer includes cleanup phase despite init failure.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.junitxml`
- **Purpose:** JUnit baseline when `initTestCase` fails before any test data/function execution.
- **Important symbols/config:** `tests="1"` with single failed testcase `initTestCase`.
- **Dependencies/integration:** Verifies suite truncation behavior under init-data failure scenario.
- **Risks/study notes:** Absence of cleanup testcase is intentional and semantically important here.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.lightxml`
- **Purpose:** LightXML expected for failinitdata.
- **Important symbols/config:** Only one `TestFunction` (`initTestCase`) with fail incident.
- **Dependencies/integration:** Confirms minimal output when suite aborts immediately.
- **Risks/study notes:** Good fixture for detecting accidental extra lifecycle events.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.tap`
- **Purpose:** TAP baseline for failinitdata.
- **Important symbols/config:** Single `not ok 1 - initTestCase()`, totals show `tests 1`.
- **Dependencies/integration:** Validates TAP footer counts in truncated suite.
- **Risks/study notes:** Off-by-one test counts are common regressions this catches.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.teamcity`
- **Purpose:** TeamCity expected for immediate init failure.
- **Important symbols/config:** Only one testStarted/testFailed/testFinished triplet before suite finish.
- **Dependencies/integration:** Confirms no phantom test events after hard init failure.
- **Risks/study notes:** Flow completeness with minimal events is the check.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.txt`
- **Purpose:** Text expected output for failinitdata.
- **Important symbols/config:** One `FAIL!` entry and totals `0 passed, 1 failed`.
- **Dependencies/integration:** Verifies text reporter under immediate-abort case.
- **Risks/study notes:** Ensures suite footer still emitted despite single-event run.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_failinitdata.xml`
- **Purpose:** Full XML baseline for failinitdata.
- **Important symbols/config:** Root `TestCase` with only failed `initTestCase`.
- **Dependencies/integration:** XML truncation semantics check.
- **Risks/study notes:** Absence of cleanup node is intentional; do not “normalize” it away.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.junitxml`
- **Purpose:** JUnit baseline for requesting nonexistent testdata key via `QFETCH`.
- **Important symbols/config:** testcase `fetchBogus(foo)` has `<error type="qfatal"...>` with message about missing `bubu`.
- **Dependencies/integration:** Verifies fatal data-access errors map to JUnit `<error>`.
- **Risks/study notes:** Message text includes guidance (`check your _data function`) and is assertion-sensitive.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.lightxml`
- **Purpose:** LightXML expected for bogus fetch key scenario.
- **Important symbols/config:** `Message type="qfatal"` and fail `Incident`, both with `DataTag` `foo`.
- **Dependencies/integration:** Confirms datatag retention on fatal fetch failures.
- **Risks/study notes:** Empty `file`/`line` in incident indicates generic fatal path rather than explicit assertion location.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.tap`
- **Purpose:** TAP baseline for fetchbogus.
- **Important symbols/config:** `not ok 2 - fetchBogus(foo)` plus extensions message with QFETCH fatal text.
- **Dependencies/integration:** Validates TAP fatal-extension output for data fetch errors.
- **Risks/study notes:** Output omits source location, so extension payload is the primary diagnostic.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.teamcity`
- **Purpose:** TeamCity baseline for fetchbogus.
- **Important symbols/config:** `testFailed` + `testStdOut` containing escaped QFATAL line with `'bubu'`.
- **Dependencies/integration:** Tests TeamCity stdOut message path for data lookup fatal errors.
- **Risks/study notes:** Quote escaping around `'bubu'` and `_data` guidance text are brittle points.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.txt`
- **Purpose:** Text baseline for fetchbogus fatal.
- **Important symbols/config:** `QFATAL` line with missing testdata message, then `FAIL! Received a fatal error.`
- **Dependencies/integration:** Confirms plain-text fatal rendering for fetch-key errors.
- **Risks/study notes:** Serves as quick regression probe for QFETCH diagnostics.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_fetchbogus.xml`
- **Purpose:** Full XML baseline for fetchbogus.
- **Important symbols/config:** Fatal `Message` + fail `Incident` with `DataTag` `foo`.
- **Dependencies/integration:** XML contract for missing-data fatal behavior.
- **Risks/study notes:** Mirrors lightxml; differences would indicate serializer envelope issues.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.junitxml`
- **Purpose:** JUnit baseline for `FindTestData` where a warning is emitted but tests pass.
- **Important symbols/config:** `tests="3"`, `failures="0"`, `errors="0"`; warning text appears in `<system-err>` under testcase `paths`.
- **Dependencies/integration:** Verifies non-fatal warnings are preserved without marking failure.
- **Risks/study notes:** Distinguishing warn-only from fail/error behavior is central.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.lightxml`
- **Purpose:** LightXML expected for warn-only findtestdata scenario.
- **Important symbols/config:** `Message type="warn"` in `paths`, followed by pass `Incident`.
- **Dependencies/integration:** Confirms warnings can coexist with passing incidents.
- **Risks/study notes:** Location is populated (`findtestdata.cpp`), useful for testing warning origin reporting.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.tap`
- **Purpose:** TAP baseline for findtestdata warning case.
- **Important symbols/config:** All tests `ok`; warning shown as TAP comment `# warn: ...` beneath `paths()`.
- **Dependencies/integration:** Verifies warning-channel mapping to TAP comments without test failure.
- **Risks/study notes:** Comment formatting (`# warn:`) is parser-visible for some tools.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.teamcity`
- **Purpose:** TeamCity baseline for warning-only findtestdata run.
- **Important symbols/config:** `testStdOut` contains `WARNING [Loc: ...]: ...`; no `testFailed` events.
- **Dependencies/integration:** Ensures warnings are logged as stdout messages while test status remains pass.
- **Risks/study notes:** Misclassification of warning as failure would be caught here.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.txt`
- **Purpose:** Text baseline for warning-only suite.
- **Important symbols/config:** `WARNING:` line during `paths()`, but all functions `PASS`, totals `3 passed, 0 failed`.
- **Dependencies/integration:** Verifies warning prefix and non-failing summary semantics.
- **Risks/study notes:** Good fixture to ensure warn emission does not alter pass/fail accounting.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_findtestdata.xml`
- **Purpose:** Full XML baseline for findtestdata.
- **Important symbols/config:** Warning `Message` within `paths` plus passing `Incident`; standard environment placeholders.
- **Dependencies/integration:** XML representation check for warn-only diagnostics.
- **Risks/study notes:** Confirms schema can represent informational diagnostics independent of incidents.

