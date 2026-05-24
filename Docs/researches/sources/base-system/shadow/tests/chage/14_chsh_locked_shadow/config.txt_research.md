# Research: sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/config.txt

Source group: `group-004587-b5ff206e0e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/chage.test`

### Purpose
Regression/behavior test for `chage` when `/etc/shadow` is already lock-file locked. It verifies that `chage` fails safely, returns expected status, prints expected diagnostics, and does not modify account databases.

### Important symbols and configuration
- `set -e`: fail fast on unexpected command errors.
- `cd $(dirname $0)`: run relative to test directory.
- Shared test harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging/harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Cleanup trap:
  - `trap '... restore_config; rm -f /etc/shadow.lock' 0`
- Lock simulation:
  - `touch /etc/shadow.lock`
- Main invocation under test:
  - `chage -I 12 bin 2>tmp/usage.out`
- Assertions:
  - exit status must be `1`
  - stderr must match golden file `data/usage.out` via `diff -au`
  - `/etc/{passwd,group,shadow,gshadow}` unchanged via `../../common/compare_file.pl`

### Dependencies
- Shell environment with permissions to manipulate `/etc` test copies and lock file path.
- Test framework helpers in `tests/common/`.
- Golden output fixture `data/usage.out`.
- Perl script `compare_file.pl`.
- `chage` binary behavior consistent with shadow suite expectations.

### Integration role
Part of shadow’s `chage` test matrix, specifically lock-handling/error-path validation. It complements functional tests by ensuring safe failure semantics and data-file integrity under lock contention.

### Risks / fragility
- Test assumes lock semantics based on `/etc/shadow.lock` presence; implementation changes could alter behavior/messages.
- `set -e` mixed with `cmd && exit 1 || { status=$?; }` is intentional but brittle if shell behavior differs.
- Strict full-message diff can fail on harmless wording/format changes (localization or minor text edits).
- Trap logs `FAILURE` by default and is neutralized only at end; premature exits rely on trap cleanup correctness.

### Study notes
- Naming inconsistency: directory includes `chsh` (`14_chsh_locked_shadow`) but test targets `chage`.
- Core expected contract here:
  1. lock exists,
  2. `chage` returns `1`,
  3. emits usage/error text,
  4. leaves account DB files untouched.
- To understand full intent, compare with sibling `chage` lock tests and inspect `data/usage.out` fixture.

---

## `sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/config.txt`

### Purpose
Empty placeholder config file for this test case directory.

### Important symbols and configuration
- No content; no direct parameters defined.

### Dependencies
- None intrinsic. May exist only because the test harness expects/permits per-test config artifacts.

### Integration role
Likely structural/organizational (keeps test directory layout consistent with other cases that do use `config.txt`).

### Risks / fragility
- Low technical risk.
- Potential confusion for maintainers since file is present but unused.

### Study notes
- Confirm in `tests/common/config.sh` whether empty `config.txt` is conditionally read or ignored.
- If unused everywhere for this case, could be documented or removed for clarity (subject to suite conventions).

