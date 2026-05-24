# Research: sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/lastlog.test

Source group: `group-006568-a5118a68f923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/config.txt`

- **Purpose**: Declares a test precondition: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**:  
  - `user foo exists, UID 1000` (plain-text requirement likely parsed by surrounding test infra).
- **Dependencies**: Relies on external test harness support that can enforce/check user fixtures.
- **Integration role**: Provides environment contract for `17_lastlog-t` before `lastlog.test` runs.
- **Risks**: If UID/user mapping differs on host, test behavior/output may drift or fail.
- **Study notes**: Check how `config.txt` is interpreted in this test suite (fixture parser location), and whether other users (`bar`, `baz`) are provisioned elsewhere.

## `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/lastlog.test`

- **Purpose**: End-to-end test for `lastlog -t 3`, validating that only recent logins (within 3 days) are reported.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: environment mutation and cleanup flow.
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` for failure-safe restoration.
  - Resets `/var/log/lastlog` with `> /var/log/lastlog`.
  - Time-shifted logins via `LD_PRELOAD=.../time_past.so` and `PAST_DAYS`.
  - Assertion pipeline:
    - `lastlog -t 3 > tmp/lastlog.out`
    - `cut -d" " -f1` to extract first field (username)
    - `diff -au data/lastlog.list tmp/lastlog.list`
- **Dependencies**:
  - System commands: `lastlog`, `diff`, `cut`, shell.
  - Expect script `login.exp`.
  - Shared test helpers in `common/`.
  - Writable `/var/log/lastlog` and privilege context permitting login simulation.
- **Integration role**: Validates shadow-utils `lastlog` filtering logic under controlled synthetic login timestamps.
- **Risks**:
  - Directly truncates `/var/log/lastlog`; comment indicates it is not restored.
  - Field extraction with `cut -d" " -f1` is fragile with variable spacing.
  - Depends on login prompt conventions and account setup (`foo`, `bar`, `baz`).
- **Study notes**:
  - Verify expected `data/lastlog.list` content vs. injected offsets (`foo`=2 days, `bar`=now, `baz`=4 days).
  - Confirm why `/var/log/lastlog` is intentionally left unrestored and whether this is isolated by harness/containerization.

## `sources/base-system/shadow/tests/log/lastlog/17_lastlog-t/login.exp`

- **Purpose**: Automates a minimal login/logout sequence to create a `lastlog` entry for a target user.
- **Important symbols/configuration**:
  - Accepts optional username arg; defaults to `foo`.
  - `set timeout 2`: short interaction window.
  - `expect_after default { ... exit 1 }`: global failure handler.
  - Flow:
    - `spawn /bin/bash`
    - wait for root prompt `# `
    - `send "login -p -f $user\r"`
    - expect user prompt `$ `
    - `send "exit\r"`
- **Dependencies**:
  - `/usr/bin/expect`.
  - `login` command with `-p -f` behavior.
  - Specific shell prompt formats (`# ` and `$ `).
- **Integration role**: Helper invoked by `lastlog.test` to generate controlled login records (including time-shifted runs via `LD_PRELOAD` from caller).
- **Risks**:
  - Prompt matching is brittle across shell configs/locales.
  - `timeout 2` may be too strict on slow CI.
  - Assumes privilege context where forced login is allowed.
- **Study notes**:
  - Consider more robust prompt matching or explicit PS1 setup in spawned shell.
  - Confirm whether `LD_PRELOAD` from caller reliably affects `login` invocation path.

