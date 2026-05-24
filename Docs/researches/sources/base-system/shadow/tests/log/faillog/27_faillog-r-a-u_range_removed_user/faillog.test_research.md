# Research: sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/faillog.test

Source group: `group-006397-080d542e529f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config.txt`

- **Purpose**: Declares preconditions for this test scenario.
- **Important symbols/config**:  
  - `user foo exists, UID 1000` indicates at least one known account baseline for deterministic UID-range behavior.
- **Dependencies**: Relies on test harness/parser that reads these scenario notes (not shown here).
- **Integration role**: Serves as human/automation context for the associated `faillog.test`.
- **Risks**: Only documents `foo`, while test script also operates on `bar`; potential drift between declared and actual prerequisites.
- **Study notes**: Treat this as lightweight fixture metadata, not executable setup.

---

## `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/faillog.test`

- **Purpose**: Validates `faillog` cleanup/report behavior when users in a UID range are removed from passwd/shadow and `faillog -a -r -u 40-2000` is executed.
- **Important symbols/configuration**:
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure trap: `trap '...FAILURE...restore_config' 0` ensures cleanup on any exit.
  - Test flow:
    1. Reset `/var/log/faillog` to empty.
    2. Trigger failed login attempts via `./login.exp foo` and `./login.exp bar`.
    3. Remove `foo` and `bar` entries from `/etc/passwd` and `/etc/shadow`.
    4. Run `faillog -a -r -u 40-2000`.
    5. Restore passwd/shadow from backup.
    6. Capture `faillog -a` output and compare truncated user-list columns with golden file `data/faillog.list`.
- **Dependencies**:
  - System tools: `faillog`, `sed`, `cp`, `mv`, `cut`, `diff`.
  - Writable system files: `/etc/passwd`, `/etc/shadow`, `/var/log/faillog`.
  - Expect script: `login.exp`.
  - Expected output fixture: `data/faillog.list`.
- **Integration role**: End-to-end regression test in shadow’s faillog suite; checks behavior across authentication failure generation, account deletion, range-based removal, and output verification.
- **Risks**:
  - High system impact: directly edits `/etc/passwd` and `/etc/shadow`; unsafe outside isolated test environments.
  - Comment/message mismatch: says “Remove user bar…” but code removes both `foo` and `bar`.
  - `mv tmp/passwd tmp/shadow /etc` assumes atomic recovery path and stable permissions.
  - Column-truncation assertion (`cut -c-28`) may hide formatting regressions outside first 28 chars.
- **Study notes**:
  - Core assertion is indirect: validates resulting listed accounts, not low-level faillog file structure.
  - UID range (`40-2000`) likely targets normal user IDs and excludes many system accounts.

---

## `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/login.exp`

- **Purpose**: Generates failed login records for a specified user to populate `/var/log/faillog`.
- **Important symbols/configuration**:
  - Optional argument: user defaults to `foo` if not provided.
  - Uses `/bin/bash`, sends `login <user>`, then intentionally submits bad password `badpass`.
  - Timeout/error handling via `expect_after default { ... exit 1 }`.
- **Dependencies**:
  - `expect` runtime.
  - Interactive `login` command behavior (`Password:` prompt, return to `login:` on failure).
  - Root-like shell prompt expectation `# ` after spawn.
- **Integration role**: Fixture driver called by `faillog.test` to create deterministic failed-auth entries for multiple usernames (`foo`, `bar`).
- **Risks**:
  - Prompt coupling (`expect "# "`) can fail in non-root/nonstandard prompt environments.
  - Tight timeouts (`2` then `5`) may be flaky on slow systems.
  - Hardcoded prompt strings (`Password:`, `login:`) may break under localization or PAM/login variations.
- **Study notes**:
  - This script tests logging side effects, not authentication correctness.
  - The emitted `send_user` message is diagnostic only and not consumed by assertions.

