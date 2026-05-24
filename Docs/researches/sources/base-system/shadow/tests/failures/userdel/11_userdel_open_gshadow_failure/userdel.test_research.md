# Research: sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/userdel.test

Source group: `group-005564-7fa0e21aaf54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/config.txt`

### Purpose
Defines minimal test fixture data for the failure scenario: a group entry for `foo` with `GID 1000`.

### Important symbols / configuration
- `group foo, GID 1000`: indicates test state includes a `foo` group, likely so `userdel foo` must process group-related files (`/etc/group`, `/etc/gshadow`).

### Dependencies
- Consumed by surrounding test harness scripts (`save_config`, `change_config`, file comparison helpers) that materialize `config/etc/*` fixtures.

### Integration role
- Provides deterministic initial account/group state for `userdel.test`.
- Ensures deletion path touches gshadow handling logic, making injected open failure meaningful.

### Risks
- Very sparse fixture: if harness expectations change (extra required entries), this can become brittle.
- Assumes naming alignment (`foo`) with test script operations.

### Study notes
- Confirm how `config.txt` is transformed into concrete `/etc/{passwd,group,shadow,gshadow}` fixture files by shared test tooling.
- Check whether `foo` also exists as user in generated passwd/shadow fixtures (implied, not shown here).

---

## FILE: `sources/base-system/shadow/tests/failures/userdel/11_userdel_open_gshadow_failure/userdel.test`

### Purpose
Validates that `userdel` correctly reports and aborts when `/etc/gshadow` cannot be opened for read/write during user deletion.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior (with explicit guarded command for expected failure).
- Shared test libs:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- `save_config` / `change_config` / `restore_config`: fixture lifecycle and cleanup.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees restoration on any exit path.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
- Expected command behavior:
  - `userdel foo` must fail.
  - Captured exit code must equal `10`.
  - stderr must match golden file `data/userdel.err`.
- Postcondition checks:
  - `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Runtime/tools: POSIX shell, `userdel`, `diff`, `cat`, Perl (`compare_file.pl`), preloadable shared object.
- Test infrastructure under `tests/common/` and golden data under `data/`.

### Integration role
- Negative-path regression test in Shadow’s failure suite for `userdel`.
- Enforces both error signaling (exit/status+message) and atomicity/no-partial-write guarantees across account DB files.

### Risks
- Exit code `10` and exact stderr diff are strict contracts; message wording or code refactors can break test even if behavior is acceptable.
- Relies on `LD_PRELOAD`; may fail in restricted environments (sanitizers, hardened loaders, static linking scenarios).
- Uses absolute path match `/etc/gshadow` in fault injector; path indirection/chroot changes could invalidate injection.

### Study notes
- Locate mapping of `userdel` exit code `10` in source to understand semantic intent.
- Review `open_RDWR_failure.so` implementation to confirm failure mode (errno injected, open variant intercepted).
- Check whether other `userdel` failure tests use same structure to infer suite-wide error-handling conventions.

