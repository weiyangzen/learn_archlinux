# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/013-reserved-1M-for-single/test.sh

Source group: `group-001106-467f90a3668c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/013-reserved-1M-for-single/test.sh`

### Purpose
Validates that `mkfs.btrfs` does **not** place the first device extent inside the reserved `0..1MiB` range, especially for profiles/options (`--mixed`, `-m single`) suspected to risk consuming that space.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: imports test harness helpers (`check_prereq`, `prepare_test_dev`, logging/fail wrappers, command runners).
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard dependency gate.
- `prepare_test_dev`: provisions the block device target (`$TEST_DEV`).
- `do_one_test()`:
  - Runs mkfs with passed args via `run_check_mkfs_test_dev "$@"`.
  - Extracts first `DEV_EXTENT` start offset from:
    - `btrfs inspect-internal dump-tree -t device "$TEST_DEV"`
    - parsed by `grep -oP '(?<=DEV_EXTENT )[[:digit:]]*' | head -n1`
  - Fails if parsing yields empty result.
  - Fails if offset `< 1048576` bytes.
- Test matrix:
  - Targeted: `--mixed`, `-m single`
  - Control/coverage: default, `-m dup`, `-d dup`, combined dup variants, mixed+dup combo.

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, shell tools (`grep` with `-P`, `head`).
- Harness environment vars/functions from `common` (`$TOP`, `$TEST_DEV`, `_fail`, `_log`, `run_check_stdout`, etc.).

### Integration role
Part of `btrfs-progs` mkfs regression tests; enforces a layout safety invariant around early-device reserved space, guarding against mkfs allocation regressions across profile combinations.

### Risks / fragility
- Parsing depends on `dump-tree` textual format and PCRE support (`grep -P`), which is less portable.
- Assumes first `DEV_EXTENT` in output corresponds to the earliest relevant extent.
- Strongly tied to harness behavior and expected device setup semantics.

### Study notes
- Useful for understanding how filesystem tests validate on-disk placement via internal tree inspection rather than high-level stats.
- The comment explains expected allocator behavior difference (`btrfs_alloc_chunk()` path for other profiles), while still retaining broad profile coverage for regression safety.

