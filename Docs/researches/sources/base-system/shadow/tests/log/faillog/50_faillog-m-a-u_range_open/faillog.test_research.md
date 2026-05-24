# Research: sources/base-system/shadow/tests/log/faillog/50_faillog-m-a-u_range_open/faillog.test

Source group: `group-006488-f4b46d084a3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt`
- **Purpose:** Declares the precondition for this test case: user `foo` must exist with UID `1000`.
- **Important symbols/configuration:** Single fixture statement (`user foo exists, UID 1000`) that likely drives test environment setup/validation.
- **Dependencies:** Consumed by the surrounding test harness (not shown here), not by shell directly.
- **Integration role:** Anchors UID-based expectations in `faillog.test`, especially around `-u 1001-` open-ended UID range behavior.
- **Risks:** If `foo` does not exist or has a different UID, assertions about which records are reset/retained can become misleading.
- **Study notes:** This fixture implies UID boundary testing: `foo` at 1000 should be outside `1001-`.

### `faillog.test`
- **Purpose:** End-to-end regression test for `faillog -m 10 -a -u 1001-`, validating behavior with an open UID range and removed/restored passwd entries.
- **Important symbols/configuration:**
  - `set -e` for fail-fast.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`, and `log_start/log_status`.
  - Trap: `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup on exit.
  - Creates fresh `/var/log/faillog`, triggers failed logins for `foo`, `bar`, `baz`, runs `faillog -m 10 -a -u 1001-`, then compares output list with golden data.
- **Dependencies:** `faillog`, system files (`/etc/passwd`, `/etc/shadow`, `/var/log/faillog`), `expect` script `login.exp`, `diff`, `cut`, `sed`, root privileges.
- **Integration role:** Validates shadow/faillog logging and reset semantics when user database entries are temporarily removed, then partially restored.
- **Risks:**
  - Directly edits `/etc/passwd` and `/etc/shadow`; dangerous outside isolated test environments.
  - `sed -e '/^(foo|bar|baz):/d'` may be non-portable/incorrect under BRE sed (no `-E`), potentially failing to delete intended lines.
  - Intentionally does not restore `/var/log/faillog`; can pollute host state if isolation is weak.
  - Timing sensitivity (`sleep 1`) and interactive login behavior can cause flakiness.
- **Study notes:** Core check is username list extraction (`cut -c-28`) and diff against fixture; this checks report membership more than full numeric field correctness.

### `login.exp`
- **Purpose:** Automates one failed `login` attempt for a selected username to generate faillog entries.
- **Important symbols/configuration:**
  - Accepts optional username arg; defaults to `foo`.
  - `timeout` set (2 then 5), `expect_after default` fails test on unexpected interaction.
  - Spawns `/bin/bash`, runs `login $user`, sends `badpass`, expects return to `login:` prompt, exits.
- **Dependencies:** `expect` interpreter, `/bin/bash`, `login` command/prompt format (`Password:`, `login:`).
- **Integration role:** Event generator used by `faillog.test` to create failed-authentication records for multiple users (`foo`, `bar`, `baz`).
- **Risks:**
  - Prompt-string coupling makes it locale/PAM/message-format sensitive.
  - Very short timing (`sleep 0.1`) may be brittle on slow systems.
  - Assumes shell prompt `# ` after spawning bash (privileged/root-like environment).
- **Study notes:** Test logic depends on predictable TTY dialogue; any distro-specific login prompt changes can break it without changing faillog behavior.

