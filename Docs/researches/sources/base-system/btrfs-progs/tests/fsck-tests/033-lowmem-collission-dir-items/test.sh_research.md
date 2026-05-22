# Research: sources/base-system/btrfs-progs/tests/fsck-tests/033-lowmem-collission-dir-items/test.sh

## Purpose
This shell test validates that `btrfs check --readonly` in low-memory code paths does not report false positives when directory entries have colliding names/hashes. It creates a clean filesystem state with two crafted filenames that collide, then confirms the checker still reports clean results.

## Important Symbols and Configuration
- `source "$TEST_TOP/common"`: pulls in the btrfs-progs test harness and helper functions.
- `check_prereq btrfs` and `check_prereq mkfs.btrfs`: hard prerequisites for runtime tools.
- `setup_root_helper`: configures privilege escalation wrapper (`$SUDO_HELPER`).
- `prepare_test_dev`: provisions the backing test block device.
- `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `run_check_umount_test_dev`: lifecycle wrappers for mkfs/mount/unmount with assertion handling.
- `run_check ... touch "$TEST_MNT/<name>"`: creates two collision-target filenames.
- `run_check "$TOP/btrfs" check --readonly "$TEST_DEV"`: core verification step; should emit no warnings/errors.

## Dependencies
- Internal test harness: `common` from `TEST_TOP` (provides env vars and helpers).
- External binaries: `btrfs`, `mkfs.btrfs`, `touch`, mount/umount tooling via harness.
- Environment variables managed by harness: `TEST_TOP`, `TOP`, `TEST_MNT`, `TEST_DEV`, `SUDO_HELPER`.

## Integration Role
- Belongs to btrfs-progs `fsck-tests` suite.
- Acts as a regression test for lowmem checker behavior around dir-item collision handling.
- Serves as a guardrail against future checker changes that might misclassify valid collision cases as corruption.

## Risks and Edge Cases
- Test intent depends on lowmem collision behavior but does not explicitly pass a `--mode lowmem` flag; it relies on checker internals/harness defaults, so intent could drift if defaults change.
- Filename pair is fixed; if hashing/collision semantics evolve, this case may stop exercising the targeted path.
- Script path uses `collission` spelling; consistent with directory name but easy to miss during maintenance/search.

## Study Notes
- Script is minimal (24 lines) and fully harness-driven; most behavior is inherited from `common` helpers.
- The check is negative-validation style: success means absence of warnings on a clean FS despite crafted colliding names.
- File metadata: ASCII Bash script, 685 bytes.
