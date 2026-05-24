# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.lightxml

Source group: `group-016492-31290da9a4d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.lightxml`
- Purpose/integration: canonical LightXML expectation for `tst_Signaldumper`; validates QtTest’s signal dumper behavior across direct/queued connections, old syntax, forwarding, nested emits, and typed arguments.
- Key symbols/deps/risks/study: `Environment`, `TestFunction`, `Incident`, `Message`, `DataTag`, `_POINTER_`, `@INSERT_QT_VERSION_HERE@`; depends on QtTest LightXML serializer and stable message ordering; brittle to emitter naming (`QEventDispatcherPlatform`) and formatting changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.tap`
- Purpose/integration: TAP v13 golden output for the same signal-dumper scenarios; checks per-case numbering, `inform` lines, and pass accounting.
- Key symbols/deps/risks/study: `ok N - ...`, `# inform:`; depends on TAP backend line order and masking conventions; risk is order drift between queued/direct dispatch or reporter formatting updates.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.teamcity`
- Purpose/integration: TeamCity service-message expectation for signal dumper selftest.
- Key symbols/deps/risks/study: `##teamcity[testStarted|testStdOut|testFinished]`, `flowId`, escaped `|n`; depends on TeamCity formatter escaping and stdout collation; fragile to whitespace/indent normalization of slot/signal lines.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.txt`
- Purpose/integration: plain text reporter golden output for `tst_Signaldumper`.
- Key symbols/deps/risks/study: `INFO/PASS/Totals`, function-qualified lines; depends on default QtTest text logger; risk is strict ordering sensitivity and platform-specific signal source naming.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.xml`
- Purpose/integration: full XML reporter equivalent of the LightXML signal-dumper expectations.
- Key symbols/deps/risks/study: `<TestCase>`, `<Environment>`, `<Incident>`, `<Message>` CDATA; depends on XML backend schema stability; drift risk if incident/message grouping changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_silent.txt`
- Purpose/integration: validates “silent” mode still reports non-pass outcomes (`SKIP`, `FAIL!`, `XPASS`) and totals.
- Key symbols/deps/risks/study: `Loc:` frames into `silent/tst_silent.cpp`; depends on silent-mode filtering policy; risk: accidental suppression of required diagnostics.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_silent_fatal.txt`
- Purpose/integration: confirms fatal messages remain visible in silent output and produce failure accounting.
- Key symbols/deps/risks/study: `QFATAL`, `Received a fatal error.`; depends on fatal handler/reporting path; risk: regressions that hide fatal context under silent mode.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.junitxml`
- Purpose/integration: JUnit expectation for single skipped testcase in `tst_SingleSkip`.
- Key symbols/deps/risks/study: placeholders `@TEST_START_TIME@`, `@HOSTNAME@`, `@TEST_DURATION@`, `<skipped message=...>`; depends on JUnit property emission and skipped count logic.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.lightxml`
- Purpose/integration: LightXML single-skip expectation with source file/line attribution.
- Key symbols/deps/risks/study: `Incident type="skip"` with description and path; depends on skip propagation from test body; risk: incorrect file attribution.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.tap`
- Purpose/integration: TAP rendering of one skipped test (`# SKIP` suffix).
- Key symbols/deps/risks/study: `ok 2 - myTest() # SKIP ...`; depends on TAP skip encoding; risk: changed test counts or skip annotation style.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.teamcity`
- Purpose/integration: TeamCity mapping of skip to `testIgnored`.
- Key symbols/deps/risks/study: `message='... |[Loc: ...|]'`; depends on TeamCity escaping/location formatting; risk: broken CI skip visibility.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.txt`
- Purpose/integration: text-mode baseline for one skip and two passes.
- Key symbols/deps/risks/study: `SKIP ... Loc`; depends on text reporter consistency; useful for quick human diff sanity.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_singleskip.xml`
- Purpose/integration: full XML equivalent of `singleskip` expectations.
- Key symbols/deps/risks/study: `<Incident type="skip">` with CDATA description; risk mirrors LightXML/XML schema drift.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.junitxml`
- Purpose/integration: JUnit baseline for mixed class-level/data-row skip behavior in `tst_Skip`.
- Key symbols/deps/risks/study: multiple `<testcase>` entries, skipped rows, and one row with `<system-out>`; validates per-row skip accounting and debug output retention.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.lightxml`
- Purpose/integration: LightXML representation of `tst_Skip` with `DataTag` split (`local 1` skipped, `local 2` passes).
- Key symbols/deps/risks/study: `Message type="qdebug"` + mixed `Incident` in one function; risk: data-driven row ordering/report interleaving regressions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.tap`
- Purpose/integration: TAP baseline for skip-heavy case plus diagnostic extension block.
- Key symbols/deps/risks/study: YAML-ish `extensions.messages` with debug severity; depends on TAP extension serializer correctness.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.teamcity`
- Purpose/integration: TeamCity rendering of skips plus one `testStdOut` debug line.
- Key symbols/deps/risks/study: repeated `testIgnored` events and one normal finish for non-skipped data row; risk: CI could miscount rows if mapping changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.txt`
- Purpose/integration: text reporter ground truth for mixed skip/pass rows in `tst_Skip`.
- Key symbols/deps/risks/study: `QDEBUG` line tied to `singleSkip(local 2)`; confirms skipped row does not suppress later row execution.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skip.xml`
- Purpose/integration: full XML equivalent of `expected_skip.lightxml`.
- Key symbols/deps/risks/study: row-level `DataTag`, skip/pass incidents, qdebug message nodes; risk in hierarchical grouping of mixed outcomes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.junitxml`
- Purpose/integration: JUnit expectation for `-skipblacklisted` behavior including data-driven cases.
- Key symbols/deps/risks/study: repeated `<skipped message="Skipping blacklisted...">`; verifies policy-driven skipping rather than test logic skip.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.lightxml`
- Purpose/integration: LightXML baseline for blacklist skipping and one allowed data row pass.
- Key symbols/deps/risks/study: `blacklistedData` has skip/pass/skip sequence; confirms row-level blacklist filtering granularity.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.tap`
- Purpose/integration: TAP expression of blacklist skipping with explicit repeated `blacklistedData()` rows.
- Key symbols/deps/risks/study: same function label appears multiple times; risk: parsers assuming unique testcase names.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.teamcity`
- Purpose/integration: TeamCity baseline for blacklist skip mapping.
- Key symbols/deps/risks/study: alternating `testIgnored` and one pass for `blacklistedData(should pass)`; ensures CI correctly tracks mixed-row outcomes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.txt`
- Purpose/integration: human-readable baseline for blacklist skip option.
- Key symbols/deps/risks/study: totals `4 passed, 3 skipped`; quick check for option semantics.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipblacklisted.xml`
- Purpose/integration: full XML counterpart of skipblacklisted expectations.
- Key symbols/deps/risks/study: mixed incidents under `blacklistedData`; risk: serializer collapsing repeated rows incorrectly.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.junitxml`
- Purpose/integration: JUnit expectation where skip occurs inside test cleanup path.
- Key symbols/deps/risks/study: skipped `aTestFunction` plus normal class cleanup; validates lifecycle-phase skip attribution.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.lightxml`
- Purpose/integration: LightXML version of cleanup-triggered skip behavior.
- Key symbols/deps/risks/study: `Incident type="skip"` points to `skipcleanup/tst_skipcleanup.cpp`; risk: cleanup exceptions misclassified as fail.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.tap`
- Purpose/integration: TAP baseline for cleanup-induced skip.
- Key symbols/deps/risks/study: single `# SKIP` annotation on `aTestFunction`; ensures TAP reporter preserves skip reason text.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.teamcity`
- Purpose/integration: TeamCity representation of skip from cleanup logic.
- Key symbols/deps/risks/study: `testIgnored` with location escape syntax; CI integration check for lifecycle-generated skips.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.txt`
- Purpose/integration: text baseline for cleanup skip scenario.
- Key symbols/deps/risks/study: includes `Loc` and correct totals; guards regression in skip count reporting.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanup.xml`
- Purpose/integration: full XML equivalent of skipcleanup expectations.
- Key symbols/deps/risks/study: skip incident in test function only; confirms cleanupTestCase still passes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.junitxml`
- Purpose/integration: JUnit case where `cleanupTestCase` itself is skipped.
- Key symbols/deps/risks/study: `<testcase name="cleanupTestCase"><skipped .../>`; verifies end-of-suite lifecycle skip semantics.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.lightxml`
- Purpose/integration: LightXML baseline for skip in `cleanupTestCase`.
- Key symbols/deps/risks/study: skip incident on cleanup function path; risk: some runners treat cleanup failures/skips specially.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.tap`
- Purpose/integration: TAP rendering of skipped cleanup test case.
- Key symbols/deps/risks/study: `ok ... cleanupTestCase() # SKIP ...`; ensures TAP still reports prior test pass.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.teamcity`
- Purpose/integration: TeamCity mapping for cleanupTestCase skip.
- Key symbols/deps/risks/study: `testIgnored` on cleanup node; validates CI visibility of teardown skip reasons.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.txt`
- Purpose/integration: text baseline for skip in cleanup phase.
- Key symbols/deps/risks/study: pass/pass/skip totals; guardrail for lifecycle accounting.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipcleanuptestcase.xml`
- Purpose/integration: full XML counterpart of skipcleanuptestcase behavior.
- Key symbols/deps/risks/study: skip incident in cleanup function with source path; same serializer risks as other XML baselines.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.junitxml`
- Purpose/integration: JUnit expectation where `initTestCase` skip aborts class tests.
- Key symbols/deps/risks/study: suite has only skipped `initTestCase` plus cleanup testcase; validates class-wide skip short-circuit behavior.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.lightxml`
- Purpose/integration: LightXML form of init-time class skip.
- Key symbols/deps/risks/study: `initTestCase` skip incident, `cleanupTestCase` without pass/fail incident; subtle lifecycle behavior to preserve.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.tap`
- Purpose/integration: TAP output for class-aborting init skip.
- Key symbols/deps/risks/study: single test line only (`1..1`); risk: accidental emission of suppressed test functions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.teamcity`
- Purpose/integration: TeamCity service messages for init-driven suite skip.
- Key symbols/deps/risks/study: no subsequent `testStarted` entries after skipped init; confirms abort semantics.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.txt`
- Purpose/integration: text baseline showing only `SKIP initTestCase`.
- Key symbols/deps/risks/study: totals `0 passed`; useful sentinel for class-level skip logic.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinit.xml`
- Purpose/integration: full XML equivalent for init skip short-circuit.
- Key symbols/deps/risks/study: cleanup function present with duration only; parser compatibility risk if consumers expect an incident.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.junitxml`
- Purpose/integration: JUnit baseline where `initTestCase_data` causes class-wide skip.
- Key symbols/deps/risks/study: single skipped `initTestCase`; validates pre-data setup failures/skips mapped as init skip.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.lightxml`
- Purpose/integration: LightXML for init-data-triggered suite skip.
- Key symbols/deps/risks/study: skip description explicitly references `initTestCase_data`; guards lifecycle message clarity.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.tap`
- Purpose/integration: TAP output for init-data skip (single skipped line).
- Key symbols/deps/risks/study: `ok 1 - initTestCase() # SKIP ...`; same short-circuit semantics as skipinit.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.teamcity`
- Purpose/integration: TeamCity mapping for init-data skip.
- Key symbols/deps/risks/study: only one ignored test event; risk if formatter emits phantom test nodes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.txt`
- Purpose/integration: text baseline for init-data skip case.
- Key symbols/deps/risks/study: totals `0 passed, 1 skipped`; quick validation of suite abort.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_skipinitdata.xml`
- Purpose/integration: full XML counterpart of init-data skip behavior.
- Key symbols/deps/risks/study: one `TestFunction` + skip incident; checks minimal-suite XML validity.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_sleep.txt`
- Purpose/integration: text baseline for `tst_Sleep` passing all functions.
- Key symbols/deps/risks/study: simple pass-only fixture; acts as control that delay/wait helpers don’t alter reporter behavior.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.junitxml`
- Purpose/integration: JUnit expectation for string/bytearray comparison failures and xfail-related output.
- Key symbols/deps/risks/study: `<failure>` payloads with truncated long strings, `<system-out>` repeated “Next test should fail”; validates failure formatting fidelity.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.lightxml`
- Purpose/integration: LightXML baseline for `tst_StrCmp` including repeated `xfail` incidents plus `fail`.
- Key symbols/deps/risks/study: `Incident type="xfail"/"fail"` with detailed diff text; risk: truncation, spacing, or quote escaping changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.tap`
- Purpose/integration: TAP expectation with rich diagnostic blocks for QCOMPARE failures.
- Key symbols/deps/risks/study: `wanted/found/expected/actual`, location metadata, and `extensions.messages` for xfail; sensitive to reporter schema changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.teamcity`
- Purpose/integration: TeamCity failure mapping for strcmp suite.
- Key symbols/deps/risks/study: `testFailed details=...` and separate `testStdOut` for XFAIL lines; verifies CI preserves both fail and xfail context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.txt`
- Purpose/integration: text-mode baseline for repeated XFAIL then FAIL patterns.
- Key symbols/deps/risks/study: long string diff text and per-case `Loc`; study point: XFAILs here still culminate in fail for testcase.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_strcmp.xml`
- Purpose/integration: full XML counterpart of strcmp outcomes.
- Key symbols/deps/risks/study: mirrors LightXML incidents with full descriptions; risks are XML CDATA and multiline formatting stability.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.junitxml`
- Purpose/integration: JUnit baseline for data-driven subtests, per-row failures, repeated skip/fail messages, and debug logs.
- Key symbols/deps/risks/study: testcase names include data tags, multiple `<skipped>` entries, `<system-out>` traces; checks aggregation (many incidents, one skip/fail count contribution).

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.lightxml`
- Purpose/integration: LightXML detailed ground truth for subtest lifecycle, data rows, multi-fail and multi-skip incidents.
- Key symbols/deps/risks/study: heavy use of `DataTag`, `qdebug` messages, repeated `fail/skip`; high brittleness to ordering and incident dedup policies.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.tap`
- Purpose/integration: TAP baseline for subtests including “Data prepared” entries, diagnostic blocks, repeated `not ok`/`ok # SKIP`.
- Key symbols/deps/risks/study: same test number reused for repeated incidents (`multiFail`, `multiSkip`); parser-compatibility edge case worth close study.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.teamcity`
- Purpose/integration: TeamCity service-message expectation for complex subtest stream.
- Key symbols/deps/risks/study: repeated `testFailed/testIgnored` on same logical test name and interleaved `testStdOut`; validates CI-side event sequencing robustness.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.txt`
- Purpose/integration: text reporter baseline for subtest hooks, data rows, repeated failures/skips, and final aggregate totals.
- Key symbols/deps/risks/study: `QDEBUG` lifecycle breadcrumbs (`init/cleanup`); key study case for how QtTest counts repeated incidents into final totals.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_subtest.xml`
- Purpose/integration: full XML equivalent of subtest lightxml semantics.
- Key symbols/deps/risks/study: repeated incidents/messages under one `TestFunction`; risk is consumer assumptions about one incident per function.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.junitxml`
- Purpose/integration: JUnit baseline for core `tst_TestLib` behavior; mostly passes with one intentional QObject-pointer failure.
- Key symbols/deps/risks/study: `reals(...)` data-tagged cases and one `<failure>` in `basics`; validates foundational comparison messaging.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.lightxml`
- Purpose/integration: LightXML counterpart for `tst_TestLib`.
- Key symbols/deps/risks/study: `reals` entries emitted as multiple `Incident type="pass"` with `DataTag`; confirms row-level reporting for numeric edge cases.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.tap`
- Purpose/integration: TAP rendering of `tst_TestLib` with one failure.
- Key symbols/deps/risks/study: QCOMPARE diagnostic fields on pointer mismatch; useful baseline for fundamental TAP failure schema.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.teamcity`
- Purpose/integration: TeamCity baseline for `tst_TestLib`.
- Key symbols/deps/risks/study: one `testFailed` plus many `testFinished`; checks CI conversion of data-tagged rows to unique names.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.txt`
- Purpose/integration: plain-text reference for `tst_TestLib`.
- Key symbols/deps/risks/study: exposes exact QObject pointer diagnostic format and totals; catches accidental wording/spacing shifts.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_testlib.xml`
- Purpose/integration: full XML equivalent for `tst_TestLib`.
- Key symbols/deps/risks/study: identical semantic events as lightxml with enclosing `<TestCase>`; XML consumers depend on this stable structure.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.junitxml`
- Purpose/integration: large JUnit baseline for C++20 three-way comparison assertions across Qt/std orderings, pointers, enums, custom types, temporaries, weak ordering.
- Key symbols/deps/risks/study: many data-tagged testcase names, `<failure>` bodies with `lhs <=> rhs` actual/expected; high-value regression net for comparator diagnostics and ordering semantics.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.lightxml`
- Purpose/integration: LightXML detailed event stream for `tst_ThreeWayCompare`; pass/fail mixed per ordering data row.
- Key symbols/deps/risks/study: `DataTag` values like `Qt::strong_ordering::...` / `std::...`, detailed `operator<=>()` descriptions; brittle to comparator stringification, enum pretty-printing, and hex-float formatting.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_threewaycompare.tap`
- Purpose/integration: TAP expectation for 52 reported checks with 34 failures in three-way compare selftest.
- Key symbols/deps/risks/study: rich diagnostic blocks for each failed ordering mismatch; depends on stable TAP numbering and wording of `operator<=>` diagnostics.

