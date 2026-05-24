# Research: sources/base-system/util-linux/tests/expected/logger/errors-rfc5424_msgid_with_space.err

Source group: `group-009342-e1106b83d9e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-check_socket`
- Purpose: Aggregated expected socket payloads for all `errors-*` subtests.
- Important symbols/configuration: Subtest labels (`kern_priority`, `invalid_prio`, `id_with_space`, etc.), RFC3164/RFC5424 wire examples, multi-line emission behavior.
- Dependencies: Consumes outputs produced by the logger test harness and fake socket receiver.
- Integration role: Cross-check file to validate that per-case behavior also matches in one combined run.
- Risks: Fragile to formatting changes (timestamp, host/tag formatting, duplicate section labels).

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-check_socket.err`
- Purpose: Expected stderr companion for `errors-check_socket`.
- Important symbols/configuration: Empty file indicates no stderr noise is expected.
- Dependencies: Test harness redirection conventions.
- Integration role: Guards against unexpected diagnostics during aggregate socket verification.
- Risks: Any added warning text will fail this check.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-id_with_space`
- Purpose: Expected return codes for msgid/id parsing-with-space error scenarios.
- Important symbols/configuration: Sequence of `ret: 1` failures with one `ret: 0` success.
- Dependencies: Parser validation rules for ID tokens.
- Integration role: Encodes pass/fail matrix for several malformed/edge IDs.
- Risks: Order-sensitive; reordering subcases breaks expected sequence.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-id_with_space.err`
- Purpose: Expected diagnostics/wire output for ID-with-space tests.
- Important symbols/configuration: `failed to parse id: ...` errors, one accepted `id_with_leading space[123]`.
- Dependencies: CLI option parsing and syslog tag/id normalization behavior.
- Integration role: Verifies both rejection messages and one accepted edge-case formatting.
- Risks: Error wording is strict-text matched; parser message changes are breaking.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-invalid_prio`
- Purpose: Return code expectation for invalid priority input.
- Important symbols/configuration: `ret: 1`.
- Dependencies: Priority-name parser.
- Integration role: Confirms invalid priority is treated as an error exit.
- Risks: If parser starts accepting numeric string `8`, this expectation flips.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-invalid_prio.err`
- Purpose: Expected error text for invalid priority.
- Important symbols/configuration: `unknown priority name: 8`.
- Dependencies: Diagnostic emission path.
- Integration role: Validates user-facing error clarity for bad `-p` input.
- Risks: Text drift across locales/build flags can cause false failures.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-invalid_socket`
- Purpose: Return code expectation for bad socket path.
- Important symbols/configuration: `ret: 1`.
- Dependencies: Socket open/connect path.
- Integration role: Confirms transport setup failure propagates to nonzero exit.
- Risks: Platform-specific errno handling may differ if environment changes.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-invalid_socket.err`
- Purpose: Expected diagnostics for nonexistent socket target.
- Important symbols/configuration: `/bad/boy: No such file or directory`.
- Dependencies: OS errno string and logger error prefixing.
- Integration role: Checks actionable error reporting on socket failures.
- Risks: Errno message localization can break literal comparison.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-kern_priority`
- Purpose: Return code for named kernel priority case.
- Important symbols/configuration: `ret: 0`.
- Dependencies: Name-to-PRI conversion.
- Integration role: Baseline success case for facility/severity parsing.
- Risks: None beyond parser regressions.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-kern_priority.err`
- Purpose: Expected emitted syslog frame for kernel priority by name.
- Important symbols/configuration: `<8>... prio: message`.
- Dependencies: PRI computation (`kern.emerg` style mapping) and RFC3164 formatting.
- Integration role: Confirms wire PRI value exactly matches expected mapping.
- Risks: Timestamp/hostname formatting changes can invalidate output.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-kern_priority_numeric`
- Purpose: Return code for numeric kernel priority case.
- Important symbols/configuration: `ret: 0`.
- Dependencies: Numeric PRI acceptance path.
- Integration role: Ensures numeric and symbolic priority inputs both succeed.
- Risks: Validation tightening could reject numeric form.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-kern_priority_numeric.err`
- Purpose: Expected emitted frame for numeric priority.
- Important symbols/configuration: Same `<8>...` output as symbolic test.
- Dependencies: Equivalence between numeric and symbolic priority handling.
- Integration role: Detects divergence between parser paths.
- Risks: Any normalization mismatch is immediately visible here.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-multi-line`
- Purpose: Return code for multi-line message case.
- Important symbols/configuration: `ret: 0`.
- Dependencies: Line-splitting behavior.
- Integration role: Success criterion for per-line emission.
- Risks: If implementation changes to preserve embedded newlines in one frame.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-multi-line.err`
- Purpose: Expected wire output for multi-line input.
- Important symbols/configuration: Three separate log records (`AAA`, `BBB`, `CCC`).
- Dependencies: Input tokenizer/newline splitter.
- Integration role: Verifies one syslog message per input line.
- Risks: Whitespace trimming rules can subtly alter payloads.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-rfc5424_exceed_size`
- Purpose: Return code for RFC5424 oversized/edge-length scenario.
- Important symbols/configuration: `ret: 0` indicates graceful handling.
- Dependencies: RFC5424 formatter and size checks.
- Integration role: Ensures edge-size path does not hard-fail.
- Risks: Behavior may differ if strict length enforcement is introduced.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-rfc5424_exceed_size.err`
- Purpose: Expected RFC5424 output for exceed-size case.
- Important symbols/configuration: Full RFC5424 header with structured data and `abc` payload.
- Dependencies: Timestamp, hostname, app-name, structured data serialization.
- Integration role: Confirms formatter still emits valid-looking frame.
- Risks: Very sensitive to structured-data ordering/spacing changes.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-rfc5424_msgid_with_space`
- Purpose: Return code for invalid RFC5424 MSGID containing spaces.
- Important symbols/configuration: `ret: 1`.
- Dependencies: MSGID validator.
- Integration role: Negative test for RFC5424 field constraints.
- Risks: Parser permissiveness changes could mask invalid inputs.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-rfc5424_msgid_with_space.err`
- Purpose: Expected diagnostic for bad MSGID.
- Important symbols/configuration: `--msgid cannot contain space`.
- Dependencies: Option validation path.
- Integration role: Ensures precise, user-facing validation feedback.
- Risks: CLI wording changes break strict expected text.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-tag_with_space`
- Purpose: Return codes for tags containing spaces across format modes.
- Important symbols/configuration: Two successful `ret: 0` entries.
- Dependencies: Tag parsing for RFC3164 and RFC5424 variants.
- Integration role: Documents that tag-with-space is accepted in tested modes.
- Risks: Could conflict with stricter syslog interoperability expectations.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-tag_with_space.err`
- Purpose: Expected outputs for space-containing tag in two formats.
- Important symbols/configuration: RFC3164 `A B:` and RFC5424 `A B` app-name fields.
- Dependencies: Formatter-specific placement of tag/app-name.
- Integration role: Verifies consistent acceptance across formatters.
- Risks: Some receivers may reject nonstandard app-name with spaces.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-tcp`
- Purpose: Return code for TCP transport path in error-suite context.
- Important symbols/configuration: `ret: 0`.
- Dependencies: TCP socket sender test harness.
- Integration role: Confirms TCP mode successful send.
- Risks: Network timing/flakiness in CI may cause intermittent failures.

