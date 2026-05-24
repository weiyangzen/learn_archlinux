# Research: sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/faillog.test

Source group: `group-006317-237371e63513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config.txt`
- **Purpose**: Declares preconditions for the test scenario: user `foo` must already exist with UID `1000`.
- **Important symbols/config**:
  - `user foo exists, UID 1000`: test harness-readable requirement statement.
- **Dependencies**:
  - External test setup/parser that reads `config.txt` and enforces account state.
- **Integration role**:
  - Provides deterministic account mapping so `faillog` output lines align with expected fixture data.
- **Risks**:
  - If `foo` is missing or has a different UID, offsets/indexing in `/var/log/faillog` may not match expectations, causing false failures.
- **Study notes**:
  - `faillog` historically keys entries by UID slot; fixed UID requirements are critical for reproducibility.

### FILE: `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/faillog.test`
- **Purpose**: End-to-end test verifying `faillog` reports multiple failed login entries (for `foo`, `bar`, `baz`) from `/var/log/faillog`.
- **Important symbols/config**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness functions.
  - `save_config` / `restore_config` / `change_config`: environment mutation lifecycle.
  - `trap '... restore_config' 0`: cleanup+status-on-exit guard.
  - `> /var/log/faillog`: force fresh log file for deterministic run.
  - `cut -c-28 ...` + `diff -au data/faillog.list ...`: normalizes output and compares to golden list.
- **Dependencies**:
  - Shell utilities: `cut`, `diff`, `cat`, `rm`.
  - Shadow tooling: `faillog`, `login`.
  - Local helper script: `./login.exp`.
  - Writable `/var/log/faillog` and proper privileges.
- **Integration role**:
  - Connects login failure generation (`login.exp`) with reporting validation (`faillog`), acting as an integration test across PAM/login logging and shadow user tools.
- **Risks**:
  - **Host-impacting side effect**: explicitly does **not** restore `/var/log/faillog`; can contaminate system state.
  - Output-format brittleness: `cut -c-28` assumes stable column formatting/localization.
  - Environment sensitivity: requires prompt/TTY/login behavior compatible with expect script timing.
- **Study notes**:
  - Good example of “golden output” testing with light normalization.
  - Cleanup logic is robust for config, but intentionally asymmetric for faillog file lifecycle.

### FILE: `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/login.exp`
- **Purpose**: Automates a failed `login` attempt for a given username to generate faillog entries.
- **Important symbols/config**:
  - Arg handling: default user `foo`, optional `argv[0]`.
  - `set timeout` and `expect_after default { ... exit 1 }`: global failure behavior.
  - `spawn /bin/bash` then `send "login $user\r"`: drives interactive login from a shell.
  - Expects `"Password: "`, sends fixed bad password `badpass`, then expects return to `"login: "`.
- **Dependencies**:
  - `expect` runtime.
  - `/bin/bash`, `login` program and interactive prompt strings.
- **Integration role**:
  - Reusable failure-event generator used by the shell test to create multiple user entries in `/var/log/faillog`.
- **Risks**:
  - Prompt-string fragility (`"# "`, `"Password: "`, `"login: "`) across distros/locales/config.
  - Timing fragility despite small `sleep`; slow systems may still race timeout.
  - Duplicate `timeout/expect_after` blocks suggest potential maintenance drift (second assignment overrides first timeout).
- **Study notes**:
  - Minimal deterministic interaction pattern for negative-auth testing.
  - Candidate for hardening via regex prompt matching and locale pinning.

