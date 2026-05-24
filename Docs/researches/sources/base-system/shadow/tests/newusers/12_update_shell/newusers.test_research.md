# Research: sources/base-system/shadow/tests/newusers/12_update_shell/newusers.test

Source group: `group-006642-262f20c747f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/12_update_shell/config.txt`
- **Purpose**: Declares the precondition fixture for this test case: user `foo` already exists and has password `fooPass`.
- **Important symbols/configuration**: Single scenario statement, no executable logic.
- **Dependencies**: Consumed indirectly by the test harness/config setup scripts (likely via `change_config` in shared test helpers).
- **Integration role**: Defines initial account state so `newusers` is tested in **update-existing-user** mode (specifically shell update), not user creation.
- **Risks**: If fixture parsing in shared helpers changes, this plain-text contract can silently drift from actual setup.
- **Study notes**: Verify where `config.txt` is parsed in `tests/common/*` to confirm exact mapping to `/etc/passwd` and `/etc/shadow` seed state.

### `sources/base-system/shadow/tests/newusers/12_update_shell/newusers.test`
- **Purpose**: End-to-end regression test asserting `newusers` can update shell information for an existing user while leaving unrelated account databases consistent.
- **Important symbols/configuration**:
  - `set -e`: fail fast on any command error.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared environment/setup and logging functions.
  - `log_start`, `log_status`: structured test lifecycle logging.
  - `save_config` / `restore_config`: snapshot and rollback of system account files.
  - `trap '...; restore_config' 0`: cleanup and failure logging on exit.
  - `change_config`: applies test fixture before running `newusers`.
  - `newusers data/newusers.list`: operation under test.
  - `compare_file.pl` checks expected vs actual for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - External command: `newusers`.
  - Local fixtures: `data/newusers.list`, `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.
  - Shared Perl comparator: `../../common/compare_file.pl`.
  - Shared shell libs: `../../common/config.sh`, `../../common/log.sh`.
- **Integration role**: Part of shadow suite coverage for `newusers`; validates cross-file consistency after account modification, not only passwd-shell field changes.
- **Risks**:
  - Uses real `/etc/*` paths, so correctness depends on isolation provided by harness (`change_config`/`save_config`).
  - Trap on `0` (EXIT) logs failure by default; requires explicit success path to reset trap, which is done here but fragile if script is edited.
  - Relative paths and `cd $(dirname $0)` assume stable invocation layout.
- **Study notes**:
  - Inspect `data/newusers.list` to see exact shell transition being asserted.
  - Confirm whether comparator enforces byte-identical files or normalized comparison (affects portability across environments).