### FILE: `sources/base-system/util-linux/tests/expected/logger/errors-tcp.err`
- Purpose: Expected message captured for TCP test.
- Important symbols/configuration: `<13>... tcp: message`.
- Dependencies: TCP transport and standard formatter.
- Integration role: Validates payload parity with non-TCP paths.
- Risks: Transport framing differences could alter capture output.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-check_socket`
- Purpose: Placeholder expected stdout for formats socket-aggregate check.
- Important symbols/configuration: Empty file.
- Dependencies: Harness output routing.
- Integration role: Asserts no stdout content expected.
- Risks: Any additional harness prints will fail test.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-check_socket.err`
- Purpose: Placeholder expected stderr for formats socket-aggregate check.
- Important symbols/configuration: Empty file.
- Dependencies: Harness and formatter quiet behavior.
- Integration role: Guards against unintended diagnostics.
- Risks: Debug logging leaks break expectation.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-octet_counting`
- Purpose: Expected stdout placeholder for octet-counting test.
- Important symbols/configuration: Empty content.
- Dependencies: Output stream split between `.err` and non-`.err`.
- Integration role: Declares no stdout contribution.
- Risks: Stream routing changes can swap outputs and fail tests.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-octet_counting.err`
- Purpose: Expected frame for octet-counted syslog transport.
- Important symbols/configuration: Prefix length `34 ` + message, then `ret: 0`.
- Dependencies: Octet-counting mode implementation and byte-count accuracy.
- Integration role: Verifies RFC6587-style framing behavior.
- Risks: Length miscalculation from encoding/newline assumptions.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-priorities`
- Purpose: Placeholder stdout for priority-matrix format test.
- Important symbols/configuration: Empty.
- Dependencies: Harness conventions.
- Integration role: Keeps all observable output in paired `.err`.
- Risks: None beyond stream drift.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-priorities.err`
- Purpose: Exhaustive expected mapping of facility.severity to PRI numbers.
- Important symbols/configuration: Large `<PRI> ... prio: facility.level` table with `ret: 0` after each.
- Dependencies: Syslog facility/severity lookup tables and PRI formula (`facility*8 + severity`).
- Integration role: Canonical regression oracle for priority mapping correctness.
- Risks: Extremely brittle; any facility set change, ordering change, or text formatting shift causes broad failures.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc3164`
- Purpose: Placeholder stdout for RFC3164 format case.
- Important symbols/configuration: Empty.
- Dependencies: Harness stream conventions.
- Integration role: Indicates expected data is in `.err`.
- Risks: None significant.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc3164.err`
- Purpose: Expected RFC3164 formatted output.
- Important symbols/configuration: `<13>Feb 13 ... test-hostname rfc3164: message`, `ret: 0`.
- Dependencies: RFC3164 formatter (timestamp, hostname, tag).
- Integration role: Baseline RFC3164 formatting regression test.
- Risks: Locale/time formatting variation if not fully fixed by harness.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_msgid`
- Purpose: Placeholder stdout for RFC5424-with-msgid case.
- Important symbols/configuration: Empty.
- Dependencies: Harness routing.
- Integration role: Separates expected content into `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_msgid.err`
- Purpose: Expected RFC5424 output with explicit `MSGID`.
- Important symbols/configuration: Version `1`, timestamp, hostname, app-name `rfc5424`, msgid `MSGID`, structured data, message.
- Dependencies: RFC5424 field serialization.
- Integration role: Confirms msgid insertion and field positioning.
- Risks: Any field-order or NILVALUE policy change breaks this snapshot.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_nohost`
- Purpose: Placeholder stdout for RFC5424 no-host scenario.
- Important symbols/configuration: Empty.
- Dependencies: Harness stream conventions.
- Integration role: Content expected in `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_nohost.err`
- Purpose: Expected RFC5424 output when hostname omitted.
- Important symbols/configuration: Hostname `-` placeholder.
- Dependencies: No-host option handling and NILVALUE emission.
- Integration role: Validates compliance for missing hostname.
- Risks: Behavior differs if implementation substitutes local hostname automatically.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_notime`
- Purpose: Placeholder stdout for RFC5424 no-time scenario.
- Important symbols/configuration: Empty.
- Dependencies: Harness conventions.
- Integration role: Keeps expected payload in `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_notime.err`
- Purpose: Expected RFC5424 output when timestamp omitted.
- Important symbols/configuration: Timestamp field `-`; structured data also `-`.
- Dependencies: Option path disabling timestamp/SD.
- Integration role: Checks NILVALUE use for absent timestamp.
- Risks: If default timestamp becomes mandatory in future behavior.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_simple`
- Purpose: Placeholder stdout for standard RFC5424 case.
- Important symbols/configuration: Empty.
- Dependencies: Harness routing.
- Integration role: Content in `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/formats-rfc5424_simple.err`
- Purpose: Expected baseline RFC5424 formatted output.
- Important symbols/configuration: Full standard header + structured data + `message`, `ret: 0`.
- Dependencies: RFC5424 serializer defaults.
- Integration role: Core golden output for RFC5424 mode.
- Risks: Timestamp precision or SD defaults can change and break expectations.

