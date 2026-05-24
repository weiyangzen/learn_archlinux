# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/007-mix-nodesize-sectorsize/test.sh

Source group: `group-001100-26e0f1aa1bda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/mkfs-tests/007-mix-nodesize-sectorsize/test.sh`

### Purpose
Regression/coverage test for `mkfs.btrfs` parameter combinations, focusing on valid `nodesize`/`sectorsize` pairings and mixed-block-group mode. It verifies that filesystems created with these options are structurally valid.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: imports shared test harness functions/vars.
- Prereq checks:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
- Privileged/device setup:
  - `setup_root_helper`
  - `prepare_test_dev`
- Core helper:
  - `test_mkfs_single()`
    - `run_check_mkfs_test_dev "$@"` (formats test device with passed args)
    - `btrfs inspect-internal dump-super "$TEST_DEV"` (superblock introspection)
    - `btrfs check "$TEST_DEV"` (consistency check)

### Test matrix logic
- Baseline default run: `test_mkfs_single` (no explicit mkfs tuning).
- Main matrix: loops over `nodesize` and `sectorsize` in `{4096..65536}` powers-of-two.
  - Enforces `nodesize >= sectorsize` via skip condition.
  - For each valid pair, tests two metadata profiles:
    - `-d single -m single`
    - `-d single -m dup`
- Mixed mode matrix (`--mixed`):
  - Uses equal sizes only (`-n == -s`) with human-readable units (`4k..64k`).
  - Tests:
    - `-d single -m single --mixed`
    - `-d dup -m dup --mixed`

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`.
- Harness-defined functions/vars from `common` (e.g., `run_check`, `run_check_mkfs_test_dev`, `SUDO_HELPER`, `TOP`, `TEST_DEV`).
- Requires a disposable block device prepared by test framework.

### Integration role
Part of `btrfs-progs` mkfs test suite; this script validates accepted geometry/profile combinations and catches regressions in mkfs option handling and on-disk metadata sanity. It complements unit behavior with end-to-end CLI+filesystem checks.

### Risks / gaps
- Only tests combinations where `nodesize >= sectorsize`; intentionally omits invalid-case assertions (no explicit failure-path checks).
- Relies on `btrfs check` acceptance; may miss subtler runtime/mount-time issues not exposed by static check.
- Coverage limited to specific size set and profile combinations; not exhaustive across all mkfs flags/interactions.

### Study notes
- Useful pattern: encapsulate format+validate into a local function, then sweep parameter matrices.
- Mixed-mode branch signals an invariant of equal node/sector size in this test context.
- If extending, add negative tests (expected mkfs failures) and mount/write smoke checks to increase confidence beyond metadata validation.

