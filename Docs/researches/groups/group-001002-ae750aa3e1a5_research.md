# Group Research: `group-001002-ae750aa3e1a5`

## Group Summary
This group covers one fsck case directory in btrfs-progs tests (`066-missing-root-orphan-item`) with two complementary artifacts:
- a zero-byte capability marker controlling lowmem repair-path eligibility;
- a compressed binary filesystem fixture used to reproduce and validate the target corruption scenario.

Together they integrate with the generic test harness override flow (`TEST_ARGS_CHECK=--mode=lowmem`) and support stable regression coverage for this specific fsck behavior.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/066-missing-root-orphan-item/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/066-missing-root-orphan-item/default.img.xz_research.md`

## Notes
- No source files were modified.
- Outputs were restricted to `Docs/researches` for this worker group.
