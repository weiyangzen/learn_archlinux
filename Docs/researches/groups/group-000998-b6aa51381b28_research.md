# Group Research Trace: `group-000998-b6aa51381b28`

## Scope Summary
This group covers one btrfs-progs fsck regression test directory for scenario `061-out-of-order-inline-backref`. The pair of files forms a standard harness test unit:
- `test.sh` defines the assertion that `btrfs check` must fail on malformed metadata.
- `btrfs_image.img.xz` is the compressed reproducer fixture that encodes the corruption case.

Together, they enforce detection of out-of-order inline backref items, preserving behavior motivated by a historical ntfs2btrfs-generated corruption report.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/btrfs_image.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/test.sh_research.md`

## Notes
- Binary fixture was handled with metadata/provenance analysis (type, size, stream details, context) rather than content decoding.
- Output tree preserves source path shape under `Docs/researches/sources/...` as required.
