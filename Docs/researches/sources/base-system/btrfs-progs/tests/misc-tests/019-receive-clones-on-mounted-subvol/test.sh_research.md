# Research: sources/base-system/btrfs-progs/tests/misc-tests/019-receive-clones-on-mounted-subvol/test.sh

## Purpose
This shell test validates a specific `btrfs send/receive` edge case: receiving incremental streams (with both `-p` parent and `-c` clone source references) into a mounted subvolume (`/dest`) must correctly resolve clone paths after subvolume-prefix stripping. It targets regressions where clone sources cannot be found due to incorrect path handling.

## Important symbols and config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- Prereq checks: `check_prereq mkfs.btrfs`, `check_prereq btrfs`, `check_prereq fssum`.
- Privileged/device setup: `setup_root_helper`, `prepare_test_dev`, `run_check_*` helpers.
- `FSSUM_PROG="$INTERNAL_BIN/fssum"`: explicit checksum tool path from harness internals.
- `srcdir=./send-test-dir`: local artifact directory for send streams and checksum snapshots.
- `BLOCK_SIZE=$(stat -f -c %S "$TEST_MNT")`: uses mounted FS block size for deterministic `dd` writes.
- Subvolumes created: `foo`, `bar`, `baz`, `snap`, later `dest`.
- Stream generation:
  - Full sends: `foo.0`, `bar.0`.
  - Incremental send: `foo.1` with `send -p foo.0`.
  - Mixed parent/clone send: `baz.0` with `send -p foo.1 -c bar.0`.
- Receive target remount: unmount/remount with `run_check_mount_test_dev -o subvol=/dest`.

## Dependencies
- Internal test harness functions/macros from `common` (`run_check`, mkfs/mount/umount wrappers, root helper wiring).
- `btrfs` CLI from project tree (`$TOP/btrfs`) for `subvolume`, `send`, `receive`.
- Core utilities: `stat`, `dd`, `cp --reflink=always`, `rm`, `tr`.
- `fssum` utility for tree checksum capture/verification.

## Integration role
- Lives in the btrfs-progs misc test suite as a regression guard for send/receive clone resolution across mounted-subvolume boundaries.
- Exercises both clone reference styles (`-p` and `-c`) and validates final payload integrity (`fssum -A` capture on source snapshots; `fssum -r` verification after receive).
- Works as an end-to-end behavior test, not a unit test: it covers filesystem mutation, snapshot graph construction, stream serialization, and replay.

## Risks and failure modes
- Environment sensitivity:
  - Requires reflink-capable behavior (`cp --reflink=always`) and sufficient privileges via harness sudo helper.
  - Assumes GNU `stat -f -c`; non-GNU environments would break.
- Coverage is focused:
  - Verifies this clone-path stripping scenario, but not broader receive namespace/path corner cases.
  - Uses a small fixed data shape (two files plus clone relationships); does not stress large graphs or many clone extents.
- Artifact handling:
  - Cleans `srcdir` at start/end; interrupted runs could leave stale artifacts if harness cleanup is bypassed.

## Study notes
- Core assertion appears in comments near receive of `foo.1` and `baz.0`: if `/dest` prefix stripping is wrong, clone-source lookup (`foo.0/file_a`) fails.
- The intentional sequence (clone then delete original in `foo`) creates inode/generation differences across snapshots while preserving clone ancestry for receive replay.
- `fssum` is used to prove semantic equivalence of restored subvolumes, not just successful command exit.

## File metadata
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/019-receive-clones-on-mounted-subvol/test.sh`
- Size: 4679 bytes
- Type: ASCII Bourne-Again shell script
