# Research: sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/gpasswd.test

Source group: `group-005996-4923deaeef84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config.txt`
- **Purpose**: Declares test preconditions for this scenario.
- **Important config**: `myuser` must exist and be an admin of group `users`.
- **Dependencies**: Consumed by surrounding test harness/config setup (`change_config`/fixture population in `gpasswd.test`).
- **Integration role**: Defines the account/group state that the Expect script relies on before running `gpasswd -A`.
- **Risks**: If fixture creation does not actually make `myuser` an admin of `users`, test meaning changes (permission-denied assertion may become ambiguous).
- **Study notes**: This file is intentionally minimal; semantics are in the harness and `gpasswd.exp`.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/gpasswd.exp`
- **Purpose**: Interactive test driver validating that running `gpasswd -A root <group>` as `myuser` yields `gpasswd: Permission denied.`
- **Important symbols/configuration**:
  - `set timeout 2`: very short timeout, makes prompt timing sensitive.
  - `expect_after default { ... FAIL ... }`: default failure handler.
  - Args: intended `<run_user> <group> <user_prompt>`.
  - Flow: `su` to user, verify via `whoami`, run `gpasswd -A`, expect denial, exit PASS.
- **Dependencies**:
  - `/usr/bin/expect`
  - `/bin/su`, shell prompt behavior, `whoami`, `gpasswd`
  - Correct credentials/config established externally.
- **Integration role**: Core behavioral check of command authorization path; called by `gpasswd.test`.
- **Risks / defects**:
  - **Likely argument indexing bug**: checks `argc != 3` but reads `user_prompt` via `lindex $argv 3` (4th arg). With 3 args, prompt becomes empty, so prompt waits may match immediately and reduce test validity/flakiness.
  - Comment `;# Not an admin` conflicts with fixture note that `myuser` is an admin; actual enforced condition seems “not permitted for this operation” (likely root-only path).
  - Tight timeout (`2s`) may cause nondeterministic failures under load.
- **Study notes**: Authorization assertion is anchored to exact stderr text; wording changes in upstream tool could break test even if behavior is still denial.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/gpasswd.test`
- **Purpose**: Shell harness that sets fixtures, runs `gpasswd.exp`, and validates no `/etc/*` auth database mutations occurred.
- **Important symbols/configuration**:
  - `set -e`: fail-fast.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run Expect test → compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.
  - Trap on exit: logs failure and restores config unless success path clears trap.
- **Dependencies**:
  - Common harness scripts/functions: `log_start`, `log_status`, `save_config`, `restore_config`, `change_config`.
  - `compare_file.pl` utility.
  - System files under `/etc`.
- **Integration role**: End-to-end regression test in shadow’s grouptools suite; validates both command rejection and state immutability.
- **Risks**:
  - Description string says “can be used by root…” while actual execution uses `myuser`; metadata mismatch can mislead triage.
  - Relies on exact fixture file snapshots; environment drift in test setup can produce false negatives.
  - Inherits `gpasswd.exp` arg-indexing issue, so pass/fail may not fully prove prompt synchronization behavior.
- **Study notes**: Strong postcondition checks (`passwd/group/shadow/gshadow` unchanged) make this test useful for detecting accidental side effects even when command fails.

