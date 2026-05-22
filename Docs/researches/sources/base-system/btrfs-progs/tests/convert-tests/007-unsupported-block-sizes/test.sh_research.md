# Research: sources/base-system/btrfs-progs/tests/convert-tests/007-unsupported-block-sizes/test.sh

## Purpose
This shell test verifies that `btrfs-convert` rejects ext4 filesystems created with block sizes smaller than 4 KiB. It covers `1024` and `2048` byte block-size cases and asserts conversion failure behavior.

## Important Symbols And Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared harness helpers and convert-test utilities.
- `check_prereq btrfs-convert`, `check_global_prereq mke2fs`: enforces required tooling before running.
- `setup_root_helper`, `prepare_test_dev`: initializes privileged execution path and test block device.
- Loop variable `bs in 1024 2048`: test matrix for unsupported ext4 block sizes.
- `default_mke2fs="mke2fs -t ext4 -b $bs"`: per-case filesystem creation command.
- `convert_test_preamble ... 16k ...` and `convert_test_prep_fs ext4 ...`: case initialization and fs formatting.
- `run_check $SUDO_HELPER dd ... seek=1024`: writes sparse payload data before conversion attempt.
- `_test_config "EXPERIMENTAL" && [ "$bs" == '2048' ]`: conditionally skips the 2 KiB failure assertion when experimental sectorsize support is enabled.
- `run_mustfail ... "$TOP/btrfs-convert" "$TEST_DEV"`: core expectation that conversion fails.

## Dependencies
- Runtime tools: `bash`, `btrfs-convert`, `mke2fs`, `dd`.
- Harness functions and env from `common` and `common.convert` (e.g., `run_check`, `run_mustfail`, `run_check_umount_test_dev`, `_test_config`).
- Privileged helper wiring via `$SUDO_HELPER` and test device variables like `$TEST_DEV`, `$TEST_MNT`.

## Integration Role
This test sits in the convert-test suite as a negative-coverage guardrail. It ensures unsupported ext4 source geometries do not silently convert, while also documenting an exception path for experimental 2048-byte sectorsize support.

## Risks
- Behavior is config-sensitive: under `EXPERIMENTAL`, `bs=2048` is skipped rather than asserted as failure, so expected outcomes differ by build/test config.
- Uses sparse-file write semantics (`dd ... seek=1024`), which can expose environment/device differences if helper wrappers change.
- Depends on shared harness APIs; changes in `common.convert` can alter intent or diagnostics without local script edits.

## Study Notes
- `convert_test_preamble`’s `16k` argument is likely the test image size/fixture sizing knob; confirm exact semantic in `common.convert` when tracing failures.
- The test explicitly models policy boundary: `<4k` unsupported by default, with a targeted experimental carve-out for `2048`.
