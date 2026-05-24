# Research: sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config.txt

Source group: `group-005411-06b7eee7248a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/config.txt`

### Purpose
Provides minimal test fixture data for the failure scenario by defining a single group entry:
`group foo, GID 1000`.

### Important symbols / configuration
- `foo` and `GID 1000` are the only explicit fixture values in this file.
- The file appears to be consumed indirectly by the test harness (`change_config`/`save_config` flow in `pwck.test`), not by direct parsing in this script.

### Dependencies
- Depends on surrounding test framework behavior in `../../../common/config.sh` to materialize this fixture into runtime files (likely `/etc/group` under test sandbox/chroot-like setup).

### Integration role
- Serves as baseline identity/group configuration to keep system account files in a known-good state while testing an unrelated passwd-open failure path.

### Risks
- Very sparse fixture: if harness assumptions change (required users/groups), this minimal config could become insufficient.
- Semantics of `group foo, GID 1000` rely on framework-specific format expectations (not visible here).

### Study notes
- To fully validate format and transformation, inspect how `change_config` ingests `config.txt` in `common/config.sh`.


## FILE: `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/pwck.test`

### Purpose
Negative test ensuring `pwck`:
1. reports an error when passwd file open fails, and
2. exits with status `3`,
without mutating account database files.

### Important symbols / configuration
- `set -e`: fail-fast for unexpected command failures.
- `LD_PRELOAD=../../../common/open_RDWR_failure.so`
- `FAILURE_PATH=data/passwd`
  - injects open/read-write failure specifically for `data/passwd`.
- Expected exit code: `test "$status" = "3"`.
- Golden stderr comparison: `diff -au data/pwck.err tmp/pwck.err`.
- Cleanup/safety:
  - `save_config`, `restore_config`
  - trap on EXIT: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - success path clears trap with `trap '' 0`.

### Dependencies
- Shared harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Failure injection shared object:
  - `../../../common/open_RDWR_failure.so`
- File comparison helper:
  - `../../../common/compare_file.pl`
- Expected output fixture:
  - `data/pwck.err`

### Integration role
- Part of `shadow` failure test suite for `pwck`.
- Validates robustness/error-reporting contract and non-destructive behavior under I/O failure conditions.
- Complements functional tests by asserting exact diagnostic output and post-run file integrity (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged).

### Risks
- Exit code and stderr text are strict; legitimate upstream message wording/status changes can cause brittle failures.
- Relies on LD_PRELOAD mechanics; environment/toolchain differences may affect injection reliability.
- `set -e` plus compound `&& exit 1 || { status=$?; }` is intentional but subtle; maintenance edits could accidentally change capture behavior.

### Study notes
- `pwck` failure code mapping (`3`) should be cross-checked against upstream `pwck` documentation/source.
- Review `open_RDWR_failure.so` implementation to confirm which syscalls/flags are intercepted and whether only target path failures are induced.


