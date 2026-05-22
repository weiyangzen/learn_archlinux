# Group Research Trace: group-000928-6963b5c1a506

## Scope
Manifest entries processed: 1
Worker slot: 15

## Group Summary
This group contains one Btrfs convert regression shell test that stresses ext4-to-Btrfs conversion on a nearly full 1 GiB device. The test uses staged `fallocate` growth to force late allocations near filesystem boundaries, then runs conversion plus integrity checking to detect boundary/extent calculation bugs.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/017-fs-near-full/test.sh_research.md`

## Notes
- All requested files in manifest order were read locally.
- Outputs were limited to `Docs/researches` for this group.
