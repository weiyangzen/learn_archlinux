# Research: sources/base-system/btrfs-progs/tests/cli-tests/016-btrfs-fi-usage/test.sh

## Purpose
This shell test validates that `btrfs filesystem usage -b` reports expected per-profile data ratio and per-device allocated usage for multiple data profiles (`dup`, `single`, `raid1`, `raid1c3`, `raid1c4`, `raid0`, `raid5`, `raid6`).

## Important Symbols and Logic
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `setup_root_helper`, `setup_loopdevs 4`, `prepare_loopdevs`: provisions a root/sudo helper and exactly four loop devices for deterministic profile math.
- `TEST_DEV=${loopdevs[1]}`: designates one loop device as the primary test device for mount helpers.
- `report_numbers()`:
  - Runs `btrfs filesystem usage -b "$TEST_MNT"`.
  - Parses output via `awk` to extract:
    - `Data ratio` value.
    - Data chunk size from `Data,(DUP|RAID...|single)` line.
    - First subsequent device allocation value.
  - Returns three fields: `<ratio> <chunk_size> <device_alloc>`.
- `test_dup()`:
  - Formats with `-ddup`.
  - Asserts `device_alloc == 2 * chunk_size` and `ratio == 2.00`.
- `test_raid1()`:
  - Iterates tuple list: `single,1.00`, `raid1,2.00`, `raid1c3,3.00`, `raid1c4,4.00`.
  - Asserts `device_alloc == chunk_size` (mirrored copies spread across devices, per-device allocation equals one chunk unit in this setup) and expected ratio.
- `test_raid0()`:
  - Formats with `-draid0` on 4 devices.
  - Asserts `device_alloc == chunk_size / 4` and ratio `1.00`.
- `test_raid56()`:
  - Iterates tuples `raid5,1.33,3` and `raid6,2.00,2`.
  - Asserts `device_alloc == chunk_size / divisor` where divisor encodes data/parity layout assumptions for 4 devices.
  - Asserts expected ratio.
- End-to-end flow: run all tests then `cleanup_loopdevs`.

## Dependencies
- External tools/binaries:
  - `bash`, `awk`.
  - Test-built `btrfs` and `mkfs.btrfs` binaries under `$TOP`.
  - Loop device support and mount privileges (`SUDO_HELPER`).
- Harness-provided functions/vars from `tests/common`:
  - `check_prereq`, `run_check`, `run_check_stdout`, `run_check_mount_test_dev`, `run_check_umount_test_dev`, `run_check_mkfs_test_dev`, `_fail`, `loopdevs`, `TEST_MNT`, `TEST_TOP`, `TOP`.

## Integration Role
- Located in `tests/cli-tests`, this is a CLI behavior regression test ensuring `filesystem usage` output semantics stay stable across profile implementations.
- It specifically guards user-visible reporting consistency, not just on-disk correctness.

## Risks and Fragility
- Parsing is output-format sensitive (`awk` patterns assume exact token positions and specific `Data,...` label formatting).
- The script uses exact string ratios (`1.33`, `2.00`, etc.); small formatting or rounding changes in `btrfs fi usage` output can cause false negatives.
- `raid0` failure message says "must be 1.5" while assertion expects `1.00`; message appears stale and can mislead debugging.
- Integer arithmetic assumptions (`chunk_size / 3`, `/4`) depend on current allocator/profile layout behavior for a 4-device topology.

## Study Notes
- Good reference test for understanding how btrfs-progs defines and exposes “Data ratio” in CLI output.
- Demonstrates reusable tuple-driven profile checks in shell tests.
- If extending for new profiles, update both the `awk` profile regex and per-profile expected arithmetic.
