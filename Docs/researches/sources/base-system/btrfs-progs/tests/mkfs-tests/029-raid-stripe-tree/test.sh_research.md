# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/029-raid-stripe-tree/test.sh

Source group: `group-001122-2d8926b9e62c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/mkfs-tests/029-raid-stripe-tree/test.sh`

### Purpose
Smoke test that `mkfs.btrfs` can create a filesystem with the experimental `raid-stripe-tree` feature and that the resulting superblock advertises it.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness utilities and variables.
- `check_experimental_build`: gates test to builds with experimental features enabled.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: ensures required binaries exist.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and disposable test block device (`$TEST_DEV`).
- `run_check_mkfs_test_dev -O raid-stripe-tree`: runs mkfs with the target feature flag.
- Verification pipeline:
  - `$TOP/btrfs inspect-internal dump-super "$TEST_DEV"`
  - `grep -q RAID_STRIPE_TREE`
  - `_fail "raid stripe tree not created"` on miss.

### Dependencies
- External tools: `bash`, `mkfs.btrfs`, `btrfs`, `grep`.
- Harness-provided env/functions: `TEST_TOP`, `TOP`, `TEST_DEV`, `SUDO_HELPER`, and all helper functions above.

### Integration role
Part of mkfs feature coverage in `mkfs-tests`; it validates feature-flag plumbing from mkfs option parsing to on-disk superblock metadata exposure via `inspect-internal`.

### Risks / limitations
- String-based assertion (`grep RAID_STRIPE_TREE`) is brittle if output format/token changes.
- Confirms presence in superblock dump only; does not validate runtime behavior or tree correctness.
- Requires privileged/device setup; environment issues can cause false failures unrelated to feature logic.

### Study notes
- Read `tests/common` to map helper semantics (`run_check_*`, `_fail`, root helper behavior).
- Compare with adjacent mkfs feature tests to see expected test style and cleanup conventions.
- If extending coverage, add functional checks beyond superblock token presence.

