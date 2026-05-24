# Research: sources/base-system/shadow/tests/log/faillog/17_faillog-t/faillog.test

Source group: `group-006358-73c01dadf430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config.txt`
- **Purpose**: Declares test precondition: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line, likely consumed by the surrounding shadow test harness.
- **Dependencies**: Depends on harness logic that parses `config.txt` and provisions/verifies accounts.
- **Integration role**: Ensures deterministic identity mapping before `faillog` behavior is exercised in companion scripts.
- **Risks**: If local UID allocation differs, test setup can fail or become non-reproducible.
- **Study notes**: Check how `common/config.sh` or higher-level runner interprets this file and whether UID pinning is mandatory across all environments.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/faillog.test`
- **Purpose**: End-to-end shell test validating `faillog -t 3` output filtering for recent failed logins.
- **Important symbols/configuration**:
  - `set -e`: immediate abort on command failure.
  - `log_start`, `log_status`, `save_config`, `change_config`, `restore_config`: harness lifecycle hooks from shared scripts.
  - `trap '... restore_config' 0`: cleanup + failure reporting on exit.
  - `> /var/log/faillog`: force empty log file at start.
  - `LD_PRELOAD=.../time_past.so PAST_DAYS=N`: synthetic time-shift for controlled failure timestamps.
  - `faillog -t 3`: target command under test; writes to `tmp/faillog.out`.
  - `cut -c-28` + `diff -au data/faillog.list ...`: assertion normalizes output to first 28 chars before compare.
- **Dependencies**:
  - Shared harness scripts under `../../../common/`.
  - Local `login.exp` expect script.
  - `time_past.so` preload library.
  - System binaries: `faillog`, `cut`, `diff`, shell utilities.
  - Writable `/var/log/faillog` and permissions for login attempts.
- **Integration role**: Connects account/login simulation with log filtering behavior; validates CLI output contract against golden data.
- **Risks**:
  - Test mutates real `/var/log/faillog` and explicitly notes it is not restored; isolation concerns on non-containerized runs.
  - Time manipulation via `LD_PRELOAD` can be environment-sensitive.
  - Output assertion (`cut -c-28`) may hide regressions outside truncated columns.
- **Study notes**:
  - Inspect `data/faillog.list` to confirm expected users and ordering semantics.
  - Review `common/log.sh` for exact pass/fail reporting behavior and trap handling edge cases.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/login.exp`
- **Purpose**: Automates one failed login attempt for a specified user (default `foo`) to generate faillog entries.
- **Important symbols/configuration**:
  - Argument parsing: `set user [lindex $argv 0]` fallback to `"foo"`.
  - `spawn /bin/bash` then `login -p $user`.
  - Waits for `"Password: "`, sends `"badpass"`, expects return to `"login: "`.
  - `expect_after default { ... exit 1 }`: fail-fast handler on unexpected output/timeouts.
  - Timeouts set twice (`2` then `5`), with later value effective.
- **Dependencies**:
  - `expect` runtime and system `login`.
  - Prompt assumptions: shell prompt `# ` and login prompt strings.
- **Integration role**: Provides deterministic failed-auth event generation for `faillog.test` scenarios (including time-shifted invocations).
- **Risks**:
  - Prompt/string matching is brittle across locales, PAM/login variants, and shell prompt customization.
  - Requires root-like context or suitable environment where `login` is callable in this way.
- **Study notes**:
  - Verify whether duplicated timeout blocks are intentional or legacy residue.
  - Confirm behavior under non-English locales; prompt literals may need locale control for portability.

