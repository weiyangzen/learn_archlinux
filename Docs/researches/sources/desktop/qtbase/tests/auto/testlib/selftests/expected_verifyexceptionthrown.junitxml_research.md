# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.junitxml

Source group: `group-016493-99570c0d3092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.teamcity`
- **Purpose:** Golden TeamCity service-message output for `tst_ThreeWayCompare`, used to verify QtTest’s TeamCity logger behavior.
- **Important symbols/config:** `##teamcity[...]`, `flowId`, `testFailed`, escaped payloads (`|n`, `|[`), comparison datatags embedded in test names.
- **Dependencies/integration/risk/study:** Depends on `tst_threewaycompare.cpp` failure text stability and TeamCity escaping rules; integrated via selftest output-diff checks; high churn risk if formatter/wording changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.txt`
- **Purpose:** Canonical plain-text output for the same suite.
- **Important symbols/config:** `PASS/FAIL`, `Loc: [...]`, totals line (`18 passed, 34 failed`), textual rendering of C++20 orderings.
- **Dependencies/integration/risk/study:** Validates human-readable logger path; sensitive to message wording and location formatting; useful baseline for debugging diagnostic clarity regressions.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.xml`
- **Purpose:** Canonical Qt XML logger output for `tst_ThreeWayCompare`.
- **Important symbols/config:** `<TestCase>`, `<TestFunction>`, `<Incident type="fail|pass">`, `<DataTag>`, CDATA `<Description>`, version placeholders.
- **Dependencies/integration/risk/study:** Drives parser/consumer compatibility checks; fragile to XML schema/field order changes; confirms datatag-to-incident mapping across many failing subcases.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.junitxml`
- **Purpose:** Golden JUnit XML for throw-on-fail/skip behavior.
- **Important symbols/config:** `<testsuite failures="2" skipped="2">`, `<failure>`, `<skipped>`, `@TEST_START_TIME@`, `@TEST_DURATION@`.
- **Dependencies/integration/risk/study:** Validates CI/JUnit adapter semantics for fail vs skip, including concurrent cases; brittle to attribute naming/time serialization.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.lightxml`
- **Purpose:** Golden “lightxml” stream for the same suite.
- **Important symbols/config:** `<Incident type="fail|skip|pass">`, escaped hyphen path (`qtbase&#x002D;submit`), CDATA descriptions.
- **Dependencies/integration/risk/study:** Confirms lightweight XML formatter and path canonicalization; risk if entity-escaping or file prefix rules change.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.tap`
- **Purpose:** TAP v13 expected output for throw-on-fail/skip.
- **Important symbols/config:** `ok/not ok`, YAML blocks (`type`, `message`, `file`, `line`), `# SKIP ...`.
- **Dependencies/integration/risk/study:** Ensures TAP diagnostics and skip encoding remain stable; important for TAP consumers that parse YAML detail blocks.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.teamcity`
- **Purpose:** TeamCity expected stream for throw-on-fail/skip.
- **Important symbols/config:** `testFailed`, `testIgnored`, `flowId`, escaped multiline details.
- **Dependencies/integration/risk/study:** Validates skip mapping to TeamCity “ignored”; escaping regressions are common risk.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.txt`
- **Purpose:** Plain-text baseline for throw-on-fail/skip suite.
- **Important symbols/config:** `FAIL!/SKIP/PASS`, location lines, totals (`2 passed, 2 failed, 2 skipped`).
- **Dependencies/integration/risk/study:** Confirms user-facing CLI diagnostics; low schema complexity, high wording sensitivity.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_throwonfailandskip.xml`
- **Purpose:** Full Qt XML baseline for throw-on-fail/skip.
- **Important symbols/config:** `<Incident type="skip">` and `<Description>` payloads for both direct and concurrent cases.
- **Dependencies/integration/risk/study:** Confirms XML skip/fail classification correctness; risk if concurrent reporting order changes.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.junitxml`
- **Purpose:** JUnit baseline for tuple pretty-printer diagnostics.
- **Important symbols/config:** failure CDATA shows `std::tuple(...)` rendering differences.
- **Dependencies/integration/risk/study:** Verifies tuple formatter output quality across CI format; fragile to pretty-printer formatting tweaks.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.lightxml`
- **Purpose:** lightxml baseline for tuple diagnostics.
- **Important symbols/config:** `<Incident type="fail">` with tuple descriptions.
- **Dependencies/integration/risk/study:** Confirms compact XML keeps rich diagnostic text; risk around quote/character escaping.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.tap`
- **Purpose:** TAP baseline for tuple diagnostics failures.
- **Important symbols/config:** YAML includes `wanted/found/expected/actual` tuple strings and source references.
- **Dependencies/integration/risk/study:** Ensures TAP preserves structured compare context; parser compatibility relies on stable keys.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.teamcity`
- **Purpose:** TeamCity baseline for tuple diagnostics.
- **Important symbols/config:** escaped single-quote content (`|'Y|'`) inside `details`.
- **Dependencies/integration/risk/study:** High escape-syntax risk; good test for TeamCity encoding correctness.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.txt`
- **Purpose:** Plain-text tuple diagnostics expectation.
- **Important symbols/config:** two targeted failures (`testSimpleTuple`, `testTuple`) and totals.
- **Dependencies/integration/risk/study:** Baseline for readable pretty-print fidelity; detects regression in diagnostic formatter.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_tuplediagnostics.xml`
- **Purpose:** Full XML tuple diagnostics baseline.
- **Important symbols/config:** CDATA descriptions carrying tuple text exactly.
- **Dependencies/integration/risk/study:** Guards XML formatter against truncation/escaping bugs in templated type output.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.junitxml`
- **Purpose:** JUnit baseline for `tst_Counting` verbose mode 1 (status-focused).
- **Important symbols/config:** 32 testcase rows, failures/skips counts, some `<system-out>` on cleanup-related cases.
- **Dependencies/integration/risk/study:** Verifies row/datatag expansion and lifecycle failure propagation; risk from ordering and per-row naming changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.lightxml`
- **Purpose:** lightxml verbose1 baseline.
- **Important symbols/config:** `<DataTag>` rows, mixed pass/fail/skip incidents, `qdebug` messages in cleanup cases.
- **Dependencies/integration/risk/study:** Exercises detailed incident sequencing; sensitive to emission order between messages and incidents.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.tap`
- **Purpose:** TAP verbose1 baseline.
- **Important symbols/config:** repeated `not ok` across rowed cases, YAML diagnostics, debug-message extensions for cleanup/skip cleanup paths.
- **Dependencies/integration/risk/study:** Confirms TAP behavior for mixed outcomes and extension blocks; risk if multi-failure handling changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.teamcity`
- **Purpose:** TeamCity verbose1 baseline.
- **Important symbols/config:** `testIgnored`, `testFailed`, `testStdOut`, per-row test names, repeated finished events.
- **Dependencies/integration/risk/study:** Good coverage for TeamCity event lifecycles and mixed statuses; escape/order regressions are primary risk.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.txt`
- **Purpose:** Plain-text verbose1 baseline with `INFO entering` lines.
- **Important symbols/config:** lifecycle info lines, pass/fail/skip matrix, totals (`16 passed, 8 failed, 8 skipped`).
- **Dependencies/integration/risk/study:** Confirms verbosity level semantics without per-assert info; risk if info banner wording changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose1.xml`
- **Purpose:** Full XML verbose1 baseline.
- **Important symbols/config:** incidents plus occasional `<Message type="qdebug">` for cleanup-triggered outputs.
- **Dependencies/integration/risk/study:** Ensures XML structure captures lifecycle and row-level outcomes; order sensitivity remains high.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.junitxml`
- **Purpose:** JUnit baseline for verbose mode 2 (includes assertion trace info).
- **Important symbols/config:** many `<system-out>` entries like `QVERIFY(...)`, `QCOMPARE(...)`.
- **Dependencies/integration/risk/study:** Validates transfer of verbose assertion trace into JUnit system-out; risk from formatting or duplication changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.lightxml`
- **Purpose:** lightxml verbose2 baseline.
- **Important symbols/config:** many `<Message type="info">` before incidents, with datatags per row.
- **Dependencies/integration/risk/study:** Tests fine-grained event ordering (info message precedes fail/pass); order drift is a frequent failure cause.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.tap`
- **Purpose:** TAP verbose2 baseline.
- **Important symbols/config:** `# inform:` lines interleaved with test results, plus normal YAML fail blocks.
- **Dependencies/integration/risk/study:** Ensures TAP serializer maps verbose info to TAP comments and keeps YAML integrity.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.teamcity`
- **Purpose:** TeamCity verbose2 baseline.
- **Important symbols/config:** heavy use of `testStdOut` for INFO/QDEBUG streams per row.
- **Dependencies/integration/risk/study:** Validates stdout attachment to the correct test nodes; risk in batching/flush behavior.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.txt`
- **Purpose:** Plain-text verbose2 baseline with per-assert info lines and locations.
- **Important symbols/config:** `INFO ... QVERIFY/QCOMPARE`, then result lines, totals unchanged from verbose1.
- **Dependencies/integration/risk/study:** Checks highest-detail CLI format contract; sensitive to exact assertion rendering.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verbose2.xml`
- **Purpose:** Full XML verbose2 baseline.
- **Important symbols/config:** info `<Message>` objects plus incidents; row datatags throughout.
- **Dependencies/integration/risk/study:** Confirms verbose message inclusion in XML schema path; ordering and tag consistency are key risks.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.junitxml`
- **Purpose:** JUnit baseline for exception-verification macro behavior.
- **Important symbols/config:** 13 tests, 7 failures with explicit mismatch texts (type mismatch, no exception, wrong exception).
- **Dependencies/integration/risk/study:** Validates exception-type matching diagnostics exported to JUnit; risk if exception demangling/message text changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.lightxml`
- **Purpose:** lightxml baseline for same suite.
- **Important symbols/config:** fail incidents with detailed expected/caught exception text.
- **Dependencies/integration/risk/study:** Ensures lightweight XML carries exception semantics precisely for parser consumers.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.tap`
- **Purpose:** TAP baseline for exception-thrown verification.
- **Important symbols/config:** fail comments in YAML-like block lines (`# Expected an exception...`) plus source file metadata.
- **Dependencies/integration/risk/study:** Confirms TAP failure narrative quality for exception cases; sensitive to punctuation/wording.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.teamcity`
- **Purpose:** TeamCity baseline for exception verification.
- **Important symbols/config:** `testFailed` details include caught type/message; escaped apostrophe in “doesn|'t”.
- **Dependencies/integration/risk/study:** Escape handling and exception text fidelity are main integration risks.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.txt`
- **Purpose:** Plain-text baseline for exception verification diagnostics.
- **Important symbols/config:** straight `FAIL!` lines for each negative case and totals (`6 passed, 7 failed`).
- **Dependencies/integration/risk/study:** Canonical human-readable contract for exception macro behavior.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_verifyexceptionthrown.xml`
- **Purpose:** Full XML baseline for exception verification.
- **Important symbols/config:** per-test `<Incident type="fail">` descriptions with full mismatch text.
- **Dependencies/integration/risk/study:** Used by XML-comparison selftests to detect schema or wording regressions.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.junitxml`
- **Purpose:** JUnit baseline for warning-capture/fail-on-warning semantics.
- **Important symbols/config:** mix of `<failure>`, `<skipped>`, `<system-out>`, `<system-err>`; many message payloads.
- **Dependencies/integration/risk/study:** Complex logger mapping test (qdebug/qinfo/qwarn channels, missing warning expectations); high fragility to ordering and stream routing changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.lightxml`
- **Purpose:** lightxml baseline for warnings suite.
- **Important symbols/config:** extensive `<Message type="qwarn|qdebug|qinfo|info">`, repeated fail incidents within one function.
- **Dependencies/integration/risk/study:** Exercises multi-incident single-test behavior and warning-triggered failures; major risk area for sequence stability.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.tap`
- **Purpose:** TAP baseline for warnings suite.
- **Important symbols/config:** repeated `not ok` entries for same test index (multiple failures in one function), comment streams (`# debug/info/warning`), extensions/messages blocks.
- **Dependencies/integration/risk/study:** Critical for ensuring TAP emitter supports multi-failure emission semantics correctly.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.teamcity`
- **Purpose:** TeamCity baseline for warnings suite.
- **Important symbols/config:** multiple `testFailed` and `testStdOut` events for one test function, `testIgnored` on skip-after-fail path.
- **Dependencies/integration/risk/study:** Validates non-trivial event lifecycle in TeamCity protocol; risk of malformed event ordering.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.txt`
- **Purpose:** Plain-text baseline for warnings behavior.
- **Important symbols/config:** interleaved `QWARN/QDEBUG/QINFO`, multiple `FAIL!` in one test function, one skip after fail.
- **Dependencies/integration/risk/study:** Strong end-user diagnostic regression detector; fragile to logger verbosity and channel-prefix changes.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_warnings.xml`
- **Purpose:** Full XML baseline for warnings suite.
- **Important symbols/config:** rich message stream + multiple incidents + datatagged rows.
- **Dependencies/integration/risk/study:** Schema stress case for consumers; ordering and multiplicity assumptions are key compatibility risks.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.junitxml`
- **Purpose:** JUnit baseline for watchdog timeout behavior.
- **Important symbols/config:** `<error type="qfatal" message="Test function timed out">`.
- **Dependencies/integration/risk/study:** Distinguishes timeout as error in JUnit; sensitive to whether timeout is mapped as `error` vs `failure`.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.lightxml`
- **Purpose:** lightxml watchdog baseline.
- **Important symbols/config:** `<Message type="qfatal">` plus fail incident “Received a fatal error.”
- **Dependencies/integration/risk/study:** Confirms fatal message propagation and fail classification in lightxml.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.tap`
- **Purpose:** TAP watchdog baseline.
- **Important symbols/config:** single failed test with fatal message in `extensions.messages`.
- **Dependencies/integration/risk/study:** Validates fatal-to-TAP translation path and metadata placement.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.teamcity`
- **Purpose:** TeamCity watchdog baseline.
- **Important symbols/config:** `testFailed` + `testStdOut` (`QFATAL: Test function timed out`).
- **Dependencies/integration/risk/study:** Ensures fatal timeout is surfaced both as failure and output text.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.txt`
- **Purpose:** Plain-text watchdog baseline.
- **Important symbols/config:** `QFATAL` line then `FAIL! ... Received a fatal error.`
- **Dependencies/integration/risk/study:** Simple high-signal regression check for timeout/fatal reporting.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_watchdog.xml`
- **Purpose:** Full XML watchdog baseline.
- **Important symbols/config:** fatal `<Message>` plus fail `<Incident>`.
- **Dependencies/integration/risk/study:** Confirms XML logger records both event and outcome for fatal timeout.

---

### `sources/desktop/qtbase/tests/auto/testlib/selftests/generate_expected_output.py`
- **Purpose:** Regenerates all `expected_*` selftest artifacts by running subtest binaries and canonicalizing volatile output.
- **Important symbols/config:** `DEFAULT_FORMATS`, `TESTS`, `Cleaner` regex pipeline, `baseEnv()/testEnv()` (notably `QTEST_FUNCTION_TIMEOUT=100` for `watchdog`), `shouldIgnoreTest()`, placeholders (`@TEST_START_TIME@`, `@TEST_DURATION@`, `@HOSTNAME@`, `@INSERT_QT_VERSION_HERE@`).
- **Dependencies:** Python stdlib (`argparse`, `os`, `subprocess`, `re`, `sys`), presence of subtest executables, `.cmake.conf` for Qt version, optional `valgrind`.
- **Integration role:** Primary source-of-truth generator for all golden outputs consumed by `tst_selftests.cpp` diff checks.
- **Risks:** Regex canonicalization is brittle (path formats, escapes, schema drift); platform assumptions (non-Windows), mutable list bug risk (`tests.remove` on shared `TESTS`), environment mismatch can create non-reproducible snapshots.
- **Study notes:** Best read as three layers: discovery (`Scanner`), normalization (`Cleaner`), execution (`generateTestData/main`); when output diffs occur, first check `Cleaner` patterns and `shouldIgnoreTest` filters before suspecting logger regressions.

