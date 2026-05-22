# Group Research Trace: `group-000955-a2fd90169592`

## Scope Summary
Worker slot `13` processed two manifest files under `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/`:
- one binary fixture image (`default_case.raw.xz`)
- one shell test driver (`test.sh`)

The pair forms a focused fsck regression test: extract crafted image, run `btrfs check`, assert output contains `crossing stripe boundary`.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/default_case.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/test.sh_research.md`

## Notes
- Binary file was handled with metadata/provenance reporting (type, size, xz structure, hash, contextual role).
- No files outside `Docs/researches/` were modified.
