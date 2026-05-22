# Group Research Trace: group-000953-8e025ef9a23d

## Scope
Manifest-covered directory:
- `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/`

Files reviewed:
1. `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/.lowmem_repairable`
2. `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/default_case.img.xz`

## Group Summary
This group is a data-driven fsck test fixture bundle:
- `.lowmem_repairable` is an empty harness beacon enabling lowmem repair-path eligibility.
- `default_case.img.xz` is the compressed filesystem image payload used to reproduce/check the target corruption behavior.

Together, they bind harness scheduling semantics (beacon) with reproducible corrupted input (image fixture).

## Per-file Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/.lowmem_repairable_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/default_case.img.xz_research.md`

## Notes
- Binary artifact was documented via metadata/provenance (type, size, checksum, compression structure) rather than decoded content.
- Local harness context for lowmem beacon behavior was corroborated from repository test documentation and shared test config.
