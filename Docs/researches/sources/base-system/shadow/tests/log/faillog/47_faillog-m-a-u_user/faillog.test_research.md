# Research: sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/faillog.test

Source group: `group-006476-02b27e204b16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config.txt`
- **Purpose**: Declares the test precondition: user `foo` must exist with `UID 1000`.
- **Important symbols/config**: Single requirement line (`user foo exists, UID 1000`).
- **Dependencies**: Depends on test harness reading this file to provision/validate environment.
- **Integration role**: Anchors the later `faillog -u 1000` operation to a known removed/restored account identity.
- **Risks**: If `foo` is missing or has a different UID, test semantics break or become misleading.
- **Study notes**: This file is effectively a fixture contract for deterministic UID-based faillog reset behavior.

### `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/faillog.test`
- **Purpose**: End-to-end regression test for `faillog -m 10 -a -u 1000` against a temporarily removed user account.
- **Important symbols/configuration**:
  - Sources shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Uses `save_config`/`change_config`/`restore_config` and a failure trap.
  - Explicitly recreates `/var/log/faillog` as empty (`> /var/log/faillog`) and notes it is not restored.
  - Simulates failed logins (`./login.exp foo|bar|baz`), removes `foo` from `/etc/passwd` and `/etc/shadow`, runs `faillog -m 10 -a -u 1000`, restores account files, and diffs normalized output against `data/faillog.list`.
- **Dependencies**:
  - `faillog`, `login`, `expect` script, coreutils (`cp`, `mv`, `sed`, `cut`, `diff`).
  - Root-level file mutation permissions for `/etc/passwd`, `/etc/shadow`, `/var/log/faillog`.
- **Integration role**: Validates shadow-utils logging behavior when acting on UID of a removed user, then observing post-restore listing consistency.
- **Risks**:
  - High system impact: edits real `/etc/passwd` and `/etc/shadow`; relies on cleanup path to avoid environment corruption.
  - `/var/log/faillog` is intentionally not restored, so test can leave persistent state.
  - Timing sensitivity (`sleep 2`) and dependence on login prompt behavior can cause flakiness.
- **Study notes**:
  - Test assertion is indirect: truncates `faillog` output columns (`cut -c-28`) before diff, so formatting and field-width assumptions matter.
  - Description string has grammar typo (“maximum number an removed user”), useful marker when mapping test lineage.

### `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/login.exp`
- **Purpose**: Helper to generate one failed login attempt for a target username.
- **Important symbols/configuration**:
  - Optional CLI arg selects user; defaults to `foo`.
  - `expect_after default` exits on mismatch/timeouts.
  - Spawns `/bin/bash`, expects `# ` prompt, runs `login $user`, sends password `badpass`, expects return to `login: `.
- **Dependencies**:
  - `expect` interpreter.
  - System `login` binary and interactive TTY behavior.
- **Integration role**: Produces failed-auth entries in `/var/log/faillog` consumed by the parent shell test.
- **Risks**:
  - Assumes shell prompt is exactly `# `; customized prompts can break matching.
  - Short timeouts may fail on slow CI/VM environments.
  - Duplicate timeout/`expect_after` blocks appear redundant and may indicate script drift.
- **Study notes**:
  - Minimal assertion scope: success means flow reached expected prompts, not deeper validation of account-specific failure counters.

