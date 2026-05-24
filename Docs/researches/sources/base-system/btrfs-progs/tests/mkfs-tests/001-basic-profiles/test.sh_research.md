# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/001-basic-profiles/test.sh

Source group: `group-001094-8a0548174fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/001-basic-profiles/test.sh`

### Purpose
Validates `mkfs.btrfs` behavior across many data/metadata block-group profile combinations on loop devices, then sanity-checks resulting filesystems with `btrfs check`, mount/read operations, and usage/df reporting.

### Important Symbols / Configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness helpers (`run_check`, `_fail`, setup/cleanup helpers, logging).
- `setup_loopdevs 4`, `prepare_loopdevs`, `cleanup_loopdevs`: creates and manages 4 loop-backed devices for multi-device profile tests.
- `dev1=${loopdevs[1]}`: primary single-device target used in most checks.
- `test_do_mkfs()`:
  - Runs `mkfs.btrfs -f ...`.
  - Fails if `btrfs check` output contains `warning` (case-insensitive).
- `test_get_info()`:
  - Runs `inspect-internal dump-super`, `btrfs check`, mounts read-only, checks `filesystem df`, `filesystem usage`, `device usage`.
  - Explicitly fails if `filesystem df` reports `Multiple block group profiles detected`.
  - Uses `cond_wait_for_loopdevs` to mitigate a known kernel behavior around SINGLE vs single-device RAID0 chunk handling.
- Profile matrix:
  - Single-device: `single`, `dup`, `--mixed` variants.
  - Multi-device: `single`, `raid0/1/10/5/6`, `dup`, with and without `--mixed`.
- Feature gating:
  - `raid1c3/raid1c4` mount tests only when `/sys/fs/btrfs/features/raid1c34` exists; otherwise only mkfs/check is executed.
  - Non-standard profile combos (`single-device raid0`, `two-device raid10`) run only on kernel `>= 5.13`.

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `mount`, `umount`, `grep`, shell utils.
- Test harness env/functions from `common` (not defined in this file).
- Privilege path via `$SUDO_HELPER`.
- Kernel/sysfs feature exposure (`/sys/fs/btrfs/features/raid1c34`) and minimum kernel version checks.

### Integration Role
Acts as a core compatibility/regression test in mkfs profile coverage:
- Ensures profile combinations are creatable and structurally consistent.
- Verifies post-mkfs state is mountable/readable and free of profile-mixing artifacts.
- Adapts expectations to kernel feature availability to keep test runnable across environments.

### Risks / Fragility
- Output-string coupling: fails based on presence of `warning` and a specific df message; wording changes in tools can break tests.
- Kernel-behavior variance: comments already acknowledge temporary chunk/profile quirks.
- Environment sensitivity: requires loop devices, root/sudo path, and mount permissions.
- Partial coverage when features are missing (`raid1c34` path skips mount verification).

### Study Notes
- Good example of matrix-style filesystem-profile testing with capability gates.
- `test_get_info` is the key invariant checker; understanding why each command is run clarifies expected mkfs postconditions.
- The conditional paths document backward-compat behavior and evolving kernel support boundaries.

