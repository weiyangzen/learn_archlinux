# Research: sources/base-system/shadow/tests/failures/gpasswd/01_gpasswd_group_open_failure/gpasswd.test

Source group: `group-005223-b8e4513b03ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/01_gpasswd_group_open_failure/config.txt`

### Purpose
Defines minimal test fixture data for group state: a `foo` group with GID `1000`.

### Important symbols / configuration
- `group foo, GID 1000`: likely consumed by shared test harness (`change_config`) to build `/etc/group` test content.

### Dependencies
- Indirectly depends on the common test framework that parses this config format and materializes system files.

### Integration role
- Serves as baseline input for the corresponding `gpasswd` failure test, ensuring target group `foo` exists before inducing open failure.

### Risks
- Very minimal fixture; if parser expectations change (format, separators), setup may silently fail and invalidate the test intent.

### Study notes
- This file alone does not express full account database state; actual generated `/etc/{passwd,group,shadow,gshadow}` likely comes from shared defaults plus this override.

---

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/01_gpasswd_group_open_failure/gpasswd.test`

### Purpose
Validates that `gpasswd -M root foo`:
1. fails with status `1` when `/etc/group` cannot be opened for read/write,  
2. emits expected error text, and  
3. does not modify account database files.

### Important symbols / configuration
- `set -e`: strict shell error handling.
- `save_config`, `change_config`, `restore_config`: harness lifecycle functions from `common/config.sh`.
- `log_start`, `log_status`: test logging from `common/log.sh`.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/group`
- Exit capture pattern:
  - `... gpasswd ... && exit 1 || { status=$?; }`
  - Ensures test fails if command unexpectedly succeeds.
- Assertions:
  - `test "$status" = "1"`
  - `diff -au data/gpasswd.err tmp/gpasswd.err`
  - `compare_file.pl` against all four files.

### Dependencies
- Shell runtime (`/bin/sh`), GNU/userland tools (`diff`, `cat`, `rm`, `test`).
- Local shared test utilities/scripts and preload shim.
- Presence of golden output file `data/gpasswd.err`.

### Integration role
- Part of the `shadow` negative test suite (`tests/failures/gpasswd`), specifically exercising low-level file-open error handling path in `gpasswd`.

### Risks
- `stderr` diff is brittle to wording/format/localization changes.
- Uses hardcoded expected status `1`; behavior changes in `gpasswd` exit code policy would break test.
- Relies on dynamic loader behavior (`LD_PRELOAD`), which may vary across environments/toolchains.
- Because of `set -e`, subtle command-structure changes could alter control flow unexpectedly.

### Study notes
- The trap defaults to `FAILURE` until explicit success path calls `restore_config` and clears trap; this guards cleanup on early exit.
- Despite targeting `/etc/group` open failure, it verifies immutability of all account files (`passwd/group/shadow/gshadow`), giving stronger regression coverage.

