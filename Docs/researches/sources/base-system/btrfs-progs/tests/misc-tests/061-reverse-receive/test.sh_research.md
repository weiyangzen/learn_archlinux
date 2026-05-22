# Research: sources/base-system/btrfs-progs/tests/misc-tests/061-reverse-receive/test.sh

## Purpose
This test validates reverse-direction Btrfs receive behavior in an incremental send/receive workflow. It models a realistic `pc1 -> external drive -> pc2 -> external -> pc1` sync loop and verifies that receiving snapshots in reverse direction succeeds when an earlier sent parent can still be resolved.

## Important Symbols and Configuration
- `roots` array with logical indices:
- `i_pc1=1`, `i_ext=2`, `i_pc2=3`
- Mount roots: `${TEST_MNT}/pc1`, `${TEST_MNT}/external`, `${TEST_MNT}/pc2`
- Prerequisite checks: `mkfs.btrfs`, `btrfs`, and global `dd`.
- Test harness dependencies from `source "$TEST_TOP/common"`:
- Environment/helpers such as `run_check`, `setup_root_helper`, `setup_loopdevs`, `prepare_loopdevs`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`, `_mktemp_local`, `run_check_umount_test_dev`, `cleanup_loopdevs`.
- Locally defined helper functions:
- `run_check_update_file(root_idx, filename, seek_blocks)` mutates a reflinked staging copy via `dd conv=notrunc`.
- `run_check_copy_snapshot_with_diff(src_idx, parent_snap, child_snap, dst_idx)` performs incremental `btrfs send -p` to file and `btrfs receive`.
- `run_check_backup_profile(pc_idx, old_snap, new_snap)` creates read-only snapshot, pushes diff to external, deletes old local snapshot.
- `run_check_restore_profile(pc_idx, snap)` restores writable `profile` subvolume from snapshot.
- `run_check_copy_fresh_backup_and_replace_profile(pc_idx, old_snap, new_snap)` copies external delta back, replaces local profile, prunes old snapshot.

## Dependencies
- Runtime tools: `btrfs` CLI from test build tree (`$TOP/btrfs`), `mkfs.btrfs`, `dd`, `cp`, `mv`, `mkdir`, `rmdir`, `rm`.
- Kernel/filesystem capability: Btrfs subvolume/snapshot/send/receive with parent snapshot support.
- Loop device test infrastructure from the btrfs-progs test suite.

## Integration Role
- Located in `tests/misc-tests`, this script is a scenario regression test for send/receive graph correctness.
- It exercises cross-host style synchronization logic rather than single-host micro-behavior.
- It validates parent-chain continuity while snapshots are deleted on PCs but retained on external storage, then reused when direction reverses.

## Risks and Edge Cases
- Uses shared temporary filename `send.data`; parallel execution in same working dir could conflict if harness isolation is broken.
- Snapshot deletion assumptions (`subvolume delete .../.snapshots/$old`) will fail if naming/sequence diverges.
- The test mutates file `day1` repeatedly by offset writes; failures can be opaque without extra logging because content is random (`/dev/urandom`).
- Backtick command substitution (`for i in `seq 3``) is legacy style; behavior is stable here but less robust than `$(...)`.

## Study Notes
- Sequence summary:
1. Initialize day1 on pc1, full-send to external.
2. Create day2 on pc1, incremental-send to external.
3. Pull day2 external->pc2, continue day3/day4 on pc2 and push to external.
4. Pull day4 external->pc1 (reverse direction), continue day5 and push.
5. Pull day5 external->pc2 (reverse again), continue day6 and push.
- Core assertion is implicit: each `run_check` command must succeed; no explicit output comparison is needed because send/receive parent resolution failures are command-level errors.
