# Research: `test.sh`

## Source
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes/test.sh`
- Type: Bash test script
- Size: 653 bytes

## Purpose
Executes fsck/rescue regression coverage for an image with unaligned superblock/device-size mismatch. It verifies repair, idempotency of the repair command, post-repair consistency checks, and mount viability.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness functions/env.
- `check_prereq btrfs`: hard prereq for running Btrfs CLI tests.
- `setup_root_helper`: prepares privileged execution helper.
- `check_all_images`: validates image prerequisites.
- `TEST_DEV=$(extract_image "./dev_and_super_mismatch_unaligned.raw.xz")`: materializes test fixture.
- `run_check "$TOP/btrfs" rescue fix-device-size "$TEST_DEV"`: invoked twice; first should repair, second should find no issue.
- `run_check "$TOP/btrfs" check "$TEST_DEV"`: asserts checker success after repair.
- `run_check_mount_test_dev` / `run_check_umount_test_dev "$TEST_MNT"`: mount/unmount smoke verification.
- `rm -- "$TEST_DEV"`: explicit cleanup of restored image/device file.

## Dependencies
- Shared harness API from `tests/common` (variables such as `TEST_TOP`, `TOP`, `TEST_MNT`; functions listed above).
- Local fixture: `dev_and_super_mismatch_unaligned.raw.xz`.
- Built or provided Btrfs binary at `$TOP/btrfs`.
- Root-capable environment for mount and potential device operations.

## Integration Role
Part of Btrfs `fsck-tests` suite, specifically case `028-unaligned-super-dev-sizes`. It links a crafted fixture to repair/check execution flow and contributes regression safety for `rescue fix-device-size` behavior.

## Risks
- Implicit assumptions about command output/exit behavior are hidden inside `run_check`; harness changes can alter effective expectations.
- Script relies on privileged operations; CI/container environments without required permissions may fail for environmental reasons.
- If cleanup fails, residual loop/device artifacts may affect subsequent tests.

## Study Notes
- Test design emphasizes behavior sequence rather than output text matching.
- The second `fix-device-size` call is an idempotency guard and should remain if test is refactored.
- Mount test confirms practical usability, not only metadata-level consistency.
