# Research: sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/faillog.test

Source group: `group-006393-b899f12dac81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config.txt`

- **Purpose**: Declares the precondition for this test scenario: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line (`user foo exists, UID 1000`) likely consumed by the test harness or used as human-readable setup metadata.
- **Dependencies**: System account database state (`/etc/passwd`, `/etc/shadow`) must contain `foo` with the expected UID.
- **Integration role**: Anchors the test case semantics for `faillog -r -u <range>` behavior when a formerly valid user is removed.
- **Risks**: If `foo` is missing or UID differs, downstream assertions become misleading (failures may reflect setup drift, not `faillog` behavior).
- **Study notes**: Treat this as a strict fixture contract; verify account creation mechanics in surrounding harness before interpreting test failures.

## `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/faillog.test`

- **Purpose**: End-to-end regression test for `faillog -r -u 40-2000` against a removed user entry, validating that stale faillog records are cleared.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - Harness hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`, `save_config`, `restore_config`, `change_config`, `log_start`, `log_status`.
  - Trap on exit: marks failure and restores config unless test reaches explicit success path.
  - Range under test: `faillog -r -u 40-2000`.
  - Validation artifact: `cut -c-28 tmp/faillog.out` compared to `data/faillog.list`.
- **Dependencies**:
  - Requires root/system-level mutation of `/etc/passwd`, `/etc/shadow`, and `/var/log/faillog`.
  - Requires `faillog`, `sed`, `diff`, shell utilities, and companion `login.exp`.
  - Assumes `tmp/` and `data/faillog.list` exist in test layout.
- **Integration role**:
  - Creates a failed login event (`login.exp foo`) to populate faillog.
  - Temporarily removes `foo` from account databases.
  - Runs ranged cleanup and restores account files.
  - Confirms final faillog listing matches expected baseline.
- **Risks**:
  - Direct edits to `/etc/passwd`/`/etc/shadow` are high impact if interruption occurs outside trap handling.
  - `/var/log/faillog` is explicitly recreated and “will not be restored”; can affect host state if not sandboxed.
  - Test output parsing via fixed-width `cut -c-28` is format-fragile across faillog output changes.
- **Study notes**:
  - Core behavior target is interaction between UID-range deletion and orphaned faillog records.
  - Look at `data/faillog.list` to understand expected post-cleanup visibility.
  - Review harness recovery guarantees in `common/config.sh` for safety assumptions.

## `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/login.exp`

- **Purpose**: Deterministically generate a failed login attempt for a target user (`foo` by default), creating a faillog entry.
- **Important symbols/configuration**:
  - Optional CLI arg sets `user`; default `"foo"`.
  - `expect_after default` + timeout enforces fail-fast behavior.
  - Spawns `/bin/bash`, runs `login $user`, sends bad password `badpass`, expects return to `login:` prompt.
- **Dependencies**:
  - `expect` interpreter and system `login` command behavior.
  - Shell prompt expectation `"# "` implies root-like interactive shell context.
- **Integration role**:
  - Called by `faillog.test` before user removal to ensure there is an entry to remove.
  - Provides controlled negative-auth event without needing valid credentials.
- **Risks**:
  - Prompt matching (`"# "`) and login prompt text are environment/locale dependent.
  - Tight timeouts (`2`/`5` seconds) can cause flakiness on slow CI hosts.
- **Study notes**:
  - This script validates only that a failed login cycle occurs, not detailed auth outcomes.
  - If flakiness appears, first inspect prompt/login text assumptions before suspecting `faillog` logic.

