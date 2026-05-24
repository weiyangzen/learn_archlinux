# Research: sources/base-system/util-linux/tests/expected/runuser/options-whitelist-environment

Source group: `group-009368-928371c571d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/runuser/options-preserve-environment`
- **Purpose**: Golden expected output for a `runuser` test case validating `--preserve-environment` behavior.
- **Important symbols/configuration**:
  - `"<root home dir>"`: placeholder token, likely substituted/normalized by test harness to avoid host-specific absolute paths.
  - `nowhere`: expected value of a user/environment-derived field after command execution.
- **Dependencies**:
  - Test harness that compares command stdout to this fixture.
  - Environment setup in the corresponding test script (not shown), including HOME and another env variable producing `nowhere`.
- **Integration role**:
  - Acts as a strict regression oracle: if environment-preservation semantics change, this file mismatch should fail the test.
- **Risks**:
  - Placeholder handling (`<root home dir>`) is brittle if normalization rules change.
  - Whitespace/newline sensitivity can cause false negatives in diff-based checks.
- **Study notes**:
  - Locate the paired test driver under `tests/` to map each output line to specific env vars.
  - Confirm whether `nowhere` comes from inherited env vs synthesized default behavior.

### FILE: `sources/base-system/util-linux/tests/expected/runuser/options-whitelist-environment`
- **Purpose**: Golden expected output for a `runuser` test case validating environment allowlisting (`--whitelist-environment`).
- **Important symbols/configuration**:
  - `CLEARED`: indicates default environment reset behavior occurred.
  - `foo`: indicates allowlisted variable/value survived clearing.
- **Dependencies**:
  - Matching test script that preloads env vars and invokes `runuser` with whitelist options.
  - Output comparison mechanism in util-linux test framework.
- **Integration role**:
  - Verifies selective environment retention contract; guards against regressions in env sanitization logic.
- **Risks**:
  - Ambiguity if `CLEARED` is literal output vs semantic marker from helper script.
  - Locale/shell differences could alter formatting if test command is not fully controlled.
- **Study notes**:
  - Compare with non-whitelist and preserve-environment expected files to derive exact precedence rules.
  - Check whether whitelist behavior is affected by PAM/login-shell mode in adjacent tests.

