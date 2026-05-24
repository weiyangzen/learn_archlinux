# Research: sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/faillog.test

Source group: `group-006377-077f3a827d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt`
**Purpose**
- Declares precondition for this test scenario: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `user foo exists, UID 1000` is consumed by the surrounding shadow test harness (not shown here) as environment setup/validation input.

**Dependencies**
- Depends on harness logic that parses `config.txt` and ensures account state before running `faillog.test`.

**Integration role**
- Provides deterministic baseline so login attempts and faillog entries map to expected identities/UIDs.

**Risks**
- If parser semantics differ or UID/user already differ on host, test can fail for environment reasons rather than `faillog` behavior.

**Study notes**
- Treat as fixture metadata, not executable logic; correctness hinges on harness interpretation.

---

### `faillog.test`
**Purpose**
- End-to-end regression test for `faillog` output when one previously logged user (`bar`) is removed from `/etc/passwd` and `/etc/shadow`.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Uses lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/logging on abnormal exit.
- Reinitializes `/var/log/faillog` (`> /var/log/faillog`) to isolate test state.
- Runs `./login.exp` for `foo`, `bar`, `baz` to generate failed login entries.
- Deletes `bar` lines from `/etc/passwd` and `/etc/shadow` via in-place `sed`.
- Captures `faillog` output to `tmp/faillog.out`.
- Compares first 28 chars per line (`cut -c-28`) against golden file `data/faillog.list`.

**Dependencies**
- Requires root-level file/system account mutation permissions.
- Requires `expect` script `login.exp`, `faillog` utility, and expected data file `data/faillog.list`.
- Relies on host using `/var/log/faillog` and traditional passwd/shadow files.

**Integration role**
- Validates behavior across account database changes: `faillog` should still report entries, including for removed user identities (likely by UID fallback/formatting as expected by golden list).

**Risks**
- Direct edits to `/etc/passwd`, `/etc/shadow`, and `/var/log/faillog` are high-impact; failure before full restore could leave host altered.
- Assumes prompt/auth flow and `login` behavior are stable; environment variance can cause flakiness.
- Truncating to 28 chars may mask differences outside username column.

**Study notes**
- Core assertion is structural (`cut` + `diff`), focusing on listed identities rather than full timestamp/details.
- Cleanup is explicit at end plus trap; good pattern for destructive system tests.

---

### `login.exp`
**Purpose**
- Helper to induce one failed login attempt for a specified user, creating a faillog record.

**Important symbols/configuration**
- Argument handling: first arg is target user; defaults to `foo`.
- `expect_after default { ... FAIL ... }`: any unexpected interaction fails test quickly.
- Spawns `/bin/bash`, expects `# ` prompt (root shell assumption).
- Executes `login $user`, waits for `Password:`, sends `badpass`, expects return to `login:` prompt, then exits.

**Dependencies**
- Requires `expect` interpreter and system `login` command.
- Depends on shell prompt matching exactly `# ` and on login prompt strings (`Password:`, `login:`).

**Integration role**
- Reusable primitive called by `faillog.test` to seed faillog entries for multiple usernames (`foo`, `bar`, `baz`) before account deletion step.

**Risks**
- Prompt-string brittleness: locale/pam/login output differences can break matching.
- Tight timeouts (`2` then `5`) may fail under slow CI or loaded systems.
- Hardcoded bad password path only tests failed-auth logging path.

**Study notes**
- Script intentionally avoids successful auth; it is purely for generating failed login artifacts with minimal flow.

