# Group Research Trace: `group-000976-cbf5287f3e4a`

## Scope
Manifest contained 1 source file under `sources/base-system/btrfs-progs/tests/fsck-tests/037-freespacetree-repair/`.

## Group Summary
This group centers on a targeted fsck regression test that corrupts free-space-tree metadata in two forms (bitmap and extent) and verifies that `btrfs check` can repair each case. The test is environment-sensitive to kernel free-space-tree support and relies on internal corruption tooling from the btrfs test framework.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/037-freespacetree-repair/test.sh_research.md`
