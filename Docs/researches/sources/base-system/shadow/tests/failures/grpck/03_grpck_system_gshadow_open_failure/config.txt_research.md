# Research: sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/config.txt

Source group: `group-005331-1cb6cacd1473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/config.txt`

### Purpose
Defines minimal test account database input for this failure scenario: one group entry (`foo`, GID `1000`).

### Important symbols/configuration
- `group foo, GID 1000`
  - Indicates the test fixture must contain at least one valid group so `grpck` has real data to process before/while hitting the forced `/etc/gshadow` open failure.

### Dependencies
- Consumed indirectly by the test harness via `save_config` / `change_config` (from shared test scripts), which likely materialize this declarative config into `/etc/group` and related files.

### Integration role
- Fixture seed for `grpck.test`; keeps functional input simple so failure behavior is attributable to injected I/O failure, not malformed group data.

### Risks
- Very narrow fixture coverage (single group) may miss multi-entry edge cases.
- Format semantics depend on harness parser; parser changes could silently alter generated files.

### Study notes
- Verify how this declarative line maps into `config/etc/group` and `config/etc/gshadow` during `change_config`.
- Check whether additional fixture lines are needed for broader regression confidence.

---

## FILE: `sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/grpck.test`

### Purpose
Validates that `grpck` reports an error and exits with code `3` when system `/etc/gshadow` cannot be opened for read/write.

### Important symbols/configuration
- `set -e`: fail-fast shell behavior.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness utilities (config mutation, logging, status handling).
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on premature exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
  - Forces open failure specifically for `/etc/gshadow`.
- Assertion points:
  - Command must fail (`grpck ... && exit 1 || status=$?`).
  - Exit status must be `3`.
  - `stderr` must match golden file `data/grpck.err`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must remain unchanged (`compare_file.pl`).

### Dependencies
- Shared harness scripts: `common/config.sh`, `common/log.sh`.
- Fault injector shared object: `common/open_RDWR_failure.so`.
- Comparator script: `common/compare_file.pl`.
- Golden output: `data/grpck.err`.
- Runtime tool under test: `grpck`.

### Integration role
- Negative-path regression in Shadow’s `grpck` failure suite, specifically for system `gshadow` open errors.
- Confirms both user-visible behavior (message + exit code) and non-destructive behavior (no file mutation).

### Risks
- Hardcoded expected exit code (`3`) can break if upstream exit-code contract changes.
- Full `diff` against stderr is brittle to wording/localization changes.
- Depends on dynamic linker behavior (`LD_PRELOAD`); environment restrictions could invalidate test.
- Assumes access/visibility of `/etc/*` test-managed files in harness context.

### Study notes
- Compare with sibling `grpck` failure tests to confirm consistent exit-code taxonomy.
- Inspect `open_RDWR_failure.so` to understand exact syscall interception and whether only `open`/`openat` are covered.
- Confirm whether stderr golden file is locale-stable or requires locale forcing in harness.

