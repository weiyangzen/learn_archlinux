# Research: sources/base-system/btrfs-progs/tests/misc-tests/023-device-usage-with-missing-device/test.sh

## Purpose
This test validates that `btrfs device usage` does not report absurd slack values (specifically `16.00EiB`) when one device in a multi-device filesystem is missing. It checks behavior in both normal and degraded read-only mounts.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports shared btrfs-progs test harness functions and environment.
- `check_prereq btrfs-image|mkfs.btrfs|btrfs`: hard dependency gates.
- `setup_root_helper`: configures privileged execution wrapper (`$SUDO_HELPER`).
- `setup_loopdevs 2` / `prepare_loopdevs`: allocates two loop-backed block devices.
- `dev1=${loopdevs[1]}`, `dev2=${loopdevs[2]}`: assigns active test devices.
- `mkfs.btrfs -d raid1 -m raid1`: creates a filesystem with data/metadata redundancy so degraded mount is possible.
- `TEST_DEV="$dev1"` + `run_check_mount_test_dev`: mount target device in normal mode.
- `run_check_stdout ... btrfs device usage "$TEST_MNT" | grep -q "slack.*16\\.00EiB" && _fail`: core assertion that rejects the regression signature.
- `wipefs -a "$dev2"` + `losetup -d "$dev2"` + `unset loopdevs[2]`: simulates missing second device.
- `run_check_mount_test_dev -o degraded,ro`: validates behavior when mounting with missing device.
- `cleanup_loopdevs`: releases loop resources.

## Dependencies
- External tools: `btrfs`, `mkfs.btrfs`, `btrfs-image`, `wipefs`, `losetup`, `grep`.
- Test framework contract from `common`: functions such as `run_check`, `run_check_stdout`, `_fail`, mount helpers, and loopdev lifecycle helpers.
- Root/privilege support via `$SUDO_HELPER`.

## Integration Role
- Belongs to btrfs-progs misc test suite case `023-device-usage-with-missing-device`.
- Exercises CLI output correctness around degraded multi-device filesystems, complementing functional mount/usage tests by guarding against output/accounting regressions.
- Intended for automated regression detection in CI or local test runs.

## Risks And Edge Cases
- Output-format coupling: grep assumes `slack` string and `16.00EiB` formatting remain stable; benign output wording changes can break test intent.
- Environment sensitivity: requires loop device support and privileged operations; constrained containers may fail for infra reasons.
- Degraded behavior precondition: relies on RAID1 layout for mount survivability; changes to defaults or mount semantics could alter expected path.
- Partial cleanup risk: if test aborts before cleanup, loop devices may remain attached (mitigated by harness conventions but still operationally relevant).

## Study Notes
- Regression signature is negative-match based: test passes unless impossible-large slack appears.
- It performs the same assertion twice (healthy and degraded mounts), ensuring missing-device accounting does not regress separately from healthy-path reporting.
- The explicit detach and unsetting of `loopdevs[2]` clarifies harness state for subsequent helper calls.
