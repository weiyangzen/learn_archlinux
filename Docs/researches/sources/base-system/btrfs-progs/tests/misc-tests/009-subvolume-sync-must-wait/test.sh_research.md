# Research: `sources/base-system/btrfs-progs/tests/misc-tests/009-subvolume-sync-must-wait/test.sh`

## Purpose
This test validates that `btrfs subvolume sync` blocks until asynchronous cleanup of a deleted subvolume is complete. It specifically checks behavior after `btrfs subvolume delete -c` (commit-after-delete mode) by ensuring the target subvolume is no longer reported as `DELETED` when sync returns.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard prerequisites for tool availability.
- `setup_root_helper`, `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standardized test-device lifecycle.
- `run_check $SUDO_HELPER chmod a+rw "$TEST_MNT"`: makes test mount writable for non-root file creation.
- Data setup:
- `for i in seq 5` creates five 10 MiB files in the top subvolume.
- `for sn in seq 4` creates snapshots `snap1..snap4`, then writes ten 10 MiB files per snapshot.
- Subvolume target selection: `idtodel=$(_get_subvolid snap3)` captures the numeric ID for `snap3`.
- Concurrency trigger:
- `btrfs subvolume delete -c snap3` initiates deletion.
- Background block `{ sleep 5; btrfs filesystem sync "$TEST_MNT"; } &` starts a delayed FS sync while subvolume cleanup may still be running.
- Main assertion path:
- `btrfs subvolume sync . "$idtodel"` should wait until cleanup completes.
- `btrfs subvolume list -d . | grep "ID $idtodel.*DELETED"` must fail; if it matches, test calls `_fail`.
- Finalization: explicit filesystem sync, deleted-subvolume listing, `wait`, unmount.

## Dependencies
- Runtime tools: `bash`, `seq`, `dd`, `grep`, `sleep`, `wait`.
- btrfs userspace: `mkfs.btrfs`, `btrfs` CLI binary at `"$TOP/btrfs"`.
- Harness contracts from `common`: `run_check*`, `_get_subvolid`, `_fail`, mount/device variables (`$TEST_MNT`, etc.), sudo mediation (`$SUDO_HELPER`).

## Integration Role
- Located in misc-tests as case `009`, this is a targeted regression/behavior test for subvolume cleanup synchronization semantics.
- It complements lifecycle tests by validating correct blocking behavior under delete+sync interleaving, not just command success codes.
- The script relies on harness-managed setup/teardown, so it integrates cleanly into batch test execution and cleanup flows.

## Risks And Edge Cases
- Timing sensitivity: fixed `sleep 5` may be brittle across very fast or very slow environments; race behavior could vary.
- Output-format coupling: `grep "ID <id>.*DELETED"` assumes stable `subvolume list -d` textual format.
- I/O weight: test writes hundreds of MiB, so slow disks/CI environments may increase runtime and flake probability.
- Permission assumptions: writable mountpoint is granted via `chmod`, but some environments may still gate operations through mount policy/root helper behavior.

## Study Notes
- The key contract is semantic: `subvolume sync` must represent completed cleanup, not merely queued deletion.
- The test intentionally captures subvolume ID before deletion and synchronizes on ID rather than name, which is robust after delete initiation.
- The background `filesystem sync` introduces realistic concurrency pressure, making this a stronger behavioral check than a single-threaded delete/sync sequence.
