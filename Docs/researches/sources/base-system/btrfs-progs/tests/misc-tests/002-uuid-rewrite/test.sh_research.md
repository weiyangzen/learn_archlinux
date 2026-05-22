# Research: sources/base-system/btrfs-progs/tests/misc-tests/002-uuid-rewrite/test.sh

## Purpose
This shell test validates `btrfstune` UUID rewrite behaviors on a prepared Btrfs test device. It covers two paths:
- random UUID rewrite via `btrfstune -u`
- explicit user-specified UUID rewrite via `btrfstune -U <uuid>`

It also performs integrity checks after rewrite operations.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: pulls shared test framework helpers and environment.
- `check_prereq mkfs.btrfs|btrfstune|btrfs`: hard prerequisites before test execution.
- `prepare_test_dev`: allocates/prepares the backing test device (`$TEST_DEV`).
- `get_fs_uuid(dev)`: helper using `btrfs inspect-internal dump-super` + `grep '^fsid'` + `awk` to extract current fsid.
- `test_uuid_random()`:
  - formats test device with fixed original UUID `11111111-a101-4031-b29a-379d4f8b7a2d`
  - runs `btrfstune -f -u` and parses `current fsid:` from stdout
  - asserts parsed current fsid equals original UUID
  - runs `btrfs check` (via `$SUDO_HELPER`)
- `test_uuid_user()`:
  - formats with original UUID `22222222-d324-4f92-80e9-7658bf3b845f`
  - rewrites to `33333333-bfc9-4045-9399-a396dc6893b3` using `btrfstune -f -U`
  - validates new fsid via `get_fs_uuid`
  - runs `btrfs check`
- Execution order at file end: `test_uuid_random` then `test_uuid_user`.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfstune`, `btrfs`, shell utilities (`grep`, `awk`).
- Test harness API from `common`:
  - `run_check`, `run_check_stdout`, `run_check_mkfs_test_dev`, `_fail`
  - env vars such as `$TOP`, `$TEST_DEV`, `$INTERNAL_BIN`, `$SUDO_HELPER`, `$TEST_TOP`
- Filesystem test data source: `$INTERNAL_BIN/Documentation` used as `--rootdir` input during mkfs.

## Integration Role
- Part of `btrfs-progs` misc test suite (`tests/misc-tests/002-uuid-rewrite`).
- Ensures UUID rewrite feature behavior is stable at CLI and on-disk superblock levels.
- Uses both command output parsing and raw superblock inspection to cross-check behavior.
- Acts as a regression guard for UUID rewrite-related changes in `btrfstune` and fs metadata handling.

## Risks / Fragility
- Output-coupling risk: parsing of `btrfstune` text (`current fsid:`) is locale/format sensitive.
- Superblock parsing is dependent on `dump-super` output shape (`^fsid` line format).
- Test assumes helper framework sets consistent privileges and device lifecycle.
- If UUID print casing/formatting changes, string equality checks may fail despite correct behavior.

## Study Notes
- The random-UUID test intentionally checks that `btrfstune` reports the pre-rewrite UUID as `current fsid`; this verifies expected semantics of the printed field, not only final on-disk state.
- The explicit-UUID test verifies final persisted fsid directly, which is the stronger end-state assertion.
- Combined use of `inspect-internal dump-super` and `btrfs check` gives both metadata-value verification and structural sanity validation.
