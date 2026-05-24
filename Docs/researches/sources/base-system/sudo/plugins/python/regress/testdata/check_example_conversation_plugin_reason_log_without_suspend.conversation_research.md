# Research: sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_without_suspend.conversation

Source group: `group-008317-8f1bb7387e0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_receives_accept.stdout`
- Purpose: Golden stdout for audit-plugin accept flow.
- Important symbols/configuration: `(AUDIT)` prefix, user `testuser1 (123)`, requested vs accepted command, accepter plugin metadata `(type=POLICY)`, env passthrough, exit code `2`.
- Dependencies & integration role: Used by sudo Python plugin regress tests to validate `accept`-path audit callbacks and formatting.
- Risks: Output is format-sensitive; path differences (`/sbin/id`) or env ordering can break tests.
- Study notes: Confirms full lifecycle: start, request, accept details, command return, finish.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_receives_error.stdout`
- Purpose: Expected audit output when another plugin raises an error.
- Important symbols/configuration: Unknown user placeholders `???`, failing plugin labeled `errorer` with `(type=AUDIT)`, sudo error code `222`.
- Dependencies & integration role: Validates audit callback for plugin-error reporting path.
- Risks: Placeholder identity text and exact wording are brittle.
- Study notes: Distinguishes plugin-originated error message from final sudo error summary.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_receives_reject.stdout`
- Purpose: Golden output for rejection path (command never runs).
- Important symbols/configuration: User `root (0)`, rejected by plugin `rejecter` `(type=IO)`, explicit reason text.
- Dependencies & integration role: Verifies audit plugin sees and prints reject events from peer plugins.
- Risks: Plugin type cross-reporting (`type=IO`) is easy to regress if type strings change.
- Study notes: Confirms terminal state `The command was not executed`.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_version_display.stdout`
- Purpose: Expected output for audit plugin version/display mode.
- Important symbols/configuration: API line `Python audit plugin (API 1.0)`, class `SudoAuditPlugin`, module path placeholder `SRC_DIR`, version `1.0`, error `222`.
- Dependencies & integration role: Ensures version reporting and plugin identity are exposed correctly.
- Risks: Placeholder path substitution and API/version string drift.
- Study notes: Version display still emits start/finish audit framing.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_workflow_multiple.stderr`
- Purpose: Golden stderr for too-many audit plugins.
- Important symbols/configuration: Hard limit message `more than 8 ... audit plugins`.
- Dependencies & integration role: Enforces loader cap behavior.
- Risks: Exact limit value/string changes will break fixture.
- Study notes: Confirms guardrail is enforced before normal execution.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_audit_plugin_workflow_multiple.stdout`
- Purpose: Multi-audit-plugin success-path fixture (two active instances).
- Important symbols/configuration: Distinct IDs `(AUDIT1)/(AUDIT2)`, mirrored accept details, signal exit `11`.
- Dependencies & integration role: Validates isolation and parallel reporting across multiple audit plugin instances.
- Risks: Interleaving order may vary if runtime changes logging sequencing.
- Study notes: Good reference for per-plugin prefix scoping in multiplexed runs.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_with_suspend.conversation`
- Purpose: Expected conversation transcript metadata with suspend/resume scenario.
- Important symbols/configuration: `Question count: 2`, prompts `Reason:` and `Secret reason:`, timeouts `120`, `msg_type=2/5`.
- Dependencies & integration role: Fixture for conversation API question contract.
- Risks: Timeout/type constants are protocol-sensitive.
- Study notes: `msg_type=5` likely hidden/secret input channel.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_with_suspend.stderr`
- Purpose: Asserts no stderr in suspend/resume conversation flow.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion fixture.
- Risks: Any warning noise breaks comparison.
- Study notes: Useful sanity check for clean interactive handling.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_with_suspend.stdout`
- Purpose: User-facing stdout when prompting reason and handling suspend/resume.
- Important symbols/configuration: Prompt line for `('/bin/whoami',)`, suspend signal `SIGTSTP`, resume `SIGCONT`.
- Dependencies & integration role: Validates terminal interaction hooks around process suspension.
- Risks: Signal name rendering is platform-sensitive.
- Study notes: Confirms plugin lifecycle continues after resume.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_with_suspend.stored`
- Purpose: Persisted reason log content for suspend/resume path.
- Important symbols/configuration: Logged command, public reason, hidden reason.
- Dependencies & integration role: Verifies durable storage side effect from conversation plugin.
- Risks: Sensitive content handling; hidden reason is stored in plaintext in this test fixture.
- Study notes: Same schema reused in non-suspend variant for consistency testing.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_without_suspend.conversation`
- Purpose: Conversation metadata for normal (no suspend) reason collection.
- Important symbols/configuration: Same 2-question definition, timeout `120`, `msg_type=2/5`.
- Dependencies & integration role: Baseline comparison to suspend variant.
- Risks: Duplication can drift if one fixture is updated without the other.
- Study notes: Confirms suspend behavior is additive, not changing question contract.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_without_suspend.stderr`
- Purpose: Confirms no stderr for normal conversation flow.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion in regression harness.
- Risks: Any extra debug noise becomes test failure.
- Study notes: Paired with stdout+stored fixtures for full-path validation.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_without_suspend.stdout`
- Purpose: Prompt-only stdout fixture for normal reason collection.
- Important symbols/configuration: Prompt references tuple-form command `('/bin/whoami',)`.
- Dependencies & integration role: Validates minimal console output when no signals occur.
- Risks: String formatting differences (tuple repr) are brittle.
- Study notes: No suspend/resume lines should appear.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_reason_log_without_suspend.stored`
- Purpose: Expected persisted reason data without suspend.
- Important symbols/configuration: Same three lines as suspend version.
- Dependencies & integration role: Ensures persistence logic independent of job-control events.
- Risks: Plaintext secret storage in fixture may mask desired redaction behavior.
- Study notes: Good candidate for future security-oriented tests.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_user_interrupts.conv`
- Purpose: Conversation fixture for interrupted/timeout interaction path.
- Important symbols/configuration: Declares `Question count: 2` but only `Question 0` shown.
- Dependencies & integration role: Used to drive partial prompt sequence before interruption.
- Risks: Count/content mismatch may be intentional but can confuse maintenance.
- Study notes: `.conv` mirrors `.conversation` variant; likely compatibility alias.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_user_interrupts.conversation`
- Purpose: Same interrupted-flow conversation contract in `.conversation` extension.
- Important symbols/configuration: Same partial listing (count 2, first question only).
- Dependencies & integration role: Alternate fixture name used by test harness path conventions.
- Risks: Duplication drift across `.conv` and `.conversation`.
- Study notes: Verify harness selection order when both files exist.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_user_interrupts.stderr`
- Purpose: Expected timeout/error message for unanswered prompt.
- Important symbols/configuration: `You did not answer in time`.
- Dependencies & integration role: Validates user-interrupt/timeout handling path.
- Risks: Message wording/localization changes can break test.
- Study notes: Indicates interruption is modeled as timeout, not explicit signal text.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_conversation_plugin_user_interrupts.stdout`
- Purpose: Prompt output preceding timeout.
- Important symbols/configuration: Same reason prompt for `('/bin/whoami',)`.
- Dependencies & integration role: Ensures prompt is emitted before timeout failure.
- Risks: Prompt formatting drift.
- Study notes: Combined with stderr shows partial interaction transcript.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_c_calls@diag.log`
- Purpose: Diagnostic log of C-extension calls triggered by Python debugging example.
- Important symbols/configuration: `sudo.debug(DEBUG.ERROR/INFO)`, `LogHandler.emit`, `sudo.options_as_dict`.
- Dependencies & integration role: Verifies Python-to-C bridge instrumentation in diag mode.
- Risks: Function call ordering may vary by logging internals.
- Study notes: Confirms option parsing returns key/value tuples.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_c_calls@info.log`
- Purpose: Info-level trace including Python call sites that invoke C functions.
- Important symbols/configuration: Source locations (`example_debugging.py:58/63/85`, `logging/__init__.py`), same C APIs as diag log.
- Dependencies & integration role: Validates richer callsite-aware debug output.
- Risks: Line-number fragility when source changes.
- Study notes: Useful for mapping plugin methods to underlying C API hooks.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_load@diag.log`
- Purpose: Loader lifecycle diagnostics for Python plugin module.
- Important symbols/configuration: Module import path, `sys.path` extension, `Deinit` callback.
- Dependencies & integration role: Ensures load/unload lifecycle hooks execute and are logged.
- Risks: Environment-dependent import-path text.
- Study notes: Confirms explicit deinitialization coverage in tests.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_plugin@err.log`
- Purpose: Error-level plugin and Python logging output fixture.
- Important symbols/configuration: One plugin error debug message + one Python logging error message.
- Dependencies & integration role: Validates error-level filtering/propagation.
- Risks: If log level thresholds change, one or both lines may disappear.
- Study notes: Minimal signal for log integration correctness.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_plugin@info.log`
- Purpose: Info-level debug fixture with source-context prefaces.
- Important symbols/configuration: `__init__` and `logging.handle` callsite tags; includes ERROR and INFO messages.
- Dependencies & integration role: Checks that info verbosity includes both levels and callsite metadata.
- Risks: Source line changes break stable fixtures.
- Study notes: Demonstrates unified formatting for plugin debug vs Python logging.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_py_calls@diag.log`
- Purpose: Diagnostic log for Python-level constructor call tracing.
- Important symbols/configuration: `DebugDemoPlugin.__init__`, arguments map (`plugin_options`, `settings.debug_flags`, `plugin_path`, `version=1.0`), returned object.
- Dependencies & integration role: Verifies py-call tracing infra captures ctor input/output.
- Risks: Temporary path segment in `debug_flags` can vary if not normalized.
- Study notes: Good snapshot of plugin initialization contract fields.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_py_calls@info.log`
- Purpose: Info-level Python call tracing plus unimplemented callback notices.
- Important symbols/configuration: Same ctor trace + messages `function 'log_*' is not implemented`.
- Dependencies & integration role: Validates default behavior for optional IO callback methods.
- Risks: Method list may change with API evolution.
- Study notes: Useful checklist of optional IO hooks in plugin interface.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_debugging_sudo_cb@info.log`
- Purpose: Fixture for sudo callback behavior when no command executes.
- Important symbols/configuration: `Skipping close call, because there was no command run`.
- Dependencies & integration role: Tests guard condition around close callback dispatch.
- Risks: Edge-case message wording instability.
- Study notes: Confirms no-op close path is intentional.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_group_plugin_is_able_to_debug.log`
- Purpose: Trace for group plugin constructor/query debugability.
- Important symbols/configuration: `SudoGroupPlugin.__init__`, `query(user, group, passwd tuple)`, return `0`.
- Dependencies & integration role: Ensures group plugin API entrypoints are invoked and traceable.
- Risks: Hardcoded passwd tuple shape may change across platforms.
- Study notes: Return `0` indicates successful group query decision path in this fixture.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log.stderr`
- Purpose: Asserts no stderr for normal IO plugin command logging.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion partner for stdout/stored logs.
- Risks: Any incidental warnings will break test.
- Study notes: Confirms happy-path silence on stderr.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log.stdout`
- Purpose: Expected startup stdout from example IO plugin.
- Important symbols/configuration: Log destination path `/tmp/.../sudo.log`.
- Dependencies & integration role: Verifies plugin announces active log file path.
- Risks: Temp path pattern normalization needed in harness.
- Study notes: Path output links runtime stdout to `.stored` file assertions.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log.stored`
- Purpose: Canonical persisted IO event sequence for one command run.
- Important symbols/configuration: Lifecycle markers, `EXEC`, `STD IN/OUT/ERR`, `SUSPEND`, `WINSIZE`, `TTY IN/OUT`, `CLOSE Command returned 1`.
- Dependencies & integration role: Core fixture for IO callback coverage.
- Risks: Ordering assumptions are strict; callback timing changes can regress tests.
- Study notes: Comprehensive map of expected IO plugin callback surface.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log_multiple.stderr`
- Purpose: Stderr fixture for IO plugin count limit breach.
- Important symbols/configuration: Limit text `more than 8 ... IO plugins`.
- Dependencies & integration role: Validates loader cap for IO plugin class.
- Risks: Limit/message coupling.
- Study notes: Mirrors audit/approval limit tests for consistency.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log_multiple.stdout`
- Purpose: Stdout fixture proving two IO plugins each announce separate log paths.
- Important symbols/configuration: Two distinct `/tmp/.../sudo.log` lines.
- Dependencies & integration role: Confirms multi-plugin initialization before event logging.
- Risks: Path suffixes (`XXXXXX2`) may depend on harness temp-dir behavior.
- Study notes: Pair with `multiple1.stored` and `multiple2.stored` for per-plugin isolation.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log_multiple1.stored`
- Purpose: Stored IO events for plugin instance 1 in multi-plugin run.
- Important symbols/configuration: Command `id --help`, runas `0`, plugin-1-specific I/O payloads, signals and winsize.
- Dependencies & integration role: Validates per-instance state separation.
- Risks: Event content is synthetic; real-world divergences may not be represented.
- Study notes: Compare against `multiple2` to confirm no cross-contamination.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_command_log_multiple2.stored`
- Purpose: Stored IO events for plugin instance 2.
- Important symbols/configuration: Command `whoami`, runas `1`, different payloads, signal `SIGSTOP`, close code `2`.
- Dependencies & integration role: Exercises divergent command metadata across concurrent plugin instances.
- Risks: Signal semantics may differ by platform/job-control behavior.
- Study notes: Strong fixture for ensuring instance-local command context.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_failed_to_start_command.stderr`
- Purpose: Confirms no stderr despite command-start failure being logged elsewhere.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Ensures failure is captured in plugin stored log, not stderr.
- Risks: If core sudo emits stderr for this case later, fixture will fail.
- Study notes: Highlights separation between plugin log channel and process stderr.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_failed_to_start_command.stdout`
- Purpose: Startup stdout for failed-to-exec scenario.
- Important symbols/configuration: Log path announcement.
- Dependencies & integration role: Ensures plugin still initializes prior to exec failure.
- Risks: Same temp-path normalization concern.
- Study notes: Use with `.stored` to confirm failure lifecycle is complete.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_failed_to_start_command.stored`
- Purpose: Stored lifecycle when `execve` fails.
- Important symbols/configuration: `EXEC cmd`, resolved command path, close reason `Failed to execute... EPERM`.
- Dependencies & integration role: Validates error callback/close-path logging.
- Risks: Errno text/code mapping can vary (`EPERM` stability assumed).
- Study notes: Confirms plugin is destroyed cleanly after startup failure.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_fails_with_python_backtrace.stderr`
- Purpose: Expected stderr on plugin-construction failure.
- Important symbols/configuration: Error opening `/some/not/writable/directory/sudo.log`, errno `2`.
- Dependencies & integration role: Validates loader surfaces constructor exceptions.
- Risks: Filesystem errno may differ if path semantics change.
- Study notes: Shows user-visible summarized failure before traceback details.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_fails_with_python_backtrace.stdout`
- Purpose: Stdout fixture containing printed traceback for plugin init crash.
- Important symbols/configuration: Announces target log path, traceback frames in `example_io_plugin.py` lines `64` and `134`, failing `open(..., "a")`.
- Dependencies & integration role: Ensures debug/diagnostic traceback emission path works.
- Risks: Source line numbers are fragile.
- Study notes: Useful for validating backtrace readability and frame order.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_version_display.stderr`
- Purpose: Asserts no stderr in IO plugin version mode.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion for clean version output.
- Risks: Any incidental loader warning breaks fixture.
- Study notes: Paired with stdout/stored for full version-display behavior.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_version_display.stdout`
- Purpose: Short version-display output fixture.
- Important symbols/configuration: Log path announcement + `Python Example IO Plugin version: 1.0`.
- Dependencies & integration role: Validates plugin’s human-readable version method.
- Risks: Version string drift.
- Study notes: Does not include full loader identity line (covered by separate fixture).

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_version_display.stored`
- Purpose: Stored lifecycle during version-only execution.
- Important symbols/configuration: Only `Plugin STARTED` and `Plugin DESTROYED`.
- Dependencies & integration role: Confirms no command callbacks fired in version mode.
- Risks: Additional callbacks would indicate behavioral regression.
- Study notes: Minimal lifecycle baseline fixture.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_io_plugin_version_display_full.stdout`
- Purpose: Full version-display fixture including loader identity.
- Important symbols/configuration: API/class/module line `Python io plugin (API 1.0): SudoIOPlugin ...`, version `1.0`.
- Dependencies & integration role: Ensures verbose version mode prints framework metadata.
- Risks: Case/style changes (`io plugin`) are strict.
- Study notes: Complements short version output test.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_accepted_execution.stderr`
- Purpose: Confirms no stderr for accepted policy execution.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion for successful policy path.
- Risks: Unexpected warnings cause regression.
- Study notes: Outcome details are in stdout fixture.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_accepted_execution.stdout`
- Purpose: Accepted-execution result fixture.
- Important symbols/configuration: `exit_status 3`.
- Dependencies & integration role: Validates policy plugin allows command and return code is reported.
- Risks: Exit status formatting/string exactness.
- Study notes: Useful sanity check that execution actually occurred.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_denied_execution.stderr`
- Purpose: Denial message fixture for policy rejection.
- Important symbols/configuration: `You are not allowed to run this command!`
- Dependencies & integration role: Verifies user-facing rejection from policy plugin.
- Risks: Localization/wrapping differences.
- Study notes: Pair with empty stdout to confirm no execution output.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_denied_execution.stdout`
- Purpose: Asserts no stdout when command is denied.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative output assertion for deny path.
- Risks: Any informational banner would break comparison.
- Study notes: Clean separation: denial reason emitted on stderr only.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_failed_execution.stderr`
- Purpose: Failure message when command allowed but exec fails.
- Important symbols/configuration: `execve ... 2 (ENOENT)`.
- Dependencies & integration role: Tests policy-accepted but runtime execution-error path.
- Risks: Errno mapping text may vary by platform/toolchain.
- Study notes: Distinct from denial; indicates attempted execution.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_failed_execution.stdout`
- Purpose: Asserts no stdout in failed-exec path.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Keeps failure channel on stderr.
- Risks: Any stdout leakage breaks fixture.
- Study notes: Minimal but useful for channel separation.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_list.stderr`
- Purpose: Confirms list-mode emits no stderr.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Negative assertion for policy `list`/`verbose list`.
- Risks: Debug noise sensitivity.
- Study notes: All meaningful content expected on stdout.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_list.stdout`
- Purpose: Golden output for policy listing scenarios.
- Important symbols/configuration: Scenario headers (`minimal`, `with user`, `with allowed/denied program`, `verbose`), allowed commands `id, whoami`, user `testuser`, command checks for `/bin/id` and `/bin/passwd`.
- Dependencies & integration role: Validates policy plugin list/verbose decision messaging.
- Risks: Spacing/trailing spaces and scenario delimiters are brittle.
- Study notes: Good matrix for checking option-dependent output differences.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_validate_invalidate.log`
- Purpose: Trace fixture for policy plugin validation lifecycle methods.
- Important symbols/configuration: Constructor args include module/class/version; `validate()` then `invalidate(1)` and `invalidate(0)`, all returning `None`.
- Dependencies & integration role: Ensures policy callbacks are invoked with expected signatures.
- Risks: API contract changes (arg types/count) can invalidate fixture.
- Study notes: Demonstrates both invalidate states are tested explicitly.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_version_display.stderr`
- Purpose: No-stderr assertion for policy version command.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Baseline cleanliness check.
- Risks: Loader warnings can break test.
- Study notes: Complement to short/full stdout fixtures.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_version_display.stdout`
- Purpose: Short version output fixture for policy plugin.
- Important symbols/configuration: `Python Example Policy Plugin version: 1.0`.
- Dependencies & integration role: Validates plugin-defined version string.
- Risks: Version text drift.
- Study notes: No API/class line in this variant.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_example_policy_plugin_version_display_full.stdout`
- Purpose: Full policy version-display fixture.
- Important symbols/configuration: Loader identity `Python policy plugin (API 1.0): SudoPolicyPlugin ...`, version `1.0`.
- Dependencies & integration role: Ensures verbose metadata output path.
- Risks: Class/module path formatting sensitivity.
- Study notes: Mirrors IO/audit full-version patterns.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_missing_classname.stderr`
- Purpose: Loader error fixture for missing `ClassName` option.
- Important symbols/configuration: Explicit instruction to use `ClassName` in `sudo.conf`, lists `Possible plugins: ConstructErrorPlugin, ErrorMsgPlugin`.
- Dependencies & integration role: Validates discoverability/helpfulness of configuration errors.
- Risks: Plugin enumeration order might vary if module contents change.
- Study notes: Indicates loader can introspect candidate classes.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_missing_classname.stdout`
- Purpose: Asserts no stdout on missing-classname load failure.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Failure messaging confined to stderr.
- Risks: Any stdout banner breaks fixture.
- Study notes: Standard negative-output partner for loader error tests.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_missing_path.stderr`
- Purpose: Loader error fixture for missing `ModulePath`.
- Important symbols/configuration: Guidance to set `ModulePath` in `sudo.conf`; final `Failed during loading plugin class`.
- Dependencies & integration role: Tests required config validation before import attempt.
- Risks: Error wording consistency.
- Study notes: Complements missing-classname case.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_missing_path.stdout`
- Purpose: No-stdout fixture for missing-path failure.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Confirms error channel behavior.
- Risks: Non-error stdout noise breaks test.
- Study notes: Minimal but important regression guard.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_not_owned_by_root.stderr`
- Purpose: Security check fixture for module file ownership enforcement.
- Important symbols/configuration: `must be owned by uid 0`.
- Dependencies & integration role: Validates hardening check in Python plugin loader.
- Risks: Ownership checks can vary in non-root test environments if not mocked.
- Study notes: Key security gate test.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_not_owned_by_root.stdout`
- Purpose: No-stdout assertion for ownership failure.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Ensures strict failure path uses stderr only.
- Risks: Any extra output breaks fixture.
- Study notes: Pair directly with security error message test.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_wrong_classname.stderr`
- Purpose: Loader error fixture for misspelled class selection.
- Important symbols/configuration: `Failed to find plugin class 'MispelledPluginName'`.
- Dependencies & integration role: Tests class lookup failure reporting.
- Risks: Typo in expected token is intentional and must remain exact.
- Study notes: Good check of config-validation diagnostics.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_wrong_classname.stdout`
- Purpose: No-stdout assertion for wrong-classname failure.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Confirms stderr-only error reporting.
- Risks: Output channel drift.
- Study notes: Standard partner fixture.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_wrong_path.stderr`
- Purpose: Loader error fixture for invalid module path/import.
- Important symbols/configuration: `No module named 'wrong_path'`.
- Dependencies & integration role: Verifies Python import errors are surfaced through loader.
- Risks: Import system wording may vary across Python versions.
- Study notes: Distinct from missing-path (configured but invalid).

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_fails_wrong_path.stdout`
- Purpose: No-stdout assertion for wrong-path import failure.
- Important symbols/configuration: Empty file.
- Dependencies & integration role: Keeps error path deterministic.
- Risks: Any stdout preamble breaks fixture.
- Study notes: Combined with stderr gives full negative case.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_loading_succeeds_with_missing_classname.stdout`
- Purpose: Success fixture when class name omitted but auto-resolved.
- Important symbols/configuration: `Python io plugin (API 1.0): DebugDemoPlugin ...`.
- Dependencies & integration role: Demonstrates fallback class discovery path can succeed.
- Risks: If module exports multiple viable classes, auto-pick behavior may become ambiguous.
- Study notes: Contrast this with missing-classname failure case where ambiguity exists.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_multiple_approval_plugin_and_arguments.stderr`
- Purpose: Stderr fixture for approval plugin count limit.
- Important symbols/configuration: Limit text `more than 8 ... approval plugins`.
- Dependencies & integration role: Guardrail test for approval plugin loader.
- Risks: Constant/message coupling.
- Study notes: Parallel to audit/IO limit coverage.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_multiple_approval_plugin_and_arguments.stdout`
- Purpose: Rich trace fixture for two approval plugins, args propagation, version checks, and check callbacks.
- Important symbols/configuration: Instance IDs `(APPROVAL 1/2)`, `plugin_options` (`ModulePath`, `ClassName`, `Id`), `settings`, `submit_argv`, `submit_optind=3`, `user_env`, `user_info`, `version=1.22`, `Show version` args `(0)/(1)`, `Check` args with cmd info tuple, destructor messages.
- Dependencies & integration role: Validates multi-instance approval plugin construction, per-instance config injection, callback invocation order, and teardown.
- Risks: JSON-like pretty-print formatting and tuple ordering are brittle.
- Study notes: Best single fixture for understanding approval plugin constructor contract.

### `sources/base-system/sudo/plugins/python/regress/testdata/check_python_plugins_do_not_affect_each_other.stdout`
- Purpose: Isolation fixture proving one plugin’s `PATH` mutation does not leak to another.
- Important symbols/configuration: `PATH before: []`, then per-plugin set values (`path_for_first_plugin`, `path_for_second_plugin`).
- Dependencies & integration role: Verifies plugin runtime isolation (likely interpreter/env scoping) across loads.
- Risks: Environment bootstrap differences could make initial PATH non-empty if harness changes.
- Study notes: Critical regression test for cross-plugin side effects.