### FILE: `sources/base-system/util-linux/tests/expected/logger/input_empty_line`
- Purpose: Input fixture containing a blank line between content lines.
- Important symbols/configuration: First line text, empty line, third line text.
- Dependencies: Used by input-file option tests.
- Integration role: Drives tests for empty-line handling vs skip-empty behavior.
- Risks: Whitespace edits (even accidental) alter semantic test case.

### FILE: `sources/base-system/util-linux/tests/expected/logger/input_prio_prefix`
- Purpose: Input fixture with explicit PRI prefix.
- Important symbols/configuration: `<66> prio_prefix`.
- Dependencies: Parser behavior for pass-through/reinterpretation of PRI-prefixed lines.
- Integration role: Feeds `options-input_file_prio_prefix` expectations.
- Risks: If parser strips spacing differently, expected output diverges.

### FILE: `sources/base-system/util-linux/tests/expected/logger/input_simple`
- Purpose: Basic single-line input fixture.
- Important symbols/configuration: One long plain text line.
- Dependencies: Input-file ingestion path.
- Integration role: Baseline for simple `-f`/input processing tests.
- Risks: Low; mostly regression anchor.

### FILE: `sources/base-system/util-linux/tests/expected/logger/journald`
- Purpose: Placeholder stdout expectation for journald mode test.
- Important symbols/configuration: Empty.
- Dependencies: Harness output split.
- Integration role: Declares no stdout content.
- Risks: Stream routing changes.

