# Group Research: group-000997-7b8475a8b068

## Scope
- Worker slot: `7`
- Files reviewed: `1`
- Domain: btrfs fsck regression testing for degraded RAID5 member-loss scenarios.

## Group Summary
The group contains a single harness-driven shell test that provisions three loop devices, formats RAID5 metadata/data across them, wipes one member, and runs `btrfs check` on a remaining member. It repeats this in three permutations to cover each device as the failed member. The test's value is broad degraded-path smoke coverage with minimal logic, relying heavily on shared test harness primitives and required root-capable tooling.

## Per-file Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/060-degraded-check/test.sh_research.md`
