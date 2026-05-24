# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/038-inode-flags/test.sh

Source group: `group-001131-33f9a28b2879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/038-inode-flags/test.sh`

### Purpose
Regression/functional test for `mkfs.btrfs` with `--rootdir` plus repeated `--inode-flags` options.  
It verifies that `nodatacow` flags are correctly applied to selected paths (subvolume, directory tree, and file) in the created filesystem image.

### Important Symbols and Configuration
- `source "$TEST_TOP/common"`: pulls in test harness helpers and environment.
- Prerequisite checks:
  - `check_prereq mkfs.btrfs`
  - `check_prereq btrfs`
  - `check_global_prereq lsattr`
- Environment/setup:
  - `setup_root_helper`
  - `prepare_test_dev`
  - `tmp=$(_mktemp_dir mkfs-rootdir)`
- Local helpers:
  - `write_file(path, size)`: creates one zero-filled file via `dd`.
  - `check_nodatacow(path)`: asserts `lsattr` output includes `C` (NODATACOW).
- Key mkfs invocation:
  - `run_check_mkfs_test_dev --rootdir "$tmp" ...`
  - Uses multiple `--inode-flags "nodatacow:<path>"` entries.
  - Creates subvolume `--subvol "nocow_subv"`.

### Dependencies
- External commands: `mkfs.btrfs`, `btrfs` (for `btrfs check`), `lsattr`, `dd`, `mkdir`, `rm`, `grep`.
- Test framework functions/vars from `common`:
  - `run_check*`, mount/umount helpers, `_fail`, `$TEST_DEV`, `$TEST_MNT`, `$TOP`, `$SUDO_HELPER`.

### Integration Role
- Part of `mkfs-tests` coverage focused on inode flag propagation when seeding a filesystem from a rootdir.
- Validates end-to-end behavior:
  1. seed tree creation in host temp dir,
  2. mkfs with inode-flag directives,
  3. on-disk consistency check (`btrfs check`),
  4. mount and runtime attribute verification with `lsattr`.

### Risks / Edge Considerations
- Relies on `lsattr` exposing `C` consistently; platform/tooling differences could affect output format.
- Test checks only positive cases (flag present on selected paths), not explicit negative assertions for untouched paths.
- Uses fixed file sizes and shallow structure; may miss deeper inheritance/path parsing edge cases.
- Requires root-capable helper and test device setup; environment issues can fail test before logic coverage.

### Study Notes
- Useful reference for CLI semantics of repeated `--inode-flags` arguments targeting different path types.
- Demonstrates expected behavior that NODATACOW applies both to container directories/subvol and contained files checked after mount.
- `btrfs check` is included before mount, indicating the test also guards against mkfs metadata corruption, not only user-visible flags.

