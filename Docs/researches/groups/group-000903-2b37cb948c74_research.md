# Group Research Trace: group-000903-2b37cb948c74

## Scope
Manifest contains 1 source file from btrfs-progs CLI tests, focused on `btrfs filesystem usage` ratio/allocation reporting.

## Files Reviewed
- `sources/base-system/btrfs-progs/tests/cli-tests/016-btrfs-fi-usage/test.sh`

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/cli-tests/016-btrfs-fi-usage/test.sh_research.md`

## Group Summary
The reviewed file is a targeted regression test that provisions four loop devices and verifies `btrfs fi usage -b` reports expected `Data ratio` and per-device allocation math across DUP, RAID1 variants, RAID0, RAID5, and RAID6. Main maintenance risk is brittle text parsing tied to exact CLI output formatting and one stale raid0 error message string.
