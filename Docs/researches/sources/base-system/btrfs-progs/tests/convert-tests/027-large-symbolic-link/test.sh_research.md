# Research: sources/base-system/btrfs-progs/tests/convert-tests/027-large-symbolic-link/test.sh

## Purpose
This test verifies that `btrfs-convert` preserves a maximal-length symbolic link target correctly when converting an ext4 filesystem to Btrfs. It specifically targets a historical off-by-one behavior where conversion could append one extra byte to symlink contents.

## Important Symbols and Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports the shared btrfs-progs test harness and convert-test helpers.
- `setup_root_helper`: prepares privileged command execution (`$SUDO_HELPER`) for filesystem operations.
- `prepare_test_dev 1G`: allocates/configures a 1 GiB test block device/image.
- `check_global_prereq mkfs.ext4`: skips/fails early if ext4 mkfs tooling is missing.
- `link_target=$(printf "%0.sb" {1..4095})`: builds a 4095-byte symlink target string (path payload near size boundary).
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates ext4 with 4 KiB block size as conversion input.
- `run_check ... ln -s ...`: creates symlink inside mounted test filesystem.
- `convert_test_do_convert`: runs the ext4->Btrfs conversion under test.
- `run_check ... readlink "$TEST_MNT/symbolic_link"`: validates symlink still behaves as a symlink after conversion.

## Dependencies
- Runtime shell: `bash`.
- External tools: `mkfs.ext4`/`mke2fs`, `ln`, `readlink`, mount/umount utilities used indirectly by harness.
- Test harness contracts from `common` and `common.convert`:
  - Environment variables like `TEST_TOP`, `TEST_MNT`, `SUDO_HELPER`.
  - Wrapper functions (`run_check`, mount helpers, conversion helpers).

## Integration Role
This file is a focused regression test in `convert-tests`, guarding Btrfs conversion correctness for symlink edge sizes. It complements broader conversion coverage by asserting post-conversion inode/type semantics, not only data presence.

## Risks and Failure Modes
- Boundary mismatch risk: comment references `PATH_MAX` semantics; actual symlink limits are filesystem/kernel-specific, so portability assumptions may drift.
- Toolchain coupling: relies on ext4 tooling and privileges; CI environments lacking prerequisites will skip/fail.
- Behavior sensitivity: outcome can vary with kernel validation strictness (noted in comments), so failures may reflect kernel-side checks surfacing old converter bugs.

## Study Notes
- Historical bug model: unpatched converter appends one byte to symlink target, turning 4095 into 4096 bytes.
- Why this matters: a 4096-byte payload can align with one sector/block and be interpreted/stored in a way that no longer behaves as a proper symlink object.
- Primary assertion strategy: `readlink` success is used as behavioral proof that converted metadata still represents a symlink.
