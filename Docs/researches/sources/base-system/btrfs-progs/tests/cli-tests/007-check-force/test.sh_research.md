# Research: sources/base-system/btrfs-progs/tests/cli-tests/007-check-force/test.sh

## Purpose
This CLI test validates `btrfs check` behavior on a mounted filesystem, specifically that:
- running `btrfs check` on a mounted device fails without `--force`
- `--force` allows running on a mounted device
- `--force --repair` is accepted in the mounted state
- normal `btrfs check` still works after unmounting

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports shared test harness functions and environment.
- `check_prereq mkfs.btrfs` and `check_prereq btrfs`: skips/fails early if required binaries are unavailable.
- `setup_root_helper`: configures privileged execution helper (via `$SUDO_HELPER`).
- Loop device workflow:
  - `setup_loopdevs 1`
  - `prepare_loopdevs`
  - `TEST_DEV=${loopdevs[1]}`
- Test actions:
  - `run_check_mkfs_test_dev`
  - `run_check_mount_test_dev`
  - `run_mustfail ... btrfs check "$TEST_DEV"`
  - `run_check ... btrfs check --force "$TEST_DEV"`
  - `run_check ... btrfs check --force --repair "$TEST_DEV"`
  - `run_check_umount_test_dev`
  - post-unmount checks with and without `--force`
- `cleanup_loopdevs`: final resource cleanup.

## Dependencies
- Internal: test framework in `$TEST_TOP/common` (provides helper functions and variables like `TOP`, `SUDO_HELPER`, `loopdevs`).
- External runtime tools: `mkfs.btrfs`, `btrfs`, loop device support, privilege escalation path suitable for root-required operations.
- Kernel/device behavior dependency: test explicitly relies on real loop block device semantics rather than direct file backing behavior.

## Integration Role
- Located in `btrfs-progs/tests/cli-tests`, this is a regression-style behavior test for command-line safety guards.
- Covers a sensitive operational path (`check` against mounted filesystem) and verifies force-gated behavior before and after mount state transitions.
- Acts as a guardrail against accidental behavior changes in argument handling and mounted-device detection logic.

## Risks / Fragility
- Environment-coupled: requires loop device setup and root-capable helper; can fail on constrained CI/sandbox systems.
- Assumes stable mount-state detection semantics in `btrfs check`; behavioral shifts may break expectations.
- Uses indexed `loopdevs[1]`; depends on harness array conventions.
- `--repair` on mounted filesystem is tested for command success path, but repair semantics are inherently high-risk if used outside isolated test devices.

## Study Notes
- The core assertion is negative-then-positive: fail without `--force`, pass with `--force`.
- Comment in file documents why loop devices are mandatory: exclusive open mode differs between direct file access and `/dev/loop*`.
- Good candidate for pairing with nearby CLI tests to map full `btrfs check` option/mount-state matrix.
