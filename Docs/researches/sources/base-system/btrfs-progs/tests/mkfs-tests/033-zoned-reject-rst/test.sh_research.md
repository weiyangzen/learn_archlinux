# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/033-zoned-reject-rst/test.sh

Source group: `group-001126-f3668df19ad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/033-zoned-reject-rst/test.sh`

### Purpose
Regression/behavior test for `mkfs.btrfs` on **zoned** devices, ensuring non-experimental builds reject `raid-stripe-tree` (RST) and reject unsupported data profiles that could imply RST usage.

### Important symbols and configuration
- `source "$TEST_TOP/common"`: pulls shared test harness helpers and env.
- `check_regular_build`: gates test to regular (non-experimental) build expectations.
- `setup_root_helper`: prepares privileged command wrapper (`$SUDO_HELPER`).
- `setup_nullbdevs 4 128 4` + `prepare_nullbdevs`: creates 4 null block devices for controlled multi-device mkfs testing.
- `nullb_devs`: array of test devices passed to `mkfs.btrfs`.
- `profiles="dup raid1 raid1c3 raid1c4 raid10"`: profiles expected to be rejected under zoned in this build mode.
- `run_check`: asserts command success.
- `run_mustfail "<msg>" <cmd>`: asserts command failure with contextual label.

### Dependencies
- Test framework functions from `common` (not defined locally).
- Built `mkfs.btrfs` binary at `"$TOP/mkfs.btrfs"`.
- Root-capable execution path (`$SUDO_HELPER`).
- Null block device support in test environment.

### Integration role
This test sits in `mkfs-tests` and validates policy boundaries for feature/profile combinations:
- Allowed baseline zoned formats (`-d single -m single`, and metadata `DUP` case).
- Explicit rejection of `-O zoned,raid-stripe-tree`.
- Rejection of additional zoned profiles in regular builds.
- Continued rejection of legacy unsupported `raid5/raid6` regardless of experimental toggles.

It protects against accidental feature enablement changes in mkfs option handling.

### Risks / fragility
- Behavior is tightly coupled to build mode (`check_regular_build`); changing build gating semantics can invalidate expectations.
- Uses exact failure intent strings only as test labels, so diagnostics rely on harness behavior rather than checking specific stderr text.
- Depends on nullbdev setup reliability and sufficient kernel support.

### Study notes
- Key invariant: zoned support here is intentionally conservative; RST is not permitted in this path.
- Useful follow-up: compare with any experimental-build counterpart tests to understand intended transition path for zoned + advanced RAID profiles.


