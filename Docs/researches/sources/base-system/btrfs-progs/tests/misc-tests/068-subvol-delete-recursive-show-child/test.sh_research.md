# Research: sources/base-system/btrfs-progs/tests/misc-tests/068-subvol-delete-recursive-show-child/test.sh

Source group: `group-001090-1906ba232bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/misc-tests/068-subvol-delete-recursive-show-child/test.sh`

### Purpose
Regression/behavior test for `btrfs subvolume delete --recursive`: verifies that recursive deletion of a nested subvolume tree prints child subvolume paths during deletion, and that non-recursive delete fails on a non-empty parent.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports shared btrfs-progs test harness helpers/env.
- `setup_root_helper`, `prepare_test_dev`: prepare privileged execution and test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: filesystem lifecycle setup/teardown.
- Loop over nested paths:
  - `subvol1`
  - `subvol1/subvol2`
  - `subvol1/subvol2/subvol3`
  - `subvol1/subvol2/subvol3/subvol4`
  - `subvol1/subvol2/subvol3/subvol4/subvol5`
- `run_mustfail ... subvolume delete "$TEST_MNT/subvol1"`: asserts plain delete rejects non-empty subvolume.
- `run_check_stdout ... subvolume delete --recursive ... | grep -q 'subvol[2345]'`: asserts output includes nested child names.
- `_fail "nested subvolumes not printed"`: explicit failure path for missing expected output.

### Dependencies
- Bash runtime.
- btrfs test framework (`$TEST_TOP/common` and helper functions).
- Built `btrfs` binary at `"$TOP/btrfs"`.
- Privilege wrapper via `$SUDO_HELPER`.
- `grep` for output validation.

### Integration Role
- Lives under misc-tests, targeting CLI user-visible behavior (stdout content) of recursive subvolume deletion.
- Complements functional delete semantics by checking both:
  1. non-recursive failure on non-empty subvolume
  2. recursive delete progress/visibility for descendants

### Risks / Fragility
- Output-coupled test: breaks if wording/format/path-printing changes, even if deletion logic is correct.
- Regex checks only presence of `subvol[2345]`, not full ordering/completeness.
- Assumes stdout channel for printed child paths; stderr routing changes could fail test.
- Requires privileged/mount-capable environment; sensitive to harness/device setup.

### Study Notes
- This test is primarily about UX/diagnostic output guarantees, not only deletion success.
- Good reference when changing `subvolume delete --recursive` messaging or stream handling.
- If this test fails after output refactor, decide whether contract is intentional API behavior or test needs update.

