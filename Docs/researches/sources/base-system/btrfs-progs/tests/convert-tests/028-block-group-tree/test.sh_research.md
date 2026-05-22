# Research: sources/base-system/btrfs-progs/tests/convert-tests/028-block-group-tree/test.sh

## Purpose
Validates that `btrfs-convert` can convert an `ext4` filesystem with the block-group-tree feature enabled, then confirms the on-disk superblock advertises `BLOCK_GROUP_TREE`.

## Important Symbols / Config
- `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports shared test harness and conversion helpers.
- `setup_root_helper`, `prepare_test_dev`: sets up privileged/device test context.
- `check_global_prereq mkfs.ext4`, `check_prereq btrfs-convert`, `check_prereq btrfs`: required tool gates.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates source ext4 filesystem (4 KiB blocks).
- `run_check_umount_test_dev`: ensures clean unmounted state before conversion.
- `convert_test_do_convert bgt 16384`: performs conversion with block-group-tree option via harness helper.
- `run_check_stdout "$TOP/btrfs" inspect-internal dump-super "$TEST_DEV" | grep -q "BLOCK_GROUP_TREE" || _fail ...`: asserts feature flag is present.

## Dependencies
- Runtime tools: `mkfs.ext4` (e2fsprogs), `btrfs-convert`, `btrfs`.
- Harness-provided variables/functions from `common`/`common.convert` (`$TEST_TOP`, `$TOP`, `$TEST_DEV`, `_fail`, `run_check_stdout`, conversion helpers).
- Linux environment capable of block-device test operations with required privileges.

## Integration Role
- Located in `btrfs-progs` convert test suite at `tests/convert-tests/028-block-group-tree/`.
- Provides a focused regression/feature check for block-group-tree support during ext4-to-btrfs conversion.
- Follows shared test-harness pattern, intended for suite orchestration rather than standalone usage.

## Risks
- Coupled to textual output token `BLOCK_GROUP_TREE`; CLI output changes may cause false negatives.
- Sensitive to host/test environment readiness (root/device/tooling).
- Argument semantics (`16384`) are hidden in shared helper implementation, which can change behavior indirectly.

## Study Notes
- Script is minimal (584 bytes) and mostly declarative; core behavior is in harness helpers.
- Verification is stronger than exit-code-only checks because it inspects persisted superblock metadata.
- File type/provenance: ASCII Bash script, executable (`file` reports Bourne-Again shell script text).
