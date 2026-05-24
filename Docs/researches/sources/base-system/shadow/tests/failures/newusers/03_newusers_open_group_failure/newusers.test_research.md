# Research: sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/newusers.test

Source group: `group-005379-55442fd3ebce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config.txt`

- **Purpose**: Minimal test fixture content for group state in this failure scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000` defines a single group entry used by the test setup.
- **Dependencies**:
  - Consumed indirectly by the shared test setup flow (`change_config`/fixture-loading logic from common test helpers).
- **Integration role**:
  - Provides deterministic baseline group data before `newusers` is invoked under injected failure conditions.
- **Risks**:
  - Format is fixture-specific and may be tightly coupled to helper parsing rules.
  - Any parser/fixture format drift can break this test silently or early.
- **Study notes**:
  - Verify how `config.txt` is consumed in `../../../common/config.sh` to confirm exact mapping into `/etc/group`.

### FILE: `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/newusers.test`

- **Purpose**: Regression/failure test ensuring `newusers` reports an error and avoids file modifications when `/etc/group` cannot be opened.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/mutate/rollback lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure status on exit.
  - `LD_PRELOAD=.../open_RDWR_failure.so` with `FAILURE_PATH=/etc/group`: fault injection hook.
  - Expects exit status `1`.
  - Validates stderr via `diff -au data/newusers.err tmp/newusers.err`.
  - Verifies no changes to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.
- **Dependencies**:
  - Shared helpers: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Fault injector: `../../../common/open_RDWR_failure.so`.
  - Local fixtures: `data/newusers.list`, `data/newusers.err`, `config/etc/*`.
  - System binary: `newusers`.
- **Integration role**:
  - Negative-path test in Shadow’s `newusers` failure suite; checks diagnostics + non-destructive behavior under I/O failure.
- **Risks**:
  - Hard-coded expected status (`1`) may break if exit-code policy changes.
  - Exact stderr diff is brittle to wording/localization changes.
  - Relies on `LD_PRELOAD` behavior and dynamic linking compatibility.
  - Uses real `/etc/*` paths in test flow; requires robust isolation and privileges.
- **Study notes**:
  - Review `open_RDWR_failure.so` to confirm failure timing/errno.
  - Inspect `data/newusers.err` for expected diagnostic contract.
  - Inspect `data/newusers.list` to understand attempted account/group operations during failure path.

