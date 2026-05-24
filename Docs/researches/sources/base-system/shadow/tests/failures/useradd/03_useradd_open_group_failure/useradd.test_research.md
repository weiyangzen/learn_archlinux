# Research: sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/useradd.test

Source group: `group-005470-c21adefb0e3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/config.txt`

### Purpose
Defines initial group-state fixture data for this failure test case.

### Important symbols / configuration
- `group foo, GID 1000`
  - Declares a pre-existing group `foo` with numeric GID `1000`.
  - Likely consumed by shared test setup logic (`change_config`) to materialize `/etc/group` baseline.

### Dependencies
- Indirect dependency on test harness parsers in `tests/common` that interpret this config format.
- Coupled to expected `/etc/group` content comparisons in the paired `useradd.test`.

### Integration role
Acts as deterministic input so the `useradd` failure scenario starts from known account/group files before fault injection.

### Risks
- Format sensitivity: parser expectations are strict; minor syntax drift can invalidate setup.
- Semantic coupling: if default UID/GID allocation behavior changes upstream, this fixture may no longer represent the intended edge case.

### Study notes
- Verify how `config.txt` lines are translated into `config/etc/*` files in common setup scripts.
- Confirm whether `foo` group presence is essential for this specific failure mode or just baseline consistency.

---

## FILE: `sources/base-system/shadow/tests/failures/useradd/03_useradd_open_group_failure/useradd.test`

### Purpose
Validates that `useradd` properly fails when `/etc/group` cannot be opened for read-write and that no account database files are modified.

### Important symbols / configuration
- `set -e`: abort on unexpected command failure (except intentionally handled failure branch).
- `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - Injects syscall-level open failure behavior.
- `FAILURE_PATH=/etc/group`
  - Targets the injected failure specifically at `/etc/group`.
- Expected exit status: `10` (`test "$status" = "10"`).
- Expected stderr match:
  - `diff -au data/useradd.err tmp/useradd.err`
- State integrity checks:
  - `compare_file.pl` comparisons for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against pristine `config/etc/*`.

### Dependencies
- Shared harness scripts:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Fault-injection shared object: `open_RDWR_failure.so`
- Comparison utility: `../../../common/compare_file.pl`
- Golden stderr fixture: `data/useradd.err`

### Integration role
This is a negative-path regression test in shadow’s `useradd` failure suite, ensuring:
1. correct error propagation and status code,
2. stable diagnostic output,
3. transactional safety (no partial writes to account DB files).

### Risks
- Brittle stderr diff: message wording/localization changes can fail test without behavioral regression.
- Exit-code coupling: if internal error-code mapping changes, test may require update.
- `LD_PRELOAD` behavior can vary across environments/toolchains, making portability sensitive.

### Study notes
- The `trap` guarantees config restoration and logs failure on early exit; good pattern for destructive-system-file tests.
- The `&& exit 1 || { status=$?; }` construct intentionally captures failing `useradd` status while still enforcing failure if command unexpectedly succeeds.
- Useful template for testing other file-open failure points by changing `FAILURE_PATH`.

