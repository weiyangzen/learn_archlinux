# Research: sources/base-system/btrfs-progs/tests/misc-tests/029-send-p-different-mountpoints/test.sh

## Purpose
This bash test is a regression guard for `btrfs send -p` when parent and child snapshots are referenced through different mount points of the same filesystem. It validates that the command fails with a clear mount-point error instead of producing corrupted path handling.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and environment (`run_check`, `run_mustfail_stdout`, cleanup helpers, device vars).
- `check_prereq btrfs` / `check_prereq mkfs.btrfs`: hard prerequisites for runtime tools.
- `SUBVOL_MNT="\`pwd\`/subvol_mnt"`: second mount point used to reproduce cross-mount-path behavior.
- `run_mayfail ... mkdir -p "$SUBVOL_MNT" || run_check mkdir -p "$SUBVOL_MNT"`: fallback creation path for environments where `$SUDO_HELPER` or filesystem context may behave differently (comment mentions NFS).
- `run_check_mkfs_test_dev` + `run_check_mount_test_dev`: initializes and mounts the disposable test device.
- `"$TOP/btrfs" subvolume create "$TEST_MNT/subv1"` + `mount -o subvol=subv1 "$TEST_DEV" "$SUBVOL_MNT"`: creates an alternate mounted view of the same filesystem.
- Snapshot setup:
  - `"$SUBVOL_MNT/test-subvol-mnt-subvol"` (snapshot via second mount point)
  - `"$TEST_MNT/test-subvol-mnt-root"` (snapshot via root mount point)
- Core assertion:
  - `run_mustfail_stdout ... "$TOP/btrfs" send -f /dev/null -p ...`
  - stdout is logged and matched with `grep -q "not on mount point: .*/mnt"`.
  - `_fail` triggers if expected message is missing.
- Cleanup:
  - `run_check_umount_test_dev "$SUBVOL_MNT"` and `run_check_umount_test_dev "$TEST_MNT"`.
  - `run_mayfail ... rmdir "$SUBVOL_MNT"` (both privileged and unprivileged attempts).
  - `exit 0` explicitly avoids surfacing `run_mayfail` noise as test failure.

## Dependencies
- External commands: `btrfs`, `mkfs.btrfs`, `mount`, `grep`, shell utilities.
- Test harness contracts from `common`: `$TEST_TOP`, `$TOP`, `$TEST_MNT`, `$TEST_DEV`, `$SUDO_HELPER`, helper functions, and logging/failure semantics.
- Requires privileged mount/subvolume operations (typically via sudo/root helper).

## Integration Role In Repository
This file is part of `btrfs-progs` misc tests and targets a specific historical bug class in `send -p` path resolution across mount points. It complements broader send/receive tests by asserting expected failure mode and message quality for an invalid cross-mount invocation.

## Risks And Fragility
- Error-message coupling: `grep` on `"not on mount point: .*/mnt"` can break if wording or path formatting changes while behavior remains correct.
- Environment sensitivity: mount/permission behavior and `$SUDO_HELPER` interactions vary by CI/container setup.
- Assumes cleanup succeeds enough to keep later tests isolated; residual mount points may contaminate subsequent runs if helper cleanup semantics change.

## Study Notes
- The test intentionally verifies failure behavior, not successful send stream generation.
- Inline comments document the prior bad behavior (`open st-subvol-mnt-subvol failed`) and expected corrected output, which is useful for tracing regression intent.
- The two-mount setup is the key reproducer: same device, different mount roots, parent linkage through `-p`.
