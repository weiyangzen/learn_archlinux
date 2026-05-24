# Research: sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/gpasswd.test

Source group: `group-005232-0b9c16079322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config.txt`
- **Purpose**: Declares minimal test fixture state for group data: a single group entry `foo` with GID `1000`.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: target group expected by the test scenario.
- **Dependencies**:
  - Consumed indirectly by test harness setup (`change_config`/fixture population in shared scripts).
- **Integration role**:
  - Provides deterministic baseline so `gpasswd -d foo users` has a valid group target before injected failure.
- **Risks**:
  - Very minimal fixture; if harness expects additional users/group members, failures may become ambiguous.
- **Study notes**:
  - This file is intentionally tiny: the failure under test is file-open failure, not group semantics.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/gpasswd.test`
- **Purpose**: Verifies `gpasswd` reports failure correctly when `/etc/group` cannot be opened for read/write during `-d` operation.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `restore_config` / `change_config`: shared harness lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Fault injection:
    - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
    - `FAILURE_PATH=/etc/group`
  - Command under test: `gpasswd -d foo users`.
  - Expected exit status: `1`.
  - Expected stderr: compared via `diff -au data/gpasswd.err tmp/gpasswd.err`.
  - Postcondition checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` to ensure no unintended mutation.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared injector library: `open_RDWR_failure.so`.
  - Shared comparator: `../../../common/compare_file.pl`.
  - Baseline fixture files under `config/etc/*` and expected output `data/gpasswd.err`.
- **Integration role**:
  - Part of failure-path regression suite for `shadow` tools; validates error handling, exit code contract, and atomicity/no-write guarantees under I/O failure.
- **Risks**:
  - Environment-sensitive due to `LD_PRELOAD` and hardcoded `/etc/*` paths.
  - Exact stderr diff can be brittle across localization/message wording changes.
  - Uses `users` literal as member argument; behavior depends on parser path reaching open failure first (which this test enforces via injected failure).
- **Study notes**:
  - Core assertion pattern is three-part: command fails, message matches, system files unchanged.
  - Clearing trap (`trap '' 0`) at end prevents false failure logging after successful cleanup.

