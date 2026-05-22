# Group Research: group-000972-c2afda6600f1

## Group Summary
This group covers one fsck negative-test case in btrfs-progs: `034-bad-inode-flags`. The case combines a binary corruption fixture (`default_case.img`) and a compact harness-driven shell test (`test.sh`) that requires `btrfs check` to fail on invalid inode flags.

## Files Reviewed
- `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/default_case.img` (binary fixture, 4096 bytes)
- `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/test.sh` (bash test driver)

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/default_case.img_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/test.sh_research.md`

## Integration Notes
- `test.sh` sources common harness utilities, checks prerequisite availability, and delegates image iteration to `check_all_images`.
- `default_case.img` is consumed as golden corruption data to exercise checker validation on inode flags not representable via normal interfaces.
