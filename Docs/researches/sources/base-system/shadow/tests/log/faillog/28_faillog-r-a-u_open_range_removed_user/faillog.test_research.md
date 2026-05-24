# Research: sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/faillog.test

Source group: `group-006401-66177490a81f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config.txt`
- **Purpose**: Declares test precondition: user `foo` must exist with UID `1000`.
- **Important symbols/config**: Single fixture line, effectively an environment contract for the test harness.
- **Dependencies**: Assumes user-management state is prepared externally (likely by surrounding shadow test framework).
- **Integration role**: Supplies baseline identity mapping so `faillog -u -1000` range logic has a known upper bound target.
- **Risks**: If `foo` is missing or UID differs, test behavior and expected output can drift or fail non-deterministically.
- **Study notes**: Treat this file as authoritative setup metadata; compare with runtime edits in `faillog.test` to understand intentional user removal scenarios.

### `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/faillog.test`
- **Purpose**: End-to-end regression test for `faillog` behavior when removing records in an open UID range (`-u -1000`) while related users are removed from passwd/shadow.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config` / `restore_config` / `change_config`: shared harness lifecycle hooks.
  - `trap ... restore_config`: cleanup on failure/success path.
  - `faillog -a -r -u -1000`: key operation under test.
  - Output check: `cut -c-28` + `diff` against `data/faillog.list`.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - External tools: `faillog`, `sed`, `diff`, `cut`, `cp`, `mv`.
  - `login.exp` helper (Expect), writable `/var/log/faillog`, and permission to edit `/etc/passwd` and `/etc/shadow` (root context).
- **Integration role**: Verifies shadow’s logging tool semantics under account-deletion edge cases, guarding against regressions in UID-range deletion/reporting.
- **Risks**:
  - High system impact if run outside isolated test env: directly edits `/etc/passwd` and `/etc/shadow`.
  - Comment/action mismatch: message says “Remove user bar...” but script deletes both `foo` and `bar`.
  - Explicitly does **not** restore `/var/log/faillog`; can leak state between tests if harness isolation is weak.
  - Format-fragile assertion (`cut -c-28`) depends on stable column width.
- **Study notes**:
  - Sequence matters: create failed login entries first, then remove account records, then run `faillog -r`.
  - Focus analysis on how `faillog` handles log entries whose usernames no longer resolve in account databases.

### `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/login.exp`
- **Purpose**: Generates failed login attempts for a specified user (`foo` default), populating `/var/log/faillog`.
- **Important symbols/configuration**:
  - Argument handling via `$argc` / `$argv`.
  - `expect_after default { ... exit 1 }`: global failure handler.
  - Spawns `/bin/bash`, runs `login $user`, sends fixed bad password `badpass`.
  - Timeouts set to `2` then `5` seconds (second assignment is effective final timeout).
- **Dependencies**:
  - `expect` runtime.
  - System `login` prompt strings (`Password:`, `login:`) must match expected locale/output.
- **Integration role**: Test data generator used by `faillog.test` to ensure faillog records exist before deletion/report checks.
- **Risks**:
  - Prompt matching is brittle across localization or PAM/login message changes.
  - Duplicate timeout assignment suggests minor script hygiene issue.
  - Assumes shell prompt `# ` after spawning bash; environment variation could break initial `expect`.
- **Study notes**:
  - This helper is intentionally minimal and deterministic: one failed attempt per invocation.
  - Useful to inspect alongside PAM/login configuration if failures are intermittent.

