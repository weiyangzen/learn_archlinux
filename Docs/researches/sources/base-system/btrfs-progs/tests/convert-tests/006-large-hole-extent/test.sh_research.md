# Research: sources/base-system/btrfs-progs/tests/convert-tests/006-large-hole-extent/test.sh

## Purpose
This shell test is a focused regression check for `btrfs-convert` handling of a very large sparse-hole extent in an ext4 source filesystem. It creates one file with data at offset 1 GiB (`seek=1024` with `bs=1M`) to force a large hole, then converts the filesystem to btrfs and expects success.

## Important Symbols / Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports shared test harness functions and environment.
- `check_prereq btrfs-convert`: validates tested binary is present.
- `check_global_prereq mke2fs`: ensures mkfs tool availability.
- `setup_root_helper`, `prepare_test_dev`, `check_kernel_support_acl`: environment and capability preparation.
- `default_mke2fs="mke2fs -t ext4 -b 4096"`: fixed ext4 format with 4 KiB block size.
- `convert_test_preamble '' 'large hole extent test' 16k "$default_mke2fs"`: test metadata/init; indicates small test device size parameter (`16k` in harness semantics).
- `convert_test_prep_fs ext4 $default_mke2fs`: creates ext4 filesystem under test.
- `run_check $SUDO_HELPER dd if=/dev/zero of="$TEST_MNT/file" bs=1M count=1 seek=1024`: writes 1 MiB at 1 GiB offset, producing a sparse file with a large hole extent.
- `run_check_umount_test_dev`, `convert_test_do_convert`: unmount then execute conversion flow.

## Dependencies
- Runtime tools: `bash`, `dd`, `mke2fs`, `btrfs-convert`.
- Harness-provided functions/vars from `common` and `common.convert` (`run_check`, `TEST_MNT`, `SUDO_HELPER`, conversion helpers).
- Kernel/filesystem features: ACL support check is mandatory before running.
- Privilege model: relies on root helper wrapper (`$SUDO_HELPER`) and test-device preparation.

## Integration Role
- Located in `convert-tests/006-large-hole-extent`, this is one numbered scenario in the btrfs-progs conversion test suite.
- Acts as a narrow “pinpoint” regression test (as stated in comments), not an exhaustive correctness suite.
- Verifies conversion robustness for sparse-file extent edge cases that could regress in extent mapping/metadata translation code.

## Risks / Gaps
- No post-conversion deep validation (checksums, file content verification, extent shape verification) is performed.
- No option matrix coverage; only one ext4 layout and mkfs profile are exercised.
- Silent `dd` output redirection can hide contextual diagnostics unless harness emits command traces.
- Depends heavily on harness correctness; this script alone does not assert expected btrfs-side state beyond successful command flow.

## Study Notes
- The key trigger condition is sparse-file creation via `seek`; this test is primarily about converter behavior on hole extents, not data integrity breadth.
- Useful follow-up reading for deeper behavior: harness definitions in `common.convert` (for exact `16k` semantics and conversion assertions).
- Because this is minimal by design, complement with broader convert tests when assessing overall conversion safety.
