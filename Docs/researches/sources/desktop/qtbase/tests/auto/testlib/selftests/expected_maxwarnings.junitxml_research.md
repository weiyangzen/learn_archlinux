# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expected_maxwarnings.junitxml

Source group: `group-016488-e1e1afb75018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_float.txt`
- **Purpose:** Golden plaintext output for `tst_float`, validating QtTest fuzzy-compare reporting for `double`, `float`, and `qfloat16`.
- **Important symbols/configuration:** `PASS/FAIL/SKIP` lines, `Actual/Expected`, hex-float renderings (`0x...p...`), NaN payload forms (`nan(0x1)`, `snan(...)`), and totals (`71 passed, 139 failed`).
- **Dependencies:** QtTest comparison macros and message formatting; IEEE-754 behavior surfaced via Qt’s printers.
- **Integration role:** Baseline for selftest that checks textual failure diagnostics and special-value handling.
- **Risks:** Extremely brittle to formatter changes (number precision, NaN text, sign of `-0`, payload formatting) and ordering.
- **Study notes:** Confirms expected-fail scenarios are intentional; broad matrix covers finite values, infinities, NaN/qNaN/sNaN, payloaded NaNs, and list comparison diagnostics.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.junitxml`
- **Purpose:** JUnit-XML golden output for `tst_globaldata`.
- **Important symbols/configuration:** Suite/testcase counts (`tests=15`, `skipped=7`), placeholders (`@TEST_START_TIME@`, `@TEST_DURATION@`), `<skipped message=...>`, `<system-out>` CDATA blocks.
- **Dependencies:** QtTest JUnit logger backend.
- **Integration role:** Verifies JUnit structure, per-dataset testcase naming, and skip/pass serialization.
- **Risks:** Sensitive to exact testcase naming and message capitalization (`skipping` vs `Skipping`).
- **Study notes:** Demonstrates global/local data-tag expansion into testcase names and lifecycle debug capture.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.lightxml`
- **Purpose:** Lightweight XML golden output for `tst_globaldata`.
- **Important symbols/configuration:** `<Environment>`, `<TestFunction>`, `<Incident>`, `<DataTag>`, `file/line`, and `Duration msecs="0"`.
- **Dependencies:** QtTest lightxml formatter.
- **Integration role:** Checks compact XML emission with full datatag iterations and qdebug messages.
- **Risks:** Ordering-sensitive (notably cleanup debug lines across data rows); exact tag nesting matters.
- **Study notes:** Useful reference for how skips carry source location while debug messages remain separate events.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.tap`
- **Purpose:** TAP v13 golden output for `tst_globaldata`.
- **Important symbols/configuration:** `ok N - ...`, `# SKIP ...`, YAML diagnostics (`extensions/messages`, `file`, `line`, `at`), plan `1..15`.
- **Dependencies:** QtTest TAP logger.
- **Integration role:** Validates TAP compliance plus Qt-specific debug/metadata embedding.
- **Risks:** TAP parser compatibility can break if indentation, YAML blocks, or skip annotations change.
- **Study notes:** Shows mixed inline debug comments (`# debug: ...`) and YAML `messages` blocks.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.teamcity`
- **Purpose:** TeamCity service-message golden output for `tst_globaldata`.
- **Important symbols/configuration:** `##teamcity[...]`, `testStarted/testFinished/testIgnored/testStdOut`, escaped newlines `|n`, escaped location `|[...|]`, `flowId`.
- **Dependencies:** QtTest TeamCity logger and TeamCity escaping rules.
- **Integration role:** Ensures CI-consumable event stream correctness for pass/skip and debug logs.
- **Risks:** Very brittle to escaping and event order; accumulated stdout between tests can shift expected chunks.
- **Study notes:** Highlights that some cleanup debug lines are emitted in subsequent `testStdOut` events due to streaming order.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.txt`
- **Purpose:** Plaintext golden transcript for `tst_globaldata`.
- **Important symbols/configuration:** `QDEBUG`, `PASS`, `SKIP`, `Loc: [...]`, totals (`8 passed, 0 failed, 7 skipped`).
- **Dependencies:** Default QtTest text logger.
- **Integration role:** Human-readable baseline for data-driven skip behavior and debug output sequencing.
- **Risks:** Formatting/localization changes can invalidate fixture even if semantics are unchanged.
- **Study notes:** Good canonical view of test lifecycle (`init*`, test body, cleanup) across global/local datasets.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_globaldata.xml`
- **Purpose:** Full XML golden output for `tst_globaldata`.
- **Important symbols/configuration:** `<TestCase>`, environment/version placeholders, per-function incidents/messages/datatags.
- **Dependencies:** QtTest XML logger.
- **Integration role:** Validates rich XML schema output, including source location on skips.
- **Risks:** Tag order and whitespace/CDATA boundaries are strict for text-diff-based selftests.
- **Study notes:** Structurally near-equivalent to lightxml but wrapped with `<TestCase>` root.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_junit.junitxml`
- **Purpose:** JUnit output fixture for `tst_JUnit` edge cases.
- **Important symbols/configuration:** `failures="3"`, `skipped="1"`, `<failure type="fail|xpass">`, `<system-err>` for warnings, escaped apostrophes.
- **Dependencies:** QtTest JUnit exporter with handling for fail/skip/XPASS and stderr/stdout routing.
- **Integration role:** Regression guard for semantic mapping of Qt outcomes into JUnit fields.
- **Risks:** Mapping policy changes (e.g., XPASS representation) can break downstream CI expectations.
- **Study notes:** Includes XML-comment-like payload in CDATA (`-->`) to assert safe emission.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.junitxml`
- **Purpose:** Minimal JUnit pass-only fixture for `tst_Keyboard`.
- **Important symbols/configuration:** `tests="3"`, no failures/skips, placeholder metadata.
- **Dependencies:** QtTest keyboard selftest + JUnit logger.
- **Integration role:** Smoke baseline ensuring simple pass flow stays clean in JUnit.
- **Risks:** Low; mostly sensitive to naming changes (`tst_Keyboard`, `keyPressAndRelease`).
- **Study notes:** Useful control case versus more complex fixtures.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.lightxml`
- **Purpose:** LightXML pass-only fixture for keyboard selftest.
- **Important symbols/configuration:** Three `<Incident type="pass">` blocks and zero-duration records.
- **Dependencies:** QtTest lightxml logger.
- **Integration role:** Confirms no extraneous messages and correct pass incident emission.
- **Risks:** Minimal; mostly schema/ordering drift.
- **Study notes:** Baseline template for simplest successful test output.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.tap`
- **Purpose:** TAP fixture for keyboard selftest.
- **Important symbols/configuration:** TAP header, three `ok` lines, plan `1..3`, summary comments.
- **Dependencies:** QtTest TAP backend.
- **Integration role:** Verifies canonical TAP pass path without diagnostics.
- **Risks:** Low; formatting changes still break exact diff checks.
- **Study notes:** Good reference for minimal TAP output.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.teamcity`
- **Purpose:** TeamCity fixture for keyboard selftest.
- **Important symbols/configuration:** Suite start/finish and test start/finish events with `flowId='tst_Keyboard'`.
- **Dependencies:** QtTest TeamCity formatter.
- **Integration role:** Confirms basic CI event stream generation.
- **Risks:** Low; mostly naming/event-order sensitivity.
- **Study notes:** No stdout/ignored/failed events, so it isolates structural framing.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.txt`
- **Purpose:** Plaintext fixture for keyboard selftest.
- **Important symbols/configuration:** Standard QtTest banner, three pass lines, totals.
- **Dependencies:** Default text logger.
- **Integration role:** Basic regression check of pass-only textual output.
- **Risks:** Very low aside from cosmetic formatting changes.
- **Study notes:** Another control fixture for comparing logger formats.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_keyboard.xml`
- **Purpose:** Full XML fixture for keyboard selftest.
- **Important symbols/configuration:** `<TestCase name="tst_Keyboard">`, environment placeholders, pass incidents.
- **Dependencies:** QtTest XML logger.
- **Integration role:** Ensures root/schema correctness in simplest case.
- **Risks:** Low; schema evolution would require fixture updates.
- **Study notes:** Mirrors lightxml semantics with explicit outer `<TestCase>` container.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.junitxml`
- **Purpose:** JUnit fixture validating very long failure message/body handling.
- **Important symbols/configuration:** Long `<failure message="...">` plus multiline CDATA details.
- **Dependencies:** QtTest JUnit writer’s large-text escaping and retention behavior.
- **Integration role:** Regression guard for truncation/escaping issues with oversized diagnostics.
- **Risks:** High brittleness to whitespace wrapping and message splitting strategy.
- **Study notes:** Confirms both short message attribute and extended details are preserved.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.lightxml`
- **Purpose:** LightXML fixture for long failure description serialization.
- **Important symbols/configuration:** `<Incident type="fail">` with huge CDATA `<Description>`.
- **Dependencies:** LightXML writer and CDATA handling.
- **Integration role:** Ensures long payload survives in single incident block with location metadata.
- **Risks:** Any line-ending normalization or wrapping change can fail exact match.
- **Study notes:** Demonstrates same long text as JUnit/TAP/TeamCity in another schema.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.tap`
- **Purpose:** TAP fixture for long-string failure rendering.
- **Important symbols/configuration:** `not ok 2`, inline long `# ...` diagnostics, YAML fields `at/file/line`.
- **Dependencies:** TAP formatter’s multiline emission.
- **Integration role:** Checks TAP consumers still receive full failure context.
- **Risks:** TAP readability/parsing risk if indentation or comment-vs-YAML split changes.
- **Study notes:** Long text is intentionally untruncated before location block.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.teamcity`
- **Purpose:** TeamCity fixture for long failure details.
- **Important symbols/configuration:** `testFailed` with escaped location and massive `details='...|n...'`.
- **Dependencies:** TeamCity escaping logic and message size handling.
- **Integration role:** Validates CI service-message safety for large failure payloads.
- **Risks:** Escaping/size-limit behavior may differ across TeamCity versions or logger updates.
- **Study notes:** Critical for preventing malformed TeamCity stream on big diagnostics.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.txt`
- **Purpose:** Plaintext fixture for long failure body.
- **Important symbols/configuration:** `FAIL!` line followed by multi-paragraph text and `Loc`.
- **Dependencies:** Text logger’s multiline formatting.
- **Integration role:** Human-facing regression baseline for non-truncated failure reports.
- **Risks:** Sensitive to wrapping and blank-line preservation.
- **Study notes:** Useful for checking readability of large assertion payloads.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_longstring.xml`
- **Purpose:** Full XML fixture for long-string failure.
- **Important symbols/configuration:** `<Incident type="fail" ...><Description><![CDATA[...]]></Description>`.
- **Dependencies:** XML logger CDATA emission.
- **Integration role:** Ensures structured XML keeps full failure text and location.
- **Risks:** CDATA and whitespace normalization differences can cause churn.
- **Study notes:** Canonical structured counterpart to longstring plaintext/TAP/TeamCity fixtures.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/expected_maxwarnings.junitxml`
- **Purpose:** JUnit fixture for warning flood and max-warning cutoff behavior.
- **Important symbols/configuration:** `tst` named `MaxWarnings`; `warn` testcase has thousands of `<system-err><![CDATA[n]]></...>` entries ending with `"Maximum amount of warnings exceeded. Use -maxwarnings to override."`
- **Dependencies:** QtTest warning capture, warning-limit enforcement, JUnit stderr serialization.
- **Integration role:** Verifies warnings are captured in order and capped with explicit overflow notice.
- **Risks:** Very large fixture is expensive to diff/maintain; limit policy or default threshold changes will invalidate output.
- **Study notes:** Key artifact for understanding how QtTest communicates warning suppression and how `-maxwarnings` impacts reporting.

