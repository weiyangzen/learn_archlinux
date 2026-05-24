# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_printdatatagswithglobaltags.txt

Source group: `group-016491-b8b17c12fc63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_maxwarnings.xml`
- Purpose: Golden XML output for a `MaxWarnings` selftest validating warning cap behavior.
- Important symbols/configuration: `TestCase name="MaxWarnings"`, `qwarn` messages with numeric payloads `0..2000`, terminal `Message type="warn"` text `Maximum amount of warnings exceeded...`, placeholders `@INSERT_QT_VERSION_HERE@`.
- Dependencies: QTest XML logger schema (`TestCase`, `TestFunction`, `Incident`, `Message`, `Duration`).
- Integration role: Confirms reporter emits many warnings then truncates/escalates exactly once with the max-warning message.
- Risks: Extremely brittle to formatting/order/count changes; any logger text tweak or warning-limit policy change will break fixture.
- Study notes: Key invariant is not just warning presence, but boundary transition from `qwarn` stream to final `warn` advisory.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.junitxml`
- Purpose: Expected JUnit output for `tst_Mouse`.
- Important symbols/configuration: `tests="14"`, `skipped="3"`, testcase names include parameterized tags and `#2` suffixes; placeholders `@TEST_START_TIME@`, `@HOSTNAME@`, `@TEST_DURATION@`.
- Dependencies: JUnit XML writer and escaping (`&#x002D;` hyphen encoding in names).
- Integration role: Verifies mapping from QTest results (pass/skip, data tags) into JUnit testcases.
- Risks: Sensitive to testcase naming/escaping and skip message wording.
- Study notes: Skips are represented as `<skipped message="..."/>` nodes under specific testcases.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.lightxml`
- Purpose: Expected “lightxml” fragment for `tst_Mouse`.
- Important symbols/configuration: `Incident type="pass"` with `<DataTag>...`; skip incidents include source file path and descriptions.
- Dependencies: Light XML backend conventions (fragment content, no `<TestCase>` wrapper in fixture).
- Integration role: Checks richer QTest semantics (data-driven rows, skip locations) independent of full XML envelope.
- Risks: File path and line metadata are hardcoded; reporter path normalization changes can break tests.
- Study notes: Data tags preserve exact human-visible row labels (`press, release`, `hover #2`, etc.).

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.tap`
- Purpose: TAP v13 expected output for `tst_Mouse`.
- Important symbols/configuration: `ok` lines 1..14, `# SKIP` annotations with reasons, summary footer (`# pass 11`, `# fail 0`).
- Dependencies: TAP formatter and QTest skip-to-TAP mapping.
- Integration role: Ensures test ordering and skip semantics are preserved in TAP stream.
- Risks: Any renumbering/reordering or skip text change causes mismatch.
- Study notes: Skipped tests are still `ok` in TAP with inline `# SKIP`.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.teamcity`
- Purpose: TeamCity service-message expectation for `tst_Mouse`.
- Important symbols/configuration: `testSuiteStarted/Finished`, `testStarted/testFinished`, `testIgnored` with escaped location block `|[Loc: ...|]`.
- Dependencies: TeamCity reporter escaping and flow IDs (`flowId='tst_Mouse'`).
- Integration role: Validates CI integration protocol events, including skip translation to `testIgnored`.
- Risks: Escaping or location string format changes are high-impact.
- Study notes: Every started test is finished, including ignored ones.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.txt`
- Purpose: Canonical plain-text output for `tst_Mouse`.
- Important symbols/configuration: `PASS/SKIP` lines, `Loc:` continuation lines, totals `11 passed, 3 skipped`.
- Dependencies: Default QtTest text logger.
- Integration role: Baseline for human-readable reporter behavior.
- Risks: Whitespace, punctuation, and wording are strict.
- Study notes: Mirrors same logical outcome as XML/TAP/TeamCity fixtures.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_mouse.xml`
- Purpose: Full XML expected output for `tst_Mouse`.
- Important symbols/configuration: `<TestCase name="tst_Mouse">`, per-function incidents, datatags, skip descriptions, Qt version placeholders.
- Dependencies: QTest XML reporter.
- Integration role: Canonical structured baseline; likely primary reference other format tests align against.
- Risks: Path, ordering, and datatag text stability required.
- Study notes: Structurally same semantics as `.lightxml` but with full document wrapper.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_multiexec.txt`
- Purpose: Expected repeated text output for multiple executions of `tst_Nothing`.
- Important symbols/configuration: Five repeated start/finish blocks, each totals `3 passed`.
- Dependencies: `QTest::qExec` multi-run behavior and text reporter reset logic.
- Integration role: Verifies repeated invocations do not leak state and each run is fully emitted.
- Risks: Any buffering/aggregation optimization could collapse or reorder blocks.
- Study notes: Strong signal that each exec call should be isolated but deterministic.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.junitxml`
- Purpose: JUnit fixture for failing pair-comparison diagnostics.
- Important symbols/configuration: `tests="4"`, `failures="2"`, two `<failure>` blocks with `std::pair(1, 1)` vs `std::pair(1, 2)`.
- Dependencies: QCOMPARE diagnostic rendering and JUnit CDATA emission.
- Integration role: Ensures failure payload text survives format conversion.
- Risks: Type pretty-printer output changes can invalidate expected strings.
- Study notes: Confirms both `QPair` and `std::pair` paths normalize to similar textual diagnostics.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.lightxml`
- Purpose: Light XML expected failures for pair diagnostics.
- Important symbols/configuration: `Incident type="fail"` with multiline `Description`, source path to `tst_pairdiagnostics.cpp`.
- Dependencies: Light XML fail-reporting schema.
- Integration role: Verifies exact fail text and source location propagation.
- Risks: Location/line defaults (`0`) and whitespace in multiline descriptions are brittle.
- Study notes: Good fixture to track regression in comparator explanation clarity.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.tap`
- Purpose: TAP expectation for pair-diagnostics failures.
- Important symbols/configuration: `not ok` entries include YAMLish diagnostics (`type`, `wanted/found`, `expected/actual`, `at`, `file`, `line`).
- Dependencies: TAP diagnostic emitter with structured metadata.
- Integration role: Checks rich failure metadata survives into TAP extension block.
- Risks: Field naming/order differences will break strict comparisons.
- Study notes: Redundant pairs (`wanted` vs `expected`) intentionally test compatibility with TAP consumers.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.teamcity`
- Purpose: TeamCity fixture for failing pair diagnostics.
- Important symbols/configuration: `testFailed` messages include escaped newlines `|n` and location token.
- Dependencies: TeamCity service-message escaping rules.
- Integration role: Ensures failure details are machine-readable in TeamCity logs.
- Risks: Escape handling (`|[`, `|]`, `|n`) is fragile and CI-specific.
- Study notes: Failure summary and details are split across `message` and `details`.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.txt`
- Purpose: Plain-text fixture for pair diagnostic failures.
- Important symbols/configuration: `FAIL!` lines with actual/expected pair printout and `Loc`.
- Dependencies: Text reporter and comparator diagnostic formatting.
- Integration role: Baseline human output for failing comparisons.
- Risks: Comparator wording updates may require bulk fixture refresh.
- Study notes: Demonstrates consistency of error message between `testQPair` and `testStdPair`.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pairdiagnostics.xml`
- Purpose: Full XML fixture for pair diagnostics.
- Important symbols/configuration: two fail incidents with multiline description CDATA, plus pass init/cleanup.
- Dependencies: XML logger and failure serialization.
- Integration role: Structured baseline for failure metadata correctness.
- Risks: Description whitespace and path precision are strict.
- Study notes: Mirrors `.lightxml` content with enclosing `<TestCase>`.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.junitxml`
- Purpose: JUnit fixture for a fully passing suite `tst_Pass`.
- Important symbols/configuration: `tests="5"`, `failures="0"`, no skipped/errors.
- Dependencies: JUnit reporter for minimal-pass case.
- Integration role: Sanity baseline that no extraneous nodes appear in all-pass flow.
- Risks: Adding optional output nodes could break exact match tests.
- Study notes: Useful control fixture against more complex failing/skipping cases.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.lightxml`
- Purpose: Light XML all-pass fixture for `tst_Pass`.
- Important symbols/configuration: five pass incidents, version placeholders.
- Dependencies: Light XML reporter pass-path.
- Integration role: Verifies minimal incident representation and ordering.
- Risks: Any incidental metadata insertion changes expected minimal output.
- Study notes: Clean reference for pass-only incident structure.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.tap`
- Purpose: TAP all-pass fixture.
- Important symbols/configuration: `ok 1..5`, plan `1..5`, summary `pass 5`.
- Dependencies: TAP serializer for successful runs.
- Integration role: Baseline for TAP numbering and summary.
- Risks: Even harmless naming tweaks break line-for-line fixture checks.
- Study notes: No diagnostics block should be emitted in pass-only flow.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.teamcity`
- Purpose: TeamCity all-pass fixture.
- Important symbols/configuration: strict started/finished pairs for five tests.
- Dependencies: TeamCity integration logger.
- Integration role: Validates noiseless happy-path CI service messages.
- Risks: Flow ID naming or event ordering changes are disruptive.
- Study notes: No `testFailed`/`testIgnored` messages present by design.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.txt`
- Purpose: Plain-text all-pass fixture.
- Important symbols/configuration: five `PASS` lines and totals `5 passed`.
- Dependencies: Standard QtTest text output.
- Integration role: Control sample for zero-failure reporting.
- Risks: Header/footer wording changes force fixture updates.
- Study notes: Minimal canonical output for text logger smoke tests.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_pass.xml`
- Purpose: Full XML all-pass fixture.
- Important symbols/configuration: `<TestCase name="tst_Pass">`, pass incidents only.
- Dependencies: XML reporter pass serialization.
- Integration role: Structured control for XML pass-only behavior.
- Risks: Extra metadata fields would change strict expected snapshot.
- Study notes: Good starting point when debugging XML diff noise.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_printdatatags.txt`
- Purpose: Expected output for data-tag listing behavior.
- Important symbols/configuration: lines combine class, function, and optional `data tag` suffix (`a1`, `a2`, `c1..c3`).
- Dependencies: Data-driven test enumeration/printing code.
- Integration role: Verifies CLI/listing mode prints row tags correctly.
- Risks: Spacing inconsistencies already visible; parser assumptions must tolerate exact whitespace.
- Study notes: Function `b` has no explicit data tag in output.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_printdatatagswithglobaltags.txt`
- Purpose: Expected listing when both local and global data tags are present.
- Important symbols/configuration: `__global__ global data tag 1/2` combinations with local tags.
- Dependencies: Cartesian product logic between test data and global data tables.
- Integration role: Validates enumeration includes all local/global combinations.
- Risks: Order and spacing are sensitive; combinatorial expansion changes break fixtures quickly.
- Study notes: Confirms per-test rows are duplicated per global tag context.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_qexecstringlist.txt`
- Purpose: Expected text output for stringlist-driven selective execution via repeated `qExec`.
- Important symbols/configuration: six run blocks showing different subsets (`testA/testB/testC`, specific `Data2` row).
- Dependencies: Function/data-tag filtering parser and multi-exec orchestration.
- Integration role: Ensures selection syntax consistently scopes executed tests across repeated runs.
- Risks: Selection semantics regressions can be subtle and only visible in totals.
- Study notes: Useful fixture for both full-suite and targeted-row execution behavior.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_selected.txt`
- Purpose: Expected text output for mixed valid/invalid selected tests.
- Important symbols/configuration: `Function not found`, `Data tag not found`, `FAIL`, `XFAIL`, `XPASS`, and normal passes in one run.
- Dependencies: Test selection resolver, expected-failure framework, and text reporter.
- Integration role: Stress-tests edge behavior of selection errors plus expected-failure accounting.
- Risks: Message wording and precedence (selection errors vs executable tests) are brittle.
- Study notes: Demonstrates that unresolved selectors are reported as failures while run continues.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_signaldumper.junitxml`
- Purpose: Large JUnit fixture for signal/slot dump diagnostics across many scenarios.
- Important symbols/configuration: `tests="21"`, many parameterized cases (`direct/queued`, old/new syntax, forwarding, slot-emitting-signal, various types), extensive `<system-out>` CDATA logs, placeholders like `_POINTER_`.
- Dependencies: Signal dumper instrumentation, event dispatcher behavior (`QEventDispatcherPlatform ... awake()`), JUnit system-out capture.
- Integration role: Validates semantic/ordering fidelity of emitted signal traces in CI-friendly JUnit format.
- Risks: Highly platform/runtime-sensitive ordering and incidental dispatcher wake signals can vary; pointer normalization tokens are required for stability.
- Study notes: Most valuable invariants are relative sequencing patterns (signal, nested signal/slot, wake events) rather than raw object addresses.

