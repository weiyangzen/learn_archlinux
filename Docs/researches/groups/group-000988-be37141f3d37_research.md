# Group Research: group-000988-be37141f3d37

## Scope summary
Reviewed 2 manifest files under `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used`.

- One file is a zero-byte lowmem eligibility marker used by fsck override logic.
- One file is a compressed binary test fixture consumed by generic fsck image restoration/check flow.

## Group integration notes
- Case `051-invalid-super-bytes-used` is a type-1 fsck test directory (no `test.sh`), so harness functions in `tests/common` drive execution.
- `.lowmem_repairable` is required for lowmem `--repair` runs to include this case when override args are injected.
- `default.img.xz` is decompressed and restored via `btrfs-image -r` before validation and repair checks.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/default.img.xz_research.md`
