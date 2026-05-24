# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/035-rootdir-cross-mount/test.sh

Source group: `group-001128-b29cb610427f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/035-rootdir-cross-mount/test.sh`

**Purpose**
- Regression/integration test for `mkfs.btrfs --rootdir` when the root directory tree spans multiple mounted filesystems.
- Verifies `mkfs.btrfs` can correctly ingest such a tree without inode-collision failures from host FS metadata assumptions.

**Important symbols / configuration**
- `setup_root_helper`: prepares privileged execution wrapper.
- `setup_loopdevs 3` + `prepare_loopdevs`: allocates three loop devices:
  - `dev1`: base rootdir filesystem
  - `dev2`: filesystem mounted under a subdirectory (`dir1`) of rootdir
  - `dev3`: target device to be freshly formatted from `--rootdir`
- `tmpdir=$(_mktemp_dir mkfs-rootdir-cross-mount)`: isolated mount/test workspace.
- `run_check`: assertion wrapper; test aborts on command failure.
- Uses `mkfs.btrfs -f` to force-create Btrfs on loop devices.

**Dependencies**
- Test harness from `"$TEST_TOP/common"` (defines helpers like `run_check`, loopdev setup, cleanup).
- Privileged operations: mount/umount and formatting require sudo/root via `$SUDO_HELPER`.
- Btrfs userspace binaries at `$TOP/mkfs.btrfs` and `$TOP/btrfs`.

**Integration role**
- Part of mkfs rootdir test suite (`mkfs-tests`), specifically guarding cross-mount traversal behavior.
- Encodes an old known failure mode: rootdir implementation relying on host `st_ino` without cross-mount handling, causing conflicting inode numbers.
- Final `btrfs check "$dev3"` validates resulting filesystem consistency, not just command success.

**Risks / fragility**
- Relies on mount semantics and loop device availability; environment issues can cause false negatives.
- Assumes creating similar directory/file structures on two separate filesystems is enough to trigger inode conflicts in buggy implementations.
- Cleanup (`umount`, `cleanup_loopdevs`, `rm -rf`) is explicit but failures before cleanup may leave mounted state/devices.

**Study notes**
- Test strategy is structural: intentionally creates a nested mount (`tmpdir/dir1`) to emulate realistic cross-filesystem root trees.
- Good reference for how btrfs-progs tests isolate regression scenarios with minimal fixtures.
- If investigating rootdir population bugs, inspect code paths handling inode mapping and mount boundary detection, since this test targets that contract directly.

