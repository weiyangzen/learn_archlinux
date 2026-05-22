# Group Research: group-001000-ca8f6e91b1d4

## Scope Summary
This group covers one fsck test case directory in `btrfs-progs` focused on deprecated inode-cache detection:
- A binary XZ-compressed filesystem fixture (`4k_nodesize.img.xz`)
- A shell harness test (`test.sh`) that requires `btrfs check` to fail on that fixture

Together they define a negative regression test ensuring deprecated inode-cache metadata is treated as an error.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/4k_nodesize.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/test.sh_research.md`

## Group-Level Notes
- Test behavior is intentionally harness-driven (`check_all_images` + `run_mustfail`).
- The fixture is small and opaque to generic file signature tooling; provenance/size/type were recorded for reproducibility.
