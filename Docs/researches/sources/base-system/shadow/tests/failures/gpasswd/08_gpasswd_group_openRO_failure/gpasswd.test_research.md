# Research: sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/gpasswd.test

Source group: `group-005244-491477b7fdec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/config.txt`

### Purpose
Defines minimal test fixture identity data for the failure scenario: a single group entry used as the `gpasswd` target.

### Important symbols / configuration
- `group foo, GID 1000`
  - Declares group `foo` with deterministic GID for test setup.

### Dependencies
- Consumed by the surrounding test harness (`save_config` / `change_config`) to materialize `/etc/group` and related files before running `gpasswd.test`.

### Integration role
- Provides stable, minimal input state so the test specifically exercises open failure handling, not group lookup/creation complexity.

### Risks
- Very minimal fixture: if harness expectations change (extra required users/groups), this file may become insufficient.
- Hardcoded group name (`foo`) must match the command in `gpasswd.test`.

### Study notes
- This file is data-only; behavior is determined by harness scripts and injected failure mechanics in the test file.


## `sources/base-system/shadow/tests/failures/gpasswd/08_gpasswd_group_openRO_failure/gpasswd.test`

### Purpose
Validates that `gpasswd -M root foo` fails correctly when `/etc/group` cannot be opened for write (simulated as read-only/open failure), and that no account database files are modified.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failures.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit trap marks failure and restores config unless cleared at end.
- `LD_PRELOAD=../../../common/open_RDONLY_failure.so`
- `FAILURE_PATH=/etc/group`
  - Fault injection: forces open failure behavior for `/etc/group`.
- Expected exit status:
  - Captures nonzero `gpasswd` exit in `status`, asserts `status == 1`.
- Error assertion:
  - `diff -au data/gpasswd.err tmp/gpasswd.err` requires exact stderr match.
- Integrity checks:
  - `compare_file.pl` validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared harness/logging:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Failure injection shared object:
  - `../../../common/open_RDONLY_failure.so`
- File comparator utility:
  - `../../../common/compare_file.pl`
- Golden stderr fixture:
  - `data/gpasswd.err`

### Integration role
- Part of shadow’s negative/failure test suite for `gpasswd`.
- Confirms robust error reporting and transactional safety under filesystem write/open failure conditions.

### Risks
- Brittle stderr diff: minor wording/localization changes can fail test despite correct behavior.
- Assumes exit code `1` specifically; implementation changes to error code mapping would require fixture update.
- Relies on `LD_PRELOAD`; environments restricting preload/injection may break test portability.

### Study notes
- Pattern demonstrates strong failure-path testing:
  1. Inject deterministic syscall-level fault.
  2. Assert exit code and human-visible error.
  3. Assert zero unintended state mutation across all relevant auth files.
- Trap pattern is intentional: default to failure unless success path explicitly clears trap.

