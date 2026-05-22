# Research: sources/base-system/btrfs-progs/tests/cli-tests/023-device-delete-force/test.sh

## Purpose
This CLI test validates `btrfs device delete` behavior on a multi-device RAID1 filesystem, specifically comparing normal removal (with warning/wait path) versus forced removal (`--force`, skip-wait path).

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports test harness helpers and environment.
- `setup_root_helper`: configures privilege escalation wrapper (`$SUDO_HELPER`).
- `setup_loopdevs 4` + `prepare_loopdevs`: provisions four loopback block devices for isolated test execution.
- `TEST_DEV=${loopdevs[1]}`: sets primary test device handle expected by common helpers.
- `run_check`: assertion wrapper used for all major commands.
- `"$TOP/mkfs.btrfs" -f -d raid1 -m raid1 "${loopdevs[@]}"`: creates RAID1 data+metadata FS across all four loop devices.
- `"$TOP/btrfs" device delete ... "$TEST_MNT"`: core operation under test, executed in two variants:
  - without `--force` on two devices
  - with `--force` on same two devices
- `dd if=/dev/zero ... bs=100M count=1`: writes data so deletion/rebalance path is non-trivial.
- `filesystem usage -T`: pre/post visibility check around device deletion.

## Dependencies
- External tools: `mkfs.btrfs`, `btrfs`, `dd`, mount/umount support.
- Test harness API from `tests/common` (or equivalent path behind `$TEST_TOP/common`):
  - `run_check`, `run_check_mount_test_dev`, `run_check_umount_test_dev`
  - loop-device lifecycle helpers and cleanup.
- Requires root-capable environment (direct root or configured sudo helper).

## Integration Role
- Located in `tests/cli-tests/023-device-delete-force`, this script is a targeted regression/behavior test in the btrfs-progs CLI test suite.
- It exercises multi-device removal semantics likely tied to user-facing warnings/timeouts and forced bypass behavior.
- It confirms command success and checks filesystem usage before/after deletion in both scenarios.

## Risks / Edge Cases
- The script does not explicitly assert warning text or timeout duration; it only asserts command success. Behavioral regressions in messaging/timing could pass unnoticed.
- Heavy reliance on harness correctness: if `run_check` or mount helpers mask subtle failures, the test may produce false confidence.
- Uses fixed `dd` payload (100M); this may be insufficient to trigger some relocation pressure patterns on different backends.
- Environment-sensitive: loop device availability, kernel btrfs behavior, and privilege configuration can affect reliability.

## Study Notes
- Test structure is duplicated for two flows (normal vs `--force`) with same setup/write/check sequence, making A/B comparison straightforward.
- Device deletion targets `loopdevs[3]` and `loopdevs[2]`, leaving at least one RAID1-capable pairing to keep filesystem viable.
- Cleanup is explicit (`cleanup_loopdevs`) at end, consistent with isolation expectations for CLI test directories.
