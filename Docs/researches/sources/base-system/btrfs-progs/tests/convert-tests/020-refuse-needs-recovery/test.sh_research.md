# Research: sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/test.sh

## Purpose
Defines convert test `020-refuse-needs-recovery`: ensure `btrfs-convert` fails on an ext filesystem image with `needs_recovery` set.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test framework functions and variables.
- `check_prereq btrfs-convert` and `check_prereq btrfs`: enforce required binaries/features before execution.
- `setup_root_helper`, `prepare_test_dev`: initialize privileged helper and test block device setup.
- Overridden `check_image()`:
- Reads ext filesystem features using `dumpe2fs`.
- Verifies presence of `needs_recovery`; calls `_fail` if missing.
- Calls `run_mustfail "convert worked on unclean image" "$TOP/btrfs-convert" "$TEST_DEV"` to enforce refusal behavior.
- Removes temporary test device file via `rm -f "$TEST_DEV"`.
- `check_all_images`: drives execution across fixture image(s) in the directory.

## Dependencies
- Shared harness file: `$TEST_TOP/common`.
- External tools: `dumpe2fs`, `btrfs-convert`.
- Harness helpers/macros: `run_check_stdout`, `_fail`, `run_mustfail`, and image iteration utilities.

## Integration Role
- Fits into `btrfs-progs/tests/convert-tests` as a targeted negative test for unclean ext input handling.
- Couples with local fixture `ext4.raw.xz`; behavior assurance depends on fixture containing `needs_recovery`.

## Risks
- Tight parsing dependency on `dumpe2fs` output text (`grep 'Filesystem features'`) can be brittle if output format changes.
- If prerequisites are present but incompatible versions alter semantics, false positives/negatives are possible.
- Cleanup only removes `$TEST_DEV`; broader environment hygiene relies on shared harness.

## Study Notes
- The test is intentionally small and overrides only `check_image()`, reusing common setup/iteration logic.
- This pattern is useful for adding new conversion edge-case tests with minimal boilerplate.
