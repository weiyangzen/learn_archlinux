# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/chpasswd.test

Source group: `group-005202-e65761b484b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/chpasswd.test`

### Purpose
Negative test for `chpasswd -e` under PAM path: verifies `chpasswd` reports a failure and exits with status `1` when it cannot open `/etc/passwd` for write access.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failures.
- `log_start`, `log_status`: test lifecycle logging from shared test helpers.
- `save_config` / `change_config` / `restore_config`: fixture setup and teardown for account database files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on early exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/passwd`
  These force `open(..., O_RDWR, ...)` on `/etc/passwd` to fail.
- Validation points:
  - Captures stderr to `tmp/chpasswd.err`.
  - Asserts exit code is `1`.
  - `diff -au data/chpasswd.err tmp/chpasswd.err` checks expected error text.
  - `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`
- Shared tools/artifacts:
  - `../../../common/open_RDWR_failure.so`
  - `../../../common/compare_file.pl`
  - expected stderr fixture: `data/chpasswd.err`
- System binary under test: `chpasswd` with `-e`.

### Integration role
Part of the `shadow` failure-suite for PAM-backed `chpasswd`; specifically validates error handling and non-modification guarantees when passwd file open fails.

### Risks / fragility
- Depends on exact stderr output (`diff`), so wording/localization changes can break test.
- Requires functional `LD_PRELOAD`; may fail in restricted or non-glibc-like environments.
- Assumes deterministic exit code contract (`1`) for this failure class.
- Writes to real `/etc/*` paths in test environment; relies heavily on helper isolation.

### Study notes
- Pattern worth reusing: inject syscall-level failure with preload + `FAILURE_PATH`, then assert both user-facing error and database immutability.
- `set -e` + `cmd && exit 1 || { status=$?; }` is used to force capture of expected failure without aborting script.

---

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/config.txt`

### Purpose
Fixture declaration for test account/group baseline.

### Important symbols / configuration
- `group foo, GID 1000`: defines a test group entry used by the config helper pipeline.

### Dependencies
- Consumed by shared config machinery (`config.sh` helpers) during `save_config`/`change_config` setup.

### Integration role
Provides minimal deterministic identity data so post-test file comparisons are meaningful and stable.

### Risks / fragility
- Sparse fixture content means hidden dependence on defaults elsewhere; if parser/fixture semantics change, test setup may shift unexpectedly.

### Study notes
- This file is intentionally minimal; behavior under test is open failure path, not account-model complexity.