### FILE: `sources/base-system/util-linux/tests/expected/logger/journald.err`
- Purpose: Expected journald field output.
- Important symbols/configuration: `MESSAGE_ID=...`, `MESSAGE=...`, `ret: 0`.
- Dependencies: journald backend formatting/field mapping.
- Integration role: Verifies key-value record composition for journal send path.
- Risks: Field ordering or autogenerated IDs could destabilize if not fixed in harness.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-check_socket`
- Purpose: Placeholder stdout for options suite socket aggregate check.
- Important symbols/configuration: Empty.
- Dependencies: Harness conventions.
- Integration role: No stdout expected.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-check_socket.err`
- Purpose: Placeholder stderr for options suite socket aggregate check.
- Important symbols/configuration: Empty.
- Dependencies: Harness quiet behavior.
- Integration role: Ensures no aggregate diagnostics.
- Risks: New warnings can fail suite.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_empty_line`
- Purpose: Placeholder stdout for input-file-empty-line option case.
- Important symbols/configuration: Empty.
- Dependencies: Stream-routing conventions.
- Integration role: Keeps assertions in paired `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_empty_line.err`
- Purpose: Expected logger output when reading file with empty line and not skipping it.
- Important symbols/configuration: Emits three records including one empty payload line; `ret: 0`.
- Dependencies: `-f` input handling and default empty-line policy.
- Integration role: Confirms empty lines are logged by default.
- Risks: Default policy changes (`skip-empty` on by default) would break this.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_prio_prefix`
- Purpose: Placeholder stdout for PRI-prefix input-file test.
- Important symbols/configuration: Empty.
- Dependencies: Harness stream conventions.
- Integration role: No stdout assertions.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_prio_prefix.err`
- Purpose: Expected output when input line already contains PRI prefix.
- Important symbols/configuration: Output retains `<66>` and message content; `ret: 0`.
- Dependencies: Prefix interpretation logic.
- Integration role: Validates priority propagation from input text.
- Risks: Ambiguous behavior if both CLI priority and input prefix are present.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_simple`
- Purpose: Placeholder stdout for simple input-file option test.
- Important symbols/configuration: Empty.
- Dependencies: Harness routing.
- Integration role: Ensures assertions are from `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_simple.err`
- Purpose: Expected single log record for simple input-file ingestion.
- Important symbols/configuration: Standard `<13>... test_tag: ...`, `ret: 0`.
- Dependencies: Default tag/priority formatting with `-f` input.
- Integration role: Baseline for options/input-file path.
- Risks: Tag default or timestamp format shifts.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_skip_empty`
- Purpose: Placeholder stdout for skip-empty option case.
- Important symbols/configuration: Empty.
- Dependencies: Harness conventions.
- Integration role: No stdout expected.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-input_file_skip_empty.err`
- Purpose: Expected output when empty lines are skipped.
- Important symbols/configuration: Only first and third lines emitted; `ret: 0`.
- Dependencies: `--skip-empty` (or equivalent) behavior.
- Integration role: Paired contrast against `options-input_file_empty_line`.
- Risks: Option parsing regressions or newline normalization issues.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid`
- Purpose: Placeholder stdout for log-pid option test.
- Important symbols/configuration: Empty.
- Dependencies: Harness routing.
- Integration role: Assertions held in `.err`.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid.err`
- Purpose: Expected PID inclusion with default/current pid source.
- Important symbols/configuration: `test_tag[98765]: test`, `ret: 0`.
- Dependencies: `--id`/`-i`/`--log-pid` path and test-fixed pid injection.
- Integration role: Confirms PID bracket formatting in tag.
- Risks: PID determinism depends on test harness stubbing.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_define`
- Purpose: Placeholder stdout for explicitly defined PID case.
- Important symbols/configuration: Empty.
- Dependencies: Harness stream conventions.
- Integration role: No stdout expectations.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_define.err`
- Purpose: Expected output when PID is explicitly set.
- Important symbols/configuration: `test_tag[12345]: test`.
- Dependencies: Explicit PID option parsing and substitution.
- Integration role: Verifies override works versus default PID.
- Risks: Option precedence conflicts with auto-PID behavior.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_long`
- Purpose: Placeholder stdout for long-option PID variant.
- Important symbols/configuration: Empty.
- Dependencies: CLI long option alias handling.
- Integration role: Separate case for long-form CLI compatibility.
- Risks: Alias deprecation would break expected behavior.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_long.err`
- Purpose: Expected output for long-form PID option.
- Important symbols/configuration: `test_tag[98765]: test`.
- Dependencies: Long option path maps to same behavior as short option.
- Integration role: Confirms CLI parity across option spellings.
- Risks: Inconsistent parser handling across synonyms.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_no_arg`
- Purpose: Placeholder stdout for no-arg PID option form.
- Important symbols/configuration: Empty.
- Dependencies: Option parser accepting flag without explicit value.
- Integration role: Ensures separate no-arg invocation path is tested.
- Risks: Parser changes could require arg and invalidate test.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-log_pid_no_arg.err`
- Purpose: Expected output for no-arg PID logging flag.
- Important symbols/configuration: `test_tag[98765]: test`.
- Dependencies: Default PID capture when flag present.
- Integration role: Confirms behavior consistency across invocation forms.
- Risks: Runtime PID variability without fixed harness value.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-simple`
- Purpose: Placeholder stdout for simple options test.
- Important symbols/configuration: Empty.
- Dependencies: Harness output split.
- Integration role: No stdout assertions.
- Risks: Low.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options-simple.err`
- Purpose: Expected baseline output for simple tagged message option test.
- Important symbols/configuration: `<13>... test_tag: test`, `ret: 0`.
- Dependencies: Default priority/tag formatting path.
- Integration role: Smoke-test oracle for options suite.
- Risks: Baseline format changes cascade into many option tests.

### FILE: `sources/base-system/util-linux/tests/expected/logger/options.err`
- Purpose: Top-level stderr expectation file for options test group.
- Important symbols/configuration: Empty content.
- Dependencies: Group-level harness behavior.
- Integration role: Ensures no unexpected group-level diagnostics.
- Risks: Any added summary/warning output at group scope breaks this.

