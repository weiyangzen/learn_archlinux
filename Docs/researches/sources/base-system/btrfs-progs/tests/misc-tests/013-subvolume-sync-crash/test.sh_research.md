# Research: sources/base-system/btrfs-progs/tests/misc-tests/013-subvolume-sync-crash/test.sh

## Purpose
This Bash test validates that `btrfs subvolume sync` waits for queued subvolume cleanup work and does not crash when many subvolumes are deleted with commit-after-delete behavior.

## Important Symbols / Configuration
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment variables.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: hard gate on required tools.
- `setup_root_helper`: configures privileged execution via `$SUDO_HELPER`.
- `prepare_test_dev`, `run_check_mkfs_test_dev`, `run_check_mount_test_dev`: standard ephemeral device lifecycle for tests.
- `for sn in \`seq 130\``: creates a high snapshot count (130) to exceed the internal minimum cleanup threshold noted by comment (`# 128 is minimum`).
- `subvolume delete -c snap*`: deletes snapshots with commit behavior, pushing cleanup work.
- Background block `{ sleep 5; ... filesystem sync ...; } &`: intentionally overlaps filesystem sync with async cleanup.
- `subvolume sync .`: core assertion path; must block until cleanup is finished.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`, `seq`, shell builtins.
- Test framework functions/macros from `common`: `run_check*`, mount/unmount helpers, prereq checks.
- Runtime assumptions: writable mounted test filesystem, ability to run privileged btrfs operations.

## Integration Role
- Located under `tests/misc-tests`, this is a regression-style stress test for subvolume deletion/sync interaction.
- It exercises end-to-end CLI behavior (`subvolume snapshot`, `subvolume delete`, `subvolume sync`, `filesystem sync`, `subvolume list -d`) against a real test mount, helping catch race conditions between cleanup workers and sync paths.

## Risks / Fragility
- Timing sensitivity: fixed `sleep 5` may be too short/long on very slow/fast environments.
- Workload cost: creating 130 snapshots and writing data can increase CI runtime and I/O load.
- Wildcard delete (`snap*`) depends on test dir hygiene; unexpected names in mount root could be affected if setup isolation fails.
- The computed `idtodel` is unused, which may indicate leftover intent or reduced assertion depth.

## Study Notes
- The test intentionally front-loads data writes both before and inside snapshots to ensure meaningful delayed refs/cleanup activity.
- The success criterion is primarily “no crash/hang” and completion of `subvolume sync` after delete, rather than explicit numeric assertions.
- Final `subvolume list -d .` call provides observability of deleted-subvolume state after sync.
