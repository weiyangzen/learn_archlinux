# Group Research Trace: `group-000914-bcbe8f5ae591`

## Scope Summary
This group covers three binary ext2 image fixtures in:
`sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/`

All three are `.e2image.raw.xz` artifacts used by the local btrfs-progs convert regression harness (`test.sh`) to validate backup-superblock migration robustness through convert, integrity checks, mount verification of saved ext2 image, and rollback.

## Group-Level Observations
- All fixtures are XZ-compressed ext2 raw images with very small compressed size (~84.5 KiB) versus uncompressed size (`512.0 MiB`), consistent with sparse/image test data.
- Each fixture has a distinct filesystem UUID, indicating separate handcrafted filesystem instances rather than duplicate payloads.
- These artifacts are not source code; their research emphasis is provenance, test integration role, and risk of fixture drift.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhdrd.e2image.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhrh.e2image.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhdrd.e2image.raw.xz_research.md`
