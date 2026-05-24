# Research: sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/newusers.test

Source group: `group-005387-788c1d707e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config.txt`

### Purpose
Defines initial local account state for this failure test fixture: a single group entry (`foo`, GID `1000`).

### Important symbols/configuration
- `group foo, GID 1000`
  - Minimal precondition data consumed by the surrounding test harness (`save_config` / `change_config`) to prepare `/etc/group` and related files.

### Dependencies
- Indirectly depends on the common test config machinery sourced in `newusers.test` (`../../../common/config.sh`) to apply this fixture.

### Integration role
- Acts as baseline system state before `newusers` is invoked under forced rename failure conditions.

### Risks
- Sparse fixture content means coverage is narrow: only scenarios consistent with this simple pre-state are validated.

### Study notes
- Useful to pair with the `config/etc/*` expected files checked later in the test to understand full before/after invariants.

---

## `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/newusers.test`

### Purpose
Verifies that `newusers` correctly reports and handles a failure when writing `/etc/passwd` (specifically rename failure), returning exit status `1` and leaving account databases unchanged.

### Important symbols/configuration
- `set -e`: fail fast on unexpected command errors.
- `save_config` / `change_config` / `restore_config`: lifecycle hooks for temporary system file mutation.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on abnormal path.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Invocation under test:
  - `newusers data/newusers.list 2>tmp/newusers.err`
- Assertions:
  - Exit code must be `"1"`.
  - `tmp/newusers.err` must match golden `data/newusers.err` (`diff -au`).
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match expected snapshots via `compare_file.pl`.

### Dependencies
- Shell libs: `../../../common/config.sh`, `../../../common/log.sh`.
- Failure injector shared object: `../../../common/rename_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Fixture/expected data: `data/newusers.list`, `data/newusers.err`, `config/etc/*`.
- System tool under test: `newusers`.

### Integration role
- Part of `shadow` failure-regression suite for `newusers`.
- Confirms atomicity/error-path behavior: failure to commit passwd update should not corrupt or partially update account files.

### Risks
- Relies on `LD_PRELOAD`; behavior can vary if environment/toolchain restricts preload.
- Strict stderr diff can be brittle if message wording/localization changes.
- Uses real `/etc/*` paths, so isolation quality depends on harness correctness.

### Study notes
- The `&& exit 1 || { status=$?; }` pattern intentionally fails test if `newusers` unexpectedly succeeds.
- Final `trap '' 0` disables cleanup trap after explicit success cleanup, avoiding double restore.

