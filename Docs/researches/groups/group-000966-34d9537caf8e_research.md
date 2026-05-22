# Group Research Trace: `group-000966-34d9537caf8e`

## Scope
Processed worker slot 14 manifest for `learn_archlinux` with two files under:
`sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes/`

## Group Summary
This group defines one Btrfs fsck regression case composed of:
- a compressed binary fixture representing a superblock/device-size mismatch with unaligned sizing,
- a harness-driven Bash script validating repair (`rescue fix-device-size`), idempotency, checker success, and mountability.

Together they test operational recovery for a specific device metadata inconsistency and help prevent regressions in Btrfs rescue/check flows.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes/dev_and_super_mismatch_unaligned.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes/test.sh_research.md`

## Notes
- Binary file was documented via metadata/provenance and integration context (no content-level decoding embedded in report).
- No files outside `Docs/researches` were modified.
