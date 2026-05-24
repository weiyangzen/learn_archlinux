# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.junitxml

Source group: `group-016485-7705cc7ae315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/.gitignore`
- **Purpose:** Ignores built test binaries for `tst_selftests` and many subtest executables.
- **Important symbols/config:** Plain path list (root binary plus per-subdir `tst_*` outputs).
- **Dependencies/integration:** Tied to build layout produced by CMake/qmake selftest targets.
- **Risks/study notes:** If new subtests are added without updating this file, generated binaries can pollute git status.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/CMakeLists.txt`
- **Purpose:** Defines the selftest runner target and all subtest executables for Qt TestLib validation.
- **Important symbols/config:** `qt_internal_add_test(tst_selftests)`, `subprograms` list, conditional appends (`QT_FEATURE_sanitize_address`, `FEATURE_concurrent`, `FEATURE_cxx20`, `TARGET Qt::Gui`), `QT_MESSAGELOGCONTEXT`, `SUBPROGRAMS` compile define, `TESTDATA` from `expected_*`.
- **Dependencies/integration:** Depends on Qt internal CMake macros, `Qt::TestPrivate`, `selfcover.cmake`, and each subdirectory test target; aggregates subtests so runner can execute/verify them.
- **Risks/study notes:** High coupling to feature flags and logger expectations; missing subprogram registration causes silent coverage gaps.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/README`
- **Purpose:** Operational guide for running Catch2-based selftests and selecting specific cases/scenarios.
- **Important symbols/config:** `./tst_selftests -l`, quoted test names, `-c` section filters, `-s` verbose mode, expectation regeneration via `generate_expected_output.py`.
- **Dependencies/integration:** Documents the runner behavior implemented by `tst_selftests` + Catch2 harness.
- **Risks/study notes:** Quoting differs on Windows `cmd.exe`; partial `-c` filtering limitations can confuse targeted reruns.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/REUSE.toml`
- **Purpose:** SPDX/REUSE metadata for third-party Catch2 header licensing.
- **Important symbols/config:** Annotation for `catch_p_p.h`, SPDX identifiers and copyright entries.
- **Dependencies/integration:** Compliance metadata used by license tooling; not runtime-affecting.
- **Risks/study notes:** Must stay synchronized with vendored header names/versions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/catch.cpp`
- **Purpose:** Provides `QTestPrivate::catchMain` wrapper around Catch2 session lifecycle.
- **Important symbols/config:** `CATCH_CONFIG_RUNNER`, `CATCH_CLARA_CONFIG_CONSOLE_WIDTH`, optional `CATCH_CONFIG_DISABLE_EXCEPTIONS`, `session.applyCommandLine`, `session.run`.
- **Dependencies/integration:** Depends on internal Catch header; called by selftest runner to parse CLI and execute cases.
- **Risks/study notes:** Exception mode is compile-time sensitive (`QT_NO_EXCEPTIONS`), affecting test behavior.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/catch_p.h`
- **Purpose:** Internal declaration header exposing `QTestPrivate::catchMain`.
- **Important symbols/config:** Private API warning block, include of `<QtTest/private/catch_p.h>`, function prototype.
- **Dependencies/integration:** Bridges local selftests namespace with Qt’s private Catch integration.
- **Risks/study notes:** Private header contract may change across Qt versions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.junitxml`
- **Purpose:** Golden JUnit XML for `assert` subtest fatal assertion path.
- **Important symbols/config:** `tests="3"`, `errors="1"`, `<error type="qfatal">`, placeholders (`@TEST_START_TIME@`, `@HOSTNAME@`, version tokens).
- **Dependencies/integration:** Compared by selftest runner against produced JUnit logger output.
- **Risks/study notes:** Timestamp/version placeholders must be normalized before comparison.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.lightxml`
- **Purpose:** Golden “lightxml” output for `assert` subtest.
- **Important symbols/config:** `<Message type="qfatal">`, `<Incident type="fail">`, explicit file/line `0`.
- **Dependencies/integration:** Validates lightxml logger formatting and fatal-message placement.
- **Risks/study notes:** File path text is brittle to source tree layout changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.tap`
- **Purpose:** Golden TAP output for `assert` subtest.
- **Important symbols/config:** `not ok 3`, YAML diagnostic block, `extensions.messages` fatal payload.
- **Dependencies/integration:** Exercises TAP logger diagnostics for fatal assertions.
- **Risks/study notes:** TAP indentation/order changes can break exact-match tests.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.teamcity`
- **Purpose:** Golden TeamCity service messages for `assert` subtest.
- **Important symbols/config:** `testSuiteStarted/Finished`, `testFailed`, `testStdOut` with escaped location metadata.
- **Dependencies/integration:** Verifies CI logger protocol output.
- **Risks/study notes:** TeamCity escaping rules are strict; minor escaping regressions are high-signal.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.txt`
- **Purpose:** Golden plain-text logger output for `assert` subtest.
- **Important symbols/config:** `QFATAL`, `FAIL!`, totals line with pass/fail counts.
- **Dependencies/integration:** Baseline for default text logger formatting.
- **Risks/study notes:** Whitespace and wording are stability-critical for this test style.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_assert.xml`
- **Purpose:** Golden full XML output for `assert` subtest.
- **Important symbols/config:** `<TestCase>`, `<Environment>`, fatal `<Message>` + failing `<Incident>`.
- **Dependencies/integration:** Checks canonical XML logger schema behavior.
- **Risks/study notes:** Must stay aligned with XML schema evolution.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_badxml.junitxml`
- **Purpose:** JUnit baseline for escaping/CDATA edge cases in names/messages.
- **Important symbols/config:** Encoded `]]>`, quotes, `<`/`>`, Unicode output (`Ü`), mixed pass/fail cases.
- **Dependencies/integration:** Validates serializer safety under problematic payloads.
- **Risks/study notes:** High-value regression detector for XML escaping bugs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_badxml.lightxml`
- **Purpose:** LightXML baseline for same bad-XML edge cases.
- **Important symbols/config:** Split CDATA segments, `DataTag` escaping, benchmark tags with encoded entities.
- **Dependencies/integration:** Confirms lightxml renderer handles unsafe content correctly.
- **Risks/study notes:** Extremely brittle by design; tiny serialization changes trigger diffs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_badxml.xml`
- **Purpose:** Full XML baseline for bad-XML coverage.
- **Important symbols/config:** Same edge payload matrix as lightxml, with explicit incidents/messages.
- **Dependencies/integration:** Complements JUnit/lightxml checks for full XML backend.
- **Risks/study notes:** Core safety test for XML correctness and parser compatibility.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcallgrind_0.txt`
- **Purpose:** Expected text output variant for callgrind benchmark path with skipped instruction test.
- **Important symbols/config:** `FAIL! ... Running under valgrind!`, skip note about gcc/x86 constraint.
- **Dependencies/integration:** Used to validate environment-dependent benchmark logging branch.
- **Risks/study notes:** Host/toolchain dependent behavior requires multiple golden variants.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcallgrind_1.txt`
- **Purpose:** Expected text output variant where instruction benchmark executes.
- **Important symbols/config:** `RESULT` line with `200,000,144 instruction reads`.
- **Dependencies/integration:** Captures callgrind metric reporting branch.
- **Risks/study notes:** Numeric value/platform variance can cause fragility.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcallgrind_2.txt`
- **Purpose:** Truncated/partial expected output variant for early termination scenario.
- **Important symbols/config:** Includes startup + initial failure only.
- **Dependencies/integration:** Guards behavior when run stops before full totals/footer.
- **Risks/study notes:** Partial-output expectations are easy to break with runner flow changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.csv`
- **Purpose:** CSV baseline for counting benchmark metric.
- **Important symbols/config:** `"Events"` metric with zero value and one iteration.
- **Dependencies/integration:** Verifies CSV logger formatting for benchmark row output.
- **Risks/study notes:** Comma/quote formatting strictness matters for parser compatibility.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.junitxml`
- **Purpose:** JUnit baseline for benchmark pass/skip/fail composition.
- **Important symbols/config:** 5 tests, 1 failure, 1 skipped; skipped/failure messages mapped into testcase nodes.
- **Dependencies/integration:** Ensures non-pass benchmark states serialize into JUnit semantics.
- **Risks/study notes:** Mapping of benchmark outcomes to JUnit can drift with logger policy changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.lightxml`
- **Purpose:** LightXML baseline for counting benchmark.
- **Important symbols/config:** `BenchmarkResult metric="Events"`, skip/fail incident descriptions.
- **Dependencies/integration:** Verifies incident + benchmark result ordering in lightxml.
- **Risks/study notes:** Order-sensitive comparisons can fail after benign refactors.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.tap`
- **Purpose:** TAP baseline for benchmark with skip and fail.
- **Important symbols/config:** `ok ... # SKIP`, `not ok` for failing benchmark, diagnostic block.
- **Dependencies/integration:** Tests TAP mapping of benchmark outcomes.
- **Risks/study notes:** TAP summary counts must remain consistent with repeated statuses.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.txt`
- **Purpose:** Plain-text baseline for counting benchmark.
- **Important symbols/config:** `RESULT` with `0 events`, explicit SKIP/FAIL lines and totals.
- **Dependencies/integration:** Reference for default logger human-readable benchmark reporting.
- **Risks/study notes:** Presentation/text wording regressions are immediately visible here.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibcounting.xml`
- **Purpose:** Full XML baseline for counting benchmark.
- **Important symbols/config:** BenchmarkResult + skip/fail incidents in structured XML.
- **Dependencies/integration:** Validates XML backend benchmark serialization.
- **Risks/study notes:** Schema-consistency check across logger backends.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.csv`
- **Purpose:** CSV baseline for parameterized event counts.
- **Important symbols/config:** Multiple rows for tags `0..100000`, metric `Events`, exact value equality.
- **Dependencies/integration:** Confirms data-tagged benchmark rows emit expected CSV structure.
- **Risks/study notes:** Useful for catching tag formatting regressions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.junitxml`
- **Purpose:** JUnit baseline for parameterized event counter benchmark.
- **Important symbols/config:** 9 testcases including tagged `events(n)` cases.
- **Dependencies/integration:** Validates testcase naming and count across data-driven benchmarks.
- **Risks/study notes:** Name formatting differences can break downstream JUnit consumers.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.lightxml`
- **Purpose:** LightXML baseline for event counter benchmark.
- **Important symbols/config:** Repeated `Incident` with `DataTag`, paired `BenchmarkResult` values.
- **Dependencies/integration:** Checks per-dataset serialization in lightxml.
- **Risks/study notes:** Incident/result pairing order is critical.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.tap`
- **Purpose:** TAP baseline for event counter benchmark.
- **Important symbols/config:** Sequential `ok` entries for each dataset case.
- **Dependencies/integration:** Confirms TAP naming for data-driven cases.
- **Risks/study notes:** Stable numbering must match case expansion order.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.txt`
- **Purpose:** Plain-text baseline for event counter benchmark results.
- **Important symbols/config:** Per-tag `RESULT` lines with localized thousands separators.
- **Dependencies/integration:** Tests readable numeric formatting in text logger.
- **Risks/study notes:** Locale-specific formatting changes may destabilize expectations.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibeventcounter.xml`
- **Purpose:** Full XML baseline for event counter benchmark.
- **Important symbols/config:** Same per-tag structure as lightxml in canonical XML wrapper.
- **Dependencies/integration:** Cross-checks XML backend consistency with other logger formats.
- **Risks/study notes:** Good regression source for data-tag serialization differences.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchliboptions.txt`
- **Purpose:** Text baseline covering benchmark option modes (default, fixed iterations, minimum-time behavior).
- **Important symbols/config:** Three test suites in one file; differing precision (`3`, `3.0`, `3.00`) and totals/iterations.
- **Dependencies/integration:** Validates CLI/benchmark option handling reflected in output formatting.
- **Risks/study notes:** Numeric precision formatting is intentionally tested and fragile.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.csv`
- **Purpose:** CSV baseline for CPU tick metric benchmark.
- **Important symbols/config:** Metric `CPUTicks`, large nonzero value.
- **Dependencies/integration:** Confirms raw tick counter export in CSV backend.
- **Risks/study notes:** Hardware/runtime variability may require tolerant comparison logic elsewhere.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.junitxml`
- **Purpose:** JUnit baseline for tickcounter benchmark lifecycle.
- **Important symbols/config:** 3 testcases, no failures/skips.
- **Dependencies/integration:** Checks minimal JUnit envelope for passing benchmark suite.
- **Risks/study notes:** Mostly schema sanity check.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.lightxml`
- **Purpose:** LightXML baseline for tickcounter benchmark.
- **Important symbols/config:** `BenchmarkResult metric="CPUTicks"` appears with value `0` placeholder.
- **Dependencies/integration:** Verifies lightxml representation (not raw measured CSV value).
- **Risks/study notes:** Difference vs CSV highlights backend normalization behavior worth understanding.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.tap`
- **Purpose:** TAP baseline for tickcounter benchmark.
- **Important symbols/config:** Three passing tests.
- **Dependencies/integration:** Ensures TAP backend treats benchmark as normal pass flow.
- **Risks/study notes:** Low complexity; mostly smoke coverage.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.txt`
- **Purpose:** Plain-text baseline for tickcounter benchmark.
- **Important symbols/config:** Shows `0 CPU ticks per iteration` in text report.
- **Dependencies/integration:** Text backend expectation may abstract/normalize measured values.
- **Risks/study notes:** Apparent zero vs CSV nonzero is intentional test nuance to confirm in harness logic.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibtickcounter.xml`
- **Purpose:** Full XML baseline for tickcounter benchmark.
- **Important symbols/config:** Same `CPUTicks` structure as lightxml with placeholder-like zero.
- **Dependencies/integration:** Cross-format parity check for XML-style backends.
- **Risks/study notes:** Investigate why XML/text show zero while CSV captures measured ticks.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.csv`
- **Purpose:** CSV baseline for walltime benchmarks with measured durations.
- **Important symbols/config:** `WalltimeMilliseconds` values around 1000/4000 and tiny `qbenchmark_once`.
- **Dependencies/integration:** Verifies CSV emits floating-point timing values.
- **Risks/study notes:** Time measurements can be flaky if strict exact matching is used.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.junitxml`
- **Purpose:** JUnit baseline for walltime benchmark suite.
- **Important symbols/config:** 5 pass cases with no benchmark metric fields in JUnit payload.
- **Dependencies/integration:** Confirms JUnit mapping keeps timing suite structure but not detailed metric rows.
- **Risks/study notes:** JUnit consumers won’t see raw metrics; expected by design.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.lightxml`
- **Purpose:** LightXML baseline for walltime benchmark.
- **Important symbols/config:** `BenchmarkResult metric="WalltimeMilliseconds"` with value `0`.
- **Dependencies/integration:** Checks lightxml schema/path, not raw measured timing fidelity.
- **Risks/study notes:** Similar normalization contrast with CSV as tickcounter case.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.tap`
- **Purpose:** TAP baseline for walltime benchmark.
- **Important symbols/config:** All 5 tests pass.
- **Dependencies/integration:** TAP backend smoke check for benchmark workflow.
- **Risks/study notes:** Limited detail; mostly status coverage.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.txt`
- **Purpose:** Plain-text baseline for walltime benchmark.
- **Important symbols/config:** `0 msecs per iteration` result lines.
- **Dependencies/integration:** Confirms text logger’s benchmark output format.
- **Risks/study notes:** Value normalization vs CSV measured floats should be understood when debugging diffs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_benchlibwalltime.xml`
- **Purpose:** Full XML baseline for walltime benchmark.
- **Important symbols/config:** Walltime benchmark results represented with zero values.
- **Dependencies/integration:** XML backend structural verification.
- **Risks/study notes:** Same cross-backend metric-value discrepancy pattern as above.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.junitxml`
- **Purpose:** JUnit baseline for blacklist semantics (`bpass/bfail/bxfail/bxpass`) and skip counting behavior.
- **Important symbols/config:** `tests="13"`, `skipped="3"`, multiSkip emits many `<skipped>` nodes, messages documenting expected totals.
- **Dependencies/integration:** Validates how blacklisted outcomes are translated into JUnit-compatible states.
- **Risks/study notes:** Subtle counting rules (repeated skip/fail vs total counts) are easy regression points.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.lightxml`
- **Purpose:** LightXML baseline for detailed blacklist incident taxonomy.
- **Important symbols/config:** Incident types `bpass`, `bfail`, `bxfail`, `bxpass`, repeated incidents within single testcase.
- **Dependencies/integration:** Canonical reference for internal outcome-state machine rendering.
- **Risks/study notes:** High-complexity state transitions; valuable for diagnosing blacklist logic bugs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.tap`
- **Purpose:** TAP baseline for blacklist behavior and TODO/SKIP semantics.
- **Important symbols/config:** Many repeated `ok/not ok` entries for same test number, TODO annotations, extension messages.
- **Dependencies/integration:** Exercises nuanced TAP mapping for expected-failure/blacklist combinations.
- **Risks/study notes:** Nontrivial TAP semantics; parser compatibility and summary correctness are key risks.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.teamcity`
- **Purpose:** TeamCity baseline for blacklist-heavy scenario.
- **Important symbols/config:** Repeated `testFinished`/`testIgnored` for repeated incidents, service message escaping.
- **Dependencies/integration:** Ensures CI protocol output remains valid under repeated/multi-incident tests.
- **Risks/study notes:** High chance of integration breakage if event sequencing changes.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.txt`
- **Purpose:** Plain-text baseline for blacklist semantics and final totals.
- **Important symbols/config:** Explicit `BPASS/BFAIL/BXFAIL/BXPASS/SKIP` lines and repeated incident messages.
- **Dependencies/integration:** Human-readable truth source for blacklist counting behavior.
- **Risks/study notes:** Good reference when investigating mismatched aggregate counts.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_blacklisted.xml`
- **Purpose:** Full XML baseline for blacklist semantic coverage.
- **Important symbols/config:** Same incident taxonomy as lightxml, with structured per-testcase incidents.
- **Dependencies/integration:** XML backend conformance for complex blacklist behavior.
- **Risks/study notes:** Multi-incident ordering and count handling are sensitive.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.junitxml`
- **Purpose:** JUnit baseline for comprehensive comparison/verification failure rendering across many Qt/C++ types.
- **Important symbols/config:** 78 tests, 51 failures; rich failure bodies for enums, flags, strings, containers, QObject pointers, images/pixmaps, palettes, try-verify/timeouts.
- **Dependencies/integration:** Core regression suite for QCOMPARE/QVERIFY diagnostics and formatter quality.
- **Risks/study notes:** Extremely broad surface area; failures here often indicate diagnostic-text regressions, not functional logic bugs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.lightxml`
- **Purpose:** LightXML baseline for the same large comparison matrix.
- **Important symbols/config:** Detailed `Incident` descriptions, `DataTag` variants, xfail flows, informational messages.
- **Dependencies/integration:** High-fidelity check of lightxml backend message generation.
- **Risks/study notes:** Output is intentionally verbose and fragile; useful for pinpointing formatter-level regressions.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.tap`
- **Purpose:** TAP baseline for exhaustive compare-test diagnostics.
- **Important symbols/config:** 78 test entries, repeated failures in same logical test, YAML diagnostics with `wanted/found/expected/actual`, TODO for expected-timeout cases.
- **Dependencies/integration:** Validates TAP emission for rich failure metadata and special states.
- **Risks/study notes:** One of the most sensitive golden files; tiny wording/order changes can generate large diffs.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.teamcity`
- **Purpose:** TeamCity service-message baseline for comprehensive compare diagnostics.
- **Important symbols/config:** Many `testFailed` entries with escaped multiline detail payloads; covers pass/fail/xfail/info sequences.
- **Dependencies/integration:** CI protocol validation under heavy diagnostic volume.
- **Risks/study notes:** Escaping and line-break encoding are critical; CI parsers are unforgiving.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_cmptest.txt`
- **Purpose:** Plain-text baseline for full compare-test diagnostic suite.
- **Important symbols/config:** Rich `FAIL!` bodies across all type-specific comparators plus `XFAIL`, `QINFO`, and final totals (`27 passed, 51 failed`).
- **Dependencies/integration:** Primary human-readable oracle for QCOMPARE/QVERIFY error text quality.
- **Risks/study notes:** Best file to study for expected diagnostic phrasing and location formatting conventions.

