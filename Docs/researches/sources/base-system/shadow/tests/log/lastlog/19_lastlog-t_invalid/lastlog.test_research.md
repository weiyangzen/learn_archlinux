# Research: sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/lastlog.test

Source group: `group-006574-a5de9293d207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config.txt`

- **Purpose**: Declares test precondition data: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Single requirement line `user foo exists, UID 1000`.
- **Dependencies**: Consumed by the shadow test harness/config tooling (not shown here), likely to ensure account state before running `lastlog.test`.
- **Integration role**: Provides deterministic fixture constraints so the `lastlog` invalid-argument test runs in a known user database state.
- **Risks**: Assumes UID/user availability and stable account namespace; collisions in shared test environments could cause setup failures.
- **Study notes**: Treat this as declarative metadata, not executable logic. Verify how `common/config.sh` parses and enforces this file when tracing failures.

## `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/lastlog.test`

- **Purpose**: Verifies `lastlog` rejects invalid `-t` ranges (`-2`) and returns expected failure behavior/message.
- **Important symbols/configuration**:
  - `set -e` for fail-fast shell execution.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Logging wrappers: `log_start`, `log_status`.
  - Error capture: `lastlog -t -2 2>tmp/lastlog.err`.
  - Assertions:
    - Exit status must be `1`.
    - stderr must match golden file `data/lastlog.err` via `diff -au`.
- **Dependencies**:
  - External command: `lastlog`.
  - Writable `/var/log/lastlog`, `tmp/` directory, and baseline file `data/lastlog.err`.
  - Common test framework scripts under `tests/common`.
- **Integration role**: Negative/validation coverage in the `lastlog` test suite; ensures CLI input validation and user-facing error output remain stable.
- **Risks**:
  - Test mutates real `/var/log/lastlog` and explicitly states it “will not be restored,” so it is environment-intrusive.
  - Golden stderr comparison can be brittle across localization/version wording changes.
  - Requires privileges/permissions suitable for writing `/var/log/lastlog`.
- **Study notes**:
  - Trap-on-exit pattern marks failure unless success path clears trap (`trap '' 0`), so cleanup semantics are intentional.
  - The `&& exit 1 || { status=$?; }` construct enforces that successful command execution is considered test failure.

