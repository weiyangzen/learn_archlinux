# Research: sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config.txt

Source group: `group-005426-4a5f4f0c94d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/config.txt`

### Purpose
Defines minimal test-side account database input for this failure scenario: a single group entry (`foo`, GID `1000`).

### Important symbols / configuration
- `group foo, GID 1000`: fixture data consumed by shared test setup (`change_config`/`save_config` flow in the test script).

### Dependencies
- Indirectly depends on the common test harness parser/fixture loader from `../../../common/config.sh`.

### Integration role
Provides deterministic baseline `/etc/group` content so the pwck failure test can verify that unrelated account files remain unchanged after a write failure.

### Risks
- Very sparse fixture could miss edge behavior tied to larger/more complex group databases.
- If fixture format expectations change in harness scripts, this file may silently become invalid.

### Study notes
- This file is intentionally minimal; it supports isolation of `pwck -s` rename-failure behavior rather than broad data-validation coverage.

---

## FILE: `sources/base-system/shadow/tests/failures/pwck/07_pwck_sort_passwd_rename_failure/pwck.test`

### Purpose
Validates that `pwck -s` correctly reports and handles a passwd write/rename failure without corrupting account files.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command errors.
- Common harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Failure injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=tmp/passwd`
- Command under test:
  - `pwck -s tmp/passwd`
- Expected exit status:
  - `status` must equal `"5"`.
- Expected stderr:
  - `diff -au data/pwck.err tmp/pwck.err`
- Postconditions:
  - `tmp/passwd` unchanged (`diff -au data/passwd tmp/passwd`)
  - System account DB files unchanged via `compare_file.pl` checks for passwd/group/shadow/gshadow.

### Dependencies
- Shell environment with `sh`, `diff`, `cp`, `cat`, `test`.
- Shadow tool `pwck`.
- Shared test utilities:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/rename_failure.so`
  - `../../../common/compare_file.pl`
- Fixture files under local `data/` and generated `tmp/`.

### Integration role
This is a negative-path regression test in the shadow suite’s `failures/pwck` area. It ensures error propagation and state safety when atomic rename/write fails during passwd sorting.

### Risks
- Exit code assertion (`5`) is tightly coupled to current `pwck` error-code contract; behavior changes can break test even if handling remains acceptable.
- `LD_PRELOAD` interception can be sensitive to platform/libc/linker differences, creating portability flakiness.
- Trap on `EXIT` (`0`) assumes shell semantics consistently; unusual harness invocation may affect cleanup/logging.

### Study notes
- The core pattern is fault injection + invariants:
  1. Inject syscall-level failure on target path.
  2. Require specific non-zero status and error text.
  3. Confirm no persistent mutation in target or global account files.
- Useful reference for other durability/error-path tests in this suite.

