# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/027-rootdir-inode/test.sh

Source group: `group-001120-7d01a8f95daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/027-rootdir-inode/test.sh`

**Purpose**
- Verifies `mkfs.btrfs --rootdir` preserves source tree metadata when populating a new filesystem image.
- Specifically checks:
  - directory ownership/permissions (`Uid/Gid/mode` via `stat`)
  - xattrs on the root directory (`user.rootdir`)
  - xattrs on a regular file inside it (`user.foobar`)

**Important symbols / configuration**
- Harness/environment:
  - `source "$TEST_TOP/common"`: imports test framework helpers.
  - `setup_root_helper`: ensures privileged operations can run via `$SUDO_HELPER`.
- Device setup:
  - `setup_loopdevs 2`, `prepare_loopdevs`, `tmp_dev=${loopdevs[1]}`, `real_dev=${loopdevs[2]}`.
- Prereqs:
  - `check_global_prereq setfattr`
  - `check_global_prereq getfattr`
- Core workflow:
  1. Create temporary btrfs on `tmp_dev`, mount at `$TEST_MNT`.
  2. Create `source_dir`, set mode/owner/xattrs, create file `foobar` with xattr.
  3. Run `mkfs.btrfs --rootdir "$TEST_MNT/source_dir" -f "$real_dev"`.
  4. Mount `real_dev`, read back metadata/xattrs, compare with source expectations.
- Validation:
  - `_fail` on missing expected xattrs or mismatched mode/uid/gid.

**Dependencies**
- External tools: `mkfs.btrfs`, `mount`, `umount`, `stat`, `grep`, `touch`, `setfattr`, `getfattr`.
- Kernel/filesystem capability: btrfs loopback devices, xattr support.
- Test framework functions from `common` (`run_check`, `run_check_stdout`, cleanup helpers, failure handling).

**Integration role**
- Part of mkfs test suite focused on `--rootdir` correctness.
- Acts as regression coverage for metadata-copy behavior during filesystem image creation from an existing directory tree.
- Complements tests that likely cover content layout by asserting inode attribute fidelity.

**Risks / issues visible in this file**
- `src_dir` appears undefined in:
  - `getfattr ... "$src_dir"`
  - `getfattr ... "$src_dir/foobar"`
  This likely causes lookup failures or empty outputs; expected path seems to be `"$TEST_MNT"` (mounted root of `real_dev`).
- Inconsistent privilege usage:
  - `new_foobar_attr` uses `getfattr` without `$SUDO_HELPER`, unlike other privileged reads.
- `stat | grep "Uid:"` string comparison is brittle to localization/output format changes.

**Study notes**
- The two-device approach is intentional: source tree is placed on btrfs (not `/tmp`) to ensure reliable xattr support.
- Test compares top-level mounted root metadata against original `source_dir`, implying `--rootdir` copies source dir attributes onto fs root inode.

