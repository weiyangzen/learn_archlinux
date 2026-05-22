# Group Research Trace: `group-000987-ab8334138fc4`

## Scope
Manifest covered 2 files under:
- `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/`

## Group Summary
- This group documents one control marker file and one compressed binary test image used by btrfs-progs fsck test case `050-invalid-block-group-used`.
- The marker (`.lowmem_repairable`) communicates lowmem-repair eligibility to test policy.
- The image (`default.img.xz`) is the actual crafted corruption fixture consumed by generic fsck test helpers after decompression/restore.

## Per-file Research Docs Written
1. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/.lowmem_repairable_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/default.img.xz_research.md`

## Notes
- Binary/unreadable handling requirement was applied to `default.img.xz` via metadata/provenance reporting (type, size, compression details, harness context).
- No files outside `Docs/researches` were modified.
