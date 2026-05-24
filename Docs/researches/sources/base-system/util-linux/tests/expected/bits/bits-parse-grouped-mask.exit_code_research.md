# Research: sources/base-system/util-linux/tests/expected/bits/bits-parse-grouped-mask.exit_code

Source group: `group-009300-f628f5be2514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits`
- **Purpose:** Top-level expected `stdout` for test script `tests/ts/bits/bits`.
- **Observed expectation:** Empty output.
- **Integration role:** Confirms no aggregate parent-test output beyond subtests.
- **Risks/study notes:** If harness behavior changes to emit summary into `stdout`, this will diff-fail.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-and`
- **Purpose:** Expected `stdout` for subtest `and` (`-l 50-100 '&75-150'`).
- **Observed expectation:** `75-100` (set intersection).
- **Integration role:** Verifies bitwise AND expression parsing/evaluation.
- **Risks/study notes:** Sensitive to list canonicalization formatting (range collapse rules).

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-and.err`
- **Purpose:** Expected `stderr` for `and` subtest.
- **Observed expectation:** Empty.
- **Integration role:** Asserts no warnings/errors for valid AND input.
- **Risks/study notes:** New diagnostics would require fixture update.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-and.exit_code`
- **Purpose:** Expected exit-code capture file for `and` subtest.
- **Observed expectation:** Empty file.
- **Integration role:** Matches harness pattern where this test script invokes command directly (not `ts_run`), so no numeric code is written.
- **Risks/study notes:** If test migrates to `ts_run`, expected file likely must become `0`.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-binary`
- **Purpose:** Expected `stdout` for subtest `binary` (`--binary 11,22,33,44`).
- **Observed expectation:** Binary mask string with grouped underscores.
- **Integration role:** Validates binary rendering format and bit positions.
- **Risks/study notes:** Formatting policy changes (group size/prefix/underscores) will break this exact match.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-binary.err`
- **Purpose:** Expected `stderr` for `binary`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms successful conversion path is quiet.
- **Risks/study notes:** Any informational stderr output becomes regression under strict diff.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-binary.exit_code`
- **Purpose:** Expected exit-code file for `binary`.
- **Observed expectation:** Empty.
- **Integration role:** Harness artifact consistency for direct-invocation subtests.
- **Risks/study notes:** Same `ts_run` migration caveat as other `.exit_code` empties.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-default`
- **Purpose:** Expected `stdout` for subtest `default` (`bits 11,22,33,44`).
- **Observed expectation:** `0x100200400800`.
- **Integration role:** Locks default output mode to hex mask.
- **Risks/study notes:** Default-mode changes would ripple into many downstream scripts/tests.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-default.err`
- **Purpose:** Expected `stderr` for `default`.
- **Observed expectation:** Empty.
- **Integration role:** Asserts normal conversion has no diagnostic noise.
- **Risks/study notes:** Locale- or warning-related stderr additions break parity.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-default.exit_code`
- **Purpose:** Expected exit-code file for `default`.
- **Observed expectation:** Empty.
- **Integration role:** Direct-call harness baseline.
- **Risks/study notes:** Would change if execution wrapper changes.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand`
- **Purpose:** Expected `stdout` for `expand` (`--expand 11,22,33,44`).
- **Observed expectation:** `11,22,33,44`.
- **Integration role:** Confirms expansion keeps explicit singleton list values.
- **Risks/study notes:** Ordering/sorting behavior changes can alter output.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand-ranges`
- **Purpose:** Expected `stdout` for `expand-ranges` (`--expand 1,3-5,7`).
- **Observed expectation:** `1,3,4,5,7`.
- **Integration role:** Verifies range expansion into explicit elements.
- **Risks/study notes:** Separator normalization or dedup policy could affect exact string.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand-ranges.err`
- **Purpose:** Expected `stderr` for `expand-ranges`.
- **Observed expectation:** Empty.
- **Integration role:** Validates parser accepts mixed singleton/range input without warnings.
- **Risks/study notes:** Any deprecation warnings would fail.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand-ranges.exit_code`
- **Purpose:** Expected exit-code file for `expand-ranges`.
- **Observed expectation:** Empty.
- **Integration role:** Harness consistency marker.
- **Risks/study notes:** Non-empty only expected if wrapper changes.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand.err`
- **Purpose:** Expected `stderr` for `expand`.
- **Observed expectation:** Empty.
- **Integration role:** Quiet-success assertion.
- **Risks/study notes:** Same strict-diff sensitivity.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-expand.exit_code`
- **Purpose:** Expected exit-code file for `expand`.
- **Observed expectation:** Empty.
- **Integration role:** Placeholder paired with subtest artifacts.
- **Risks/study notes:** Wrapper-dependent semantics.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-fail-width`
- **Purpose:** Expected `stdout` for `fail-width` (`--fail-width -l 1,10000`).
- **Observed expectation:** Empty.
- **Integration role:** Confirms failure case emits error only, no normal output.
- **Risks/study notes:** If tool starts partial output before failing, fixture must change.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-fail-width.err`
- **Purpose:** Expected `stderr` for width-failure path.
- **Observed expectation:** `bits: error: bit list wider than cpuset size: 1,10000`.
- **Integration role:** Pins specific user-facing error text.
- **Risks/study notes:** Message wording changes are backward-compatibility sensitive.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-fail-width.exit_code`
- **Purpose:** Expected status indicator for explicit failure path.
- **Observed expectation:** `1`.
- **Integration role:** Captures semantic failure code (even though script is direct-call; here fixture records intended status contract).
- **Risks/study notes:** If exit semantics change (non-1 failures), test intent must be revisited.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-grouped-mask`
- **Purpose:** Expected `stdout` for `--grouped-mask 11,22,33,44`.
- **Observed expectation:** `1002,00400800`.
- **Integration role:** Validates grouped-hex formatting style.
- **Risks/study notes:** Group delimiter/width policy is brittle under formatting refactors.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-grouped-mask.err`
- **Purpose:** Expected `stderr` for `grouped-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Ensures grouped rendering is non-error path.
- **Risks/study notes:** Any warnings on grouping syntax would fail.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-grouped-mask.exit_code`
- **Purpose:** Expected exit-code file for `grouped-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Standard direct-invocation artifact.
- **Risks/study notes:** Same wrapper dependency.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-list`
- **Purpose:** Expected `stdout` for `--list 11,22,33,44`.
- **Observed expectation:** `11-44:11`.
- **Integration role:** Verifies list-compaction to stepped range.
- **Risks/study notes:** Compaction heuristics are a likely churn point.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-list.err`
- **Purpose:** Expected `stderr` for `list`.
- **Observed expectation:** Empty.
- **Integration role:** Quiet formatting conversion assertion.
- **Risks/study notes:** Verbose mode leakage would break strict match.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-list.exit_code`
- **Purpose:** Expected exit-code file for `list`.
- **Observed expectation:** Empty.
- **Integration role:** Subtest artifact parity.
- **Risks/study notes:** Could require `0` if harness capture strategy changes.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-mask`
- **Purpose:** Expected `stdout` for `--mask 11,22,33,44`.
- **Observed expectation:** `0x100200400800`.
- **Integration role:** Confirms explicit mask mode equals default for this input.
- **Risks/study notes:** If default diverges from `--mask`, this pair detects it.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-mask.err`
- **Purpose:** Expected `stderr` for `mask`.
- **Observed expectation:** Empty.
- **Integration role:** Success-path silence.
- **Risks/study notes:** Minor diagnostics would fail test.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-mask.exit_code`
- **Purpose:** Expected exit-code file for `mask`.
- **Observed expectation:** Empty.
- **Integration role:** Harness placeholder.
- **Risks/study notes:** Wrapper semantics caveat.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-not`
- **Purpose:** Expected `stdout` for `not` expression (`-l 50-100 '~75-150'`).
- **Observed expectation:** `50-74`.
- **Integration role:** Verifies subtraction/complement-like operator semantics in expression parser.
- **Risks/study notes:** Operator precedence/definition changes can shift results.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-not.err`
- **Purpose:** Expected `stderr` for `not`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms valid expression path stays silent.
- **Risks/study notes:** Parser warning additions would regress.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-not.exit_code`
- **Purpose:** Expected exit-code file for `not`.
- **Observed expectation:** Empty.
- **Integration role:** Subtest output scaffold.
- **Risks/study notes:** Same direct-call behavior dependence.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-or`
- **Purpose:** Expected `stdout` for `or` (`-l 50-100 '|75-150'`).
- **Observed expectation:** `50-150`.
- **Integration role:** Validates union semantics in expression parser.
- **Risks/study notes:** Normalization strategy (single merged range) is contractually locked by this fixture.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-or.err`
- **Purpose:** Expected `stderr` for `or`.
- **Observed expectation:** Empty.
- **Integration role:** No-error assertion for valid OR syntax.
- **Risks/study notes:** Parser diagnostics churn risk.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-or.exit_code`
- **Purpose:** Expected exit-code file for `or`.
- **Observed expectation:** Empty.
- **Integration role:** Standard subtest companion file.
- **Risks/study notes:** Could need explicit `0` under different harness capture.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-grouped-mask`
- **Purpose:** Expected `stdout` for grouped-mask parsing (`-l ,9000000,00000000,0c000000,00000000`).
- **Observed expectation:** `58,59,120,123`.
- **Integration role:** Tests reverse parsing from grouped hex mask to bit list.
- **Risks/study notes:** Endianness/word-group interpretation changes are high-risk here.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-grouped-mask.err`
- **Purpose:** Expected `stderr` for `parse-grouped-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms grouped-mask input form is accepted.
- **Risks/study notes:** Input-validation tightening may introduce warnings/errors.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-grouped-mask.exit_code`
- **Purpose:** Expected exit-code file for `parse-grouped-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Harness-generated placeholder.
- **Risks/study notes:** Same wrapper caveat.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-invalid`
- **Purpose:** Expected `stdout` for invalid list parse (`-l 1,2,3abc,4`).
- **Observed expectation:** Empty.
- **Integration role:** Ensures invalid input does not produce normal output.
- **Risks/study notes:** If tool begins partial parsing/output, fixture mismatch will reveal.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-invalid.err`
- **Purpose:** Expected parser error message for malformed token.
- **Observed expectation:** `bits: error: invalid bit list: 1,2,3abc,4`.
- **Integration role:** Pins exact invalid-input diagnostic.
- **Risks/study notes:** Message text stability matters for downstream wrappers/tests.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-invalid.exit_code`
- **Purpose:** Expected failure code for invalid parse.
- **Observed expectation:** `1`.
- **Integration role:** Encodes failure contract for bad syntax.
- **Risks/study notes:** Any differentiation of parse error codes would require fixture split/update.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-mask`
- **Purpose:** Expected `stdout` for hex-mask parse (`-l 0x0badcaca`).
- **Observed expectation:** Canonical list with ranges/steps: `1,3,6,7-11:2,14-16,18,19-23:2,24,25,27`.
- **Integration role:** Validates hex-to-list decoding and pretty-printer canonicalization.
- **Risks/study notes:** Canonical form rules (step grouping) are tightly asserted.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-mask.err`
- **Purpose:** Expected `stderr` for `parse-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Successful parse path should be quiet.
- **Risks/study notes:** Any parsing notices would fail.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-mask.exit_code`
- **Purpose:** Expected exit-code file for `parse-mask`.
- **Observed expectation:** Empty.
- **Integration role:** Harness placeholder.
- **Risks/study notes:** Wrapper-induced behavior change possibility.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-range`
- **Purpose:** Expected `stdout` for grouped-mask generation with explicit range input (`-g 50-100 75-150`).
- **Observed expectation:** `7fffff,ffffffff,ffffffff,fffc0000,00000000`.
- **Integration role:** Checks range parsing plus grouped mask emission across wide bit span.
- **Risks/study notes:** Word-order and width handling are critical and fragile.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-range.err`
- **Purpose:** Expected `stderr` for `parse-range`.
- **Observed expectation:** Empty.
- **Integration role:** Valid range operations should emit no diagnostics.
- **Risks/study notes:** Edge-case warnings could regress.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-parse-range.exit_code`
- **Purpose:** Expected exit-code file for `parse-range`.
- **Observed expectation:** Empty.
- **Integration role:** Standard subtest artifact.
- **Risks/study notes:** Same direct-call caveat.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-stdin`
- **Purpose:** Expected `stdout` for stdin-driven expression mode (`echo list; echo ^22 | bits --list`).
- **Observed expectation:** `11,33,44`.
- **Integration role:** Verifies incremental stdin command processing and XOR update.
- **Risks/study notes:** Stateful stdin parser changes may alter behavior/order.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-stdin.err`
- **Purpose:** Expected `stderr` for `stdin`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms streamed valid commands remain silent.
- **Risks/study notes:** Interactive-mode prompts/logging would break fixture.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-stdin.exit_code`
- **Purpose:** Expected exit-code file for `stdin`.
- **Observed expectation:** Empty.
- **Integration role:** Placeholder for subtest completion.
- **Risks/study notes:** Could change with execution wrapper updates.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-truncate`
- **Purpose:** Expected `stdout` for default list output from sparse wide list (`-l 1,10000` without fail-width).
- **Observed expectation:** `1`.
- **Integration role:** Demonstrates truncation/clamping behavior under default width constraints.
- **Risks/study notes:** Width defaults are implicit; any default-size change affects this.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-truncate.err`
- **Purpose:** Expected `stderr` for `truncate`.
- **Observed expectation:** Empty.
- **Integration role:** Asserts truncation here is non-fatal and quiet.
- **Risks/study notes:** If truncation starts warning, fixture must include stderr text.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-truncate.exit_code`
- **Purpose:** Expected exit-code file for `truncate`.
- **Observed expectation:** Empty.
- **Integration role:** Harness-standard companion.
- **Risks/study notes:** Same capture-mechanism dependency.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width`
- **Purpose:** Expected `stdout` for explicit large width (`--width 16384 -l 10000`).
- **Observed expectation:** `10000`.
- **Integration role:** Confirms user-specified width permits high index retention.
- **Risks/study notes:** Width unit interpretation changes (bits vs bytes) would break this.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width-greater-128KB.err`
- **Purpose:** Expected `stderr` for oversize width (`--width 129*1024`).
- **Observed expectation:** `bits: invalid --width: '132096': ERANGE` (normalized by test script with `sed`).
- **Integration role:** Validates upper-bound enforcement and deterministic error token (`ERANGE`).
- **Risks/study notes:** Relies on pre-diff normalization step in `ts/bits/bits`; removing that step makes platform strerror differences visible.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width-truncate`
- **Purpose:** Expected `stdout` for constrained width (`--width 32 -l 11,22,33,44`).
- **Observed expectation:** `11,22`.
- **Integration role:** Verifies truncation behavior under explicit narrow width.
- **Risks/study notes:** Boundary policy at width edge is contract-sensitive.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width-truncate.err`
- **Purpose:** Expected `stderr` for `width-truncate`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms truncation is accepted without error.
- **Risks/study notes:** Warning-on-truncate changes would impact this.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width-truncate.exit_code`
- **Purpose:** Expected exit-code file for `width-truncate`.
- **Observed expectation:** Empty.
- **Integration role:** Standard subtest artifact.
- **Risks/study notes:** Wrapper change may require explicit status.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width-zero.err`
- **Purpose:** Expected `stderr` for invalid zero width.
- **Observed expectation:** `bits: invalid --width`.
- **Integration role:** Pins argument validation for zero width edge case.
- **Risks/study notes:** Error text specificity may vary if parser refactored.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width.err`
- **Purpose:** Expected `stderr` for valid `width` subtest.
- **Observed expectation:** Empty.
- **Integration role:** Confirms success path with large width is quiet.
- **Risks/study notes:** Any informational warnings on large width would fail.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-width.exit_code`
- **Purpose:** Expected exit-code file for `width`.
- **Observed expectation:** Empty.
- **Integration role:** Companion artifact for subtest diffing.
- **Risks/study notes:** Same direct-invocation caveat.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-xor`
- **Purpose:** Expected `stdout` for XOR expression (`-l 50-100 '^75-150'`).
- **Observed expectation:** `50-74,101-150`.
- **Integration role:** Verifies symmetric-difference semantics and range canonicalization.
- **Risks/study notes:** Parser precedence and join/split formatting are regression points.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-xor.err`
- **Purpose:** Expected `stderr` for `xor`.
- **Observed expectation:** Empty.
- **Integration role:** Valid XOR expression should not emit diagnostics.
- **Risks/study notes:** Any expression parser notices break this.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits-xor.exit_code`
- **Purpose:** Expected exit-code file for `xor`.
- **Observed expectation:** Empty.
- **Integration role:** Standard subtest placeholder.
- **Risks/study notes:** Could become explicit `0` after harness changes.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits.err`
- **Purpose:** Top-level expected `stderr` for test script `tests/ts/bits/bits`.
- **Observed expectation:** Empty.
- **Integration role:** Confirms no parent-level stderr emissions.
- **Risks/study notes:** Harness-level logs to stderr would trigger diff.

### FILE: `sources/base-system/util-linux/tests/expected/bits/bits.exit_code`
- **Purpose:** Top-level expected exit-code capture file for test script.
- **Observed expectation:** Empty.
- **Integration role:** Matches non-`ts_run` pattern in this script; subtests are validated by output diffs.
- **Risks/study notes:** If exit code capture gets standardized across all tests, this fixture may need explicit `0`.



