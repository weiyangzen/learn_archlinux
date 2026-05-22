# Research: sources/base-system/btrfs-progs/tests/convert-tests/016-invalid-large-inline-extent/test.sh

## Purpose
This test validates that `btrfs-convert` does not produce or accept an invalid oversized inline extent during ext4-to-btrfs conversion, and that conversion/rollback safety checks preserve data structures when such a condition is possible.

## Important Symbols and Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports the shared test harness, helper wrappers, device/mount setup utilities, and conversion helpers.
- `check_prereq btrfs-convert`: ensures conversion tool exists before running.
- `check_global_prereq mke2fs`: ensures ext filesystem creation tool is available globally.
- `setup_root_helper`: configures privileged command runner (`$SUDO_HELPER`).
- `prepare_test_dev`: allocates/prepares the test block device.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates an ext4 filesystem using 4 KiB blocks.
- `run_check $SUDO_HELPER dd if=/dev/zero bs=2k count=3 of="$TEST_MNT/file1"`: writes a 6 KiB file intended to exceed inline extent limits.
- `run_check_umount_test_dev`: unmounts test device before conversion.
- `convert_test_do_convert`: runs conversion flow and invokes `btrfs check` as part of validation.

## Dependencies
- Shell: `bash`.
- External binaries: `btrfs-convert`, `mke2fs`, `dd`.
- Harness-defined environment/funcs from `common` and `common.convert`, including: `run_check`, mount paths, sudo abstraction, convert pipeline, and cleanup logic.

## Integration Role
- Located under `tests/convert-tests/016-invalid-large-inline-extent`, this is a targeted regression/behavior test in the btrfs-progs conversion suite.
- It contributes negative/edge validation for inline extent sizing during conversion and ensures `btrfs check` catches format issues during test execution.

## Risks and Edge Cases
- Assumes inline extent size policy tied to generated 6 KiB file on 4 KiB ext4 block setup; behavior could shift if conversion heuristics or inline limits change.
- Relies on harness internals (`convert_test_do_convert` calling `btrfs check`); if harness behavior changes, this test intent may silently weaken.
- Device/mount preparation errors are delegated to shared helpers; local script has minimal direct diagnostics.

## Study Notes
- The test is intentionally compact and delegates almost all lifecycle work to shared conversion helpers.
- Key intent is encoded in comments: create a non-inline candidate file, then verify convert/check pipeline exposes invalid inline extent conditions.
- Useful companion study targets (not in this manifest) are `common.convert` and `convert_test_do_convert` implementation to confirm exact failure expectations and rollback assertions.
