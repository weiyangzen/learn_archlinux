# Research: sources/base-system/shadow/tests/grouptools/groupdel/08_groupdel_delete_group_error_no_group_parameter/groupdel.test

Source group: `group-006145-27a86502c22d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt`
### Purpose
Defines the minimal account/group fixture for this `groupdel` negative test case: calling `groupdel` with no group argument.

### Important Symbols / Configuration
- Commented credential hints:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Fixture statement: `user foo, in group users`.
- Implies baseline `/etc/{passwd,group,shadow,gshadow}` snapshots under `config/etc/*` should represent this state.

### Dependencies
- Consumed indirectly by shared test harness scripts (`change_config`, `save_config`, `restore_config`) that materialize fixture files for the test runtime.
- Coupled to expected file comparisons in `groupdel.test`.

### Integration Role
Acts as the scenario definition backing a regression test in `tests/grouptools/groupdel/...`: ensures “no CLI group parameter” path is tested against a known user/group baseline.

### Risks
- If fixture content diverges from expected `config/etc/*`, file-compare checks may fail for reasons unrelated to `groupdel` argument validation.
- Password comments may become stale documentation if test auth behavior changes.

### Study Notes
- This case is intentionally non-mutating: fixture is mostly to prove no system-account files change on argument error.
- Good candidate to compare with nearby `groupdel` tests that validate other exit codes.

---

## `groupdel.test`
### Purpose
Verifies `groupdel` fails correctly when invoked **without a group name**:
- Non-zero exit expected.
- Exact exit code expected: `2`.
- Expected stderr content must match golden file `data/groupdel.err`.
- No account database files should be modified.

### Important Symbols / Configuration
- `set -e`: fail-fast, with controlled exception around `groupdel`.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion pattern:
  ```sh
  groupdel 2>tmp/groupdel.err && exit 1 || { status=$?; }
  test "$status" = "2"
  diff -au data/groupdel.err tmp/groupdel.err
  ```
- Integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- System tool under test: `groupdel` (shadow suite binary in environment).
- Shared harness scripts and Perl comparator script.
- Golden stderr fixture: `data/groupdel.err`.
- Writable `tmp/` directory.

### Integration Role
Negative-argument validation test in shadow’s `groupdel` coverage. It enforces CLI contract and side-effect safety for malformed invocation.

### Risks
- Exit code `2` is implementation-specific; changes in `groupdel` argument parser could require fixture updates.
- Exact stderr diff is locale/text-fragile (wording or i18n changes can break test).
- Uses real `/etc/*` paths in test environment; correctness depends on harness sandboxing/remapping behavior.

### Study Notes
- The `&& exit 1 || { status=$?; }` idiom is used to assert command failure while still capturing status under `set -e`.
- Trap-on-exit cleanup pattern is central: success path disables trap via `trap '' 0` after explicit restore.
- This test complements mutating `groupdel` tests by locking down “error path must not alter account DBs.”

