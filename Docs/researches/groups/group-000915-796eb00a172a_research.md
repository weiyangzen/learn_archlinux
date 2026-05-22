# Group Research Trace: group-000915-796eb00a172a

## Scope Summary
This group covers one convert-test shell driver and one binary ext2 image fixture under:
`sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/`

Combined, they validate `btrfs-convert` behavior for ext2 backup-superblock migration edge cases, including post-convert integrity and rollback correctness.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhrh.e2image.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/test.sh_research.md`

## Group Observations
- The test’s strength is full lifecycle coverage: ext2 validation -> convert -> btrfs validation -> saved ext2 validation -> rollback -> ext2 validation.
- The binary fixture is highly compressed but expands to a large disk image, signaling intentionally sparse or patterned test data.
- Execution correctness depends on shared harness contracts in `$TEST_TOP/common` and availability of system tools (`e2fsck`, `xzcat`, btrfs utilities).
