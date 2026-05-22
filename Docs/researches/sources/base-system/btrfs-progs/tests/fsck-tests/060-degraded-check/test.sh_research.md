# Research: sources/base-system/btrfs-progs/tests/fsck-tests/060-degraded-check/test.sh

## Purpose
This shell test validates that `btrfs check` can run successfully against a degraded RAID5 filesystem after one member device is wiped. It executes three permutations so each of the three devices is removed once.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.
- Prereq gates:
  - `check_prereq btrfs`
  - `check_prereq mkfs.btrfs`
  - `check_global_prereq losetup`
  - `check_global_prereq wipefs`
- Privilege setup: `setup_root_helper` and use of `$SUDO_HELPER` for privileged operations.
- Loop devices:
  - `setup_loopdevs 3`, `prepare_loopdevs`
  - `dev1=${loopdevs[1]}`, `dev2=${loopdevs[2]}`, `dev3=${loopdevs[3]}`
- Core command pattern per run:
  - `mkfs.btrfs -f -m raid5 -d raid5 ...`
  - `wipefs -fa <victim>`
  - `btrfs check <survivor>`

## Dependencies
- External tools: `btrfs`, `mkfs.btrfs`, `losetup`, `wipefs`.
- Test framework functions from `common`: `run_check`, `setup_loopdevs`, `prepare_loopdevs`, `cleanup_loopdevs`, prereq checks, and root helper setup.
- Environment variables likely injected by harness: `TEST_TOP`, `TOP`, `SUDO_HELPER`, `loopdevs`.

## Integration Role
- Sits in `fsck-tests`, so it targets offline consistency-check behavior (`btrfs check`) rather than runtime mount-path behavior.
- Complements RAID5 coverage by asserting degraded-device tolerance across all single-device-loss permutations in a 3-device layout.

## Risks and Edge Cases
- Assumes stable `loopdevs` indexing starting at `1`; if harness indexing changes, victim/survivor mapping breaks.
- Uses `wipefs -fa`, a destructive operation; correctness depends on loopdev isolation from real disks.
- Validates command success paths only; it does not assert detailed output semantics or repaired-state invariants.
- RAID5 behavior can be kernel/userspace-version-sensitive, so sporadic failures may be environmental.

## Study Notes
- The test performs three independent reformat cycles before each degradation scenario, preventing state carryover.
- Degraded-check target is always a surviving device (`dev2`, `dev3`, `dev1` respectively), confirming metadata discoverability from remaining members.
- Cleanup is explicit (`cleanup_loopdevs`), indicating expected ephemeral device lifecycle under harness control.
