# Research: sources/base-system/btrfs-progs/tests/convert-tests/018-fs-size-overflow/test.sh

## Purpose
This test validates that `btrfs-convert` can successfully convert an `ext4` filesystem sized at `64G` without hitting a historical integer multiply overflow that corrupted free-space accounting during conversion.

## Important Symbols And Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness utilities and conversion-specific helpers.
- `check_prereq btrfs-convert`: skips/fails early if converter tool is unavailable.
- `check_global_prereq mke2fs`: requires ext filesystem creation tool.
- `setup_root_helper`: prepares privileged operations (loop/block setup, mkfs, mount/umount).
- `prepare_test_dev 64g`: provisions a 64 GiB test device/image, the key boundary size for this regression.
- `convert_test_prep_fs ext4 mke2fs -t ext4 -b 4096`: creates source ext4 with 4 KiB block size.
- `run_check_umount_test_dev`: ensures clean unmount before conversion.
- `convert_test_do_convert`: executes conversion and implicitly checks success path.

## Dependencies
- Runtime tools: `btrfs-convert`, `mke2fs`.
- Harness-provided functions from `common` and `common.convert`.
- Environment variable: `TEST_TOP` must point to test framework root.
- Privileged/system resources for block device or loopback operations.

## Integration Role
- Located in `convert-tests`, this script is a targeted regression test for a specific overflow/corruption failure mode.
- Uses standardized helper flow, so it integrates into the broader btrfs-progs test runner without custom orchestration.
- Complements generic convert tests by stressing a size-sensitive edge case (64G ext4 source).

## Risks
- Hardcoded size (`64g`) and block size (`4096`) may miss nearby boundary variants where arithmetic behavior also changes.
- Success is inferred through helper behavior; if helper assertions weaken, this test may become less sensitive.
- Requires sufficient disk/loop resources; resource constraints can produce environmental false negatives.

## Study Notes
- The in-file comments document historical behavior: unpatched `btrfs-convert` failed mid-conversion with corrupted free-space cache tree.
- The test is intentionally minimal and relies on shared library semantics, so understanding helper implementations is necessary for deep debugging.
- Good candidate for parameterized extension (e.g., multiple large sizes) if additional overflow boundaries are investigated.
