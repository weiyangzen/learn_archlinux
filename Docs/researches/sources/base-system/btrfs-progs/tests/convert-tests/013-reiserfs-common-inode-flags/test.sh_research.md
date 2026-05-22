# Research: sources/base-system/btrfs-progs/tests/convert-tests/013-reiserfs-common-inode-flags/test.sh

## Purpose
This test verifies that `btrfs-convert` preserves common inode attribute flags when converting a ReiserFS filesystem to Btrfs. It focuses on user-visible flags exposed via `chattr`/`lsattr`.

## Important Symbols and Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports shared test harness utilities.
- `check_kernel_support_reiserfs`: skips test when kernel lacks ReiserFS support.
- `check_prereq btrfs-convert`, `check_global_prereq mkreiserfs/chattr/lsattr`: hard dependencies.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and test block device.
- `default_mkfs="mkreiserfs -b 4096"`: explicit ReiserFS block size setup.
- `convert_test_preamble '' 'common inode flags test' 16k "$default_mkfs"`: configures conversion test parameters (including small test device size).
- `chattr +aAdSi`: sets append-only, no-atime, no-dump, synchronous updates, immutable flags on `flag_test`.
- Validation path:
  - pre-convert: `lsattr "$TEST_MNT/flag_test"`
  - post-convert: `run_check_stdout lsattr ... | cut -f1 -d\  | grep "[aAdiS]" -q`

## Dependencies
- Internal test framework functions from `common` and `common.convert`.
- System tools: `mkreiserfs`, `btrfs-convert`, `chattr`, `lsattr`, mount/umount support.
- Kernel feature gate: ReiserFS support required at runtime.

## Integration Role
- Belongs to `convert-tests` suite in `btrfs-progs`.
- Acts as a regression guard for metadata fidelity (inode flags) across filesystem conversion.
- Complements data/content conversion tests by asserting attribute-level compatibility.

## Risks and Gaps
- Assertion checks for presence of any target flag characters (`[aAdiS]`) after conversion, not an exact one-to-one flag equivalence. Partial preservation could pass.
- `rm tmp_output` assumes harness output file naming; tight coupling to framework internals.
- ReiserFS kernel support is increasingly uncommon on modern kernels, so test may frequently skip in minimal/modern environments.

## Study Notes
- Test flow: prereq checks -> create ReiserFS -> set attrs -> unmount -> convert -> remount -> verify attrs -> cleanup/rollback.
- The script uses strict harness wrappers (`run_check*`) to standardize error handling.
- This file is executable (`-rwxr-xr-x`) and small (1186 bytes), intended as a focused behavior test rather than broad scenario coverage.
