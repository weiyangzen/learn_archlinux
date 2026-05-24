# Research: sources/base-system/shadow/tests/newusers/15_update_new-home/newusers.test

Source group: `group-006654-be68acb61de7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/config.txt`
- **Purpose**: Declares precondition test state: user `foo` already exists and has password `fooPass`.
- **Important symbols/config**: Natural-language fixture line only; no key/value syntax in this file.
- **Dependencies**: Consumed by surrounding test harness/config helpers (likely `save_config`/`change_config` flow in common scripts), not directly executable.
- **Integration role**: Documents/defines baseline identity state before `newusers` update behavior is exercised.
- **Risks**:  
  - Ambiguous machine-parsing if harness expects strict format elsewhere.  
  - Password fixture in plain text (acceptable in test fixtures, but sensitive if reused outside isolated test env).
- **Study notes**: Treat this as fixture metadata; actual enforcement likely occurs in shared test setup scripts, not here.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/newusers.test`
- **Purpose**: Verifies `newusers` can update an existing user’s home directory and create that directory with expected contents/permissions.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Dual `trap ... 0` handlers for failure cleanup; second trap adds `/tmp/test-newusers` removal.
  - Executes `newusers data/newusers.list`.
  - Validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `../../common/compare_file.pl`.
  - Validates home dir content with `stat ... | sort > tmp/home_ls-a` and `diff` against `data/home_ls-a`.
- **Dependencies**:
  - System tools: `newusers`, `test`, `stat`, `sort`, `diff`, `rm`.
  - Test assets: `data/newusers.list`, `data/passwd`, `data/shadow`, `data/home_ls-a`, `config/etc/group`, `config/etc/gshadow`.
  - Requires writable `/tmp` and permission to modify account DB files (likely isolated test environment/chroot/container).
- **Integration role**: End-to-end regression test in Shadow’s `newusers` suite for update-path behavior (existing user, changed home).
- **Risks**:
  - Operates on `/etc/*` account files: dangerous outside isolated harness.
  - Fixed path `/tmp/test-newusers` can collide with parallel runs.
  - `stat` globbing on `.*` may include entries variably; stderr suppression hides some issues.
  - TODO indicates missing coverage: behavior of old home directory is not asserted.
- **Study notes**:
  - Sequence is: establish baseline -> run `newusers` -> verify DB files -> verify filesystem side effects.
  - Good candidate for extension: assert old home handling and idempotency/re-run behavior.

