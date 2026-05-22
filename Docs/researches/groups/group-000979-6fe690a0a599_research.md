# Group Research: group-000979-6fe690a0a599

## Group Summary
This group covers fsck test case `040-compressed-nodatasum` in `btrfs-progs`. The pair of files combine a crafted corrupted Btrfs image fixture and a shell harness script that asserts `btrfs check` must fail on that image. The test guards against a historically dangerous state: compressed extents lacking checksum protection.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/test.sh_research.md`

## Manifest Coverage
- `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz`
- `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/test.sh`

All manifest files were inspected locally and documented.
