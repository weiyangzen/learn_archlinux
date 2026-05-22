# Research: sources/base-system/btrfs-progs/tests/cli-tests/011-defrag-recursion/test.sh

## Purpose
This CLI test validates recursion boundaries for `btrfs filesystem defrag -r`. It checks that recursive defragmentation does **not** cross into subvolumes or snapshots when started from the mounted filesystem root.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: ensures required tools exist before running.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standard btrfs test setup for temporary block device + mounted test FS.
- Test artifacts:
  - `"$TEST_MNT"/file1` (top-level file)
  - subvolume `"$TEST_MNT"/subv1` with `file2`
  - snapshot `"$TEST_MNT"/snap1` with `file3`
- Assertion command:
  - `btrfs filesystem defrag -v -r "$TEST_MNT" | grep -q 'file[23]' && _fail ...`
  - Fails if verbose defrag output includes `file2` or `file3`.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `find`, `grep`.
- Harness-provided vars/functions from `common`: `TEST_TOP`, `TOP`, `TEST_MNT`, `SUDO_HELPER`, `run_check*`, `_fail`.
- Requires root-capable execution path through `SUDO_HELPER`.

## Integration Role
- Part of btrfs-progs CLI regression tests: `tests/cli-tests/011-defrag-recursion/`.
- Encodes contract that recursive defrag stops at mountpoint/subvolume boundaries.
- Guards against regressions where defrag traverses into nested btrfs namespace objects (subvolumes/snapshots).

## Risks and Edge Cases
- Output-coupled assertion: relies on verbose output including matching file names; format changes in defrag output could create false positives/negatives.
- Pattern breadth: `grep -q 'file[23]'` is concise but assumes no unrelated paths in output match that regex.
- Environment sensitivity: requires working loop/test-device setup and privileged operations; failures may come from test infra, not defrag logic.

## Study Notes
- Core behavior under test is negative scope checking, not defrag success metrics.
- The `find "$TEST_MNT"` call is likely diagnostic visibility for directory layout in logs.
- Snapshot coverage (`snap1/file3`) confirms boundary behavior for both subvolumes and snapshot subvolume trees.
