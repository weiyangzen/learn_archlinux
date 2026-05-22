# Group Research Trace: group-000992-9a948a96f5eb

## Scope
This worker group covered one manifest entry under `sources/base-system/btrfs-progs/tests/fsck-tests/055-super-num-devs-mismatch/`.

## Summary
- Processed artifact type: binary compressed filesystem fixture (`.raw.xz`).
- Research approach: metadata/provenance analysis plus local harness integration tracing (`tests/fsck-tests.sh`, `tests/common`).
- Main conclusion: the fixture is consumed by the generic fsck Type-1 image pipeline (decompress -> restore -> detect corruption -> repair -> recheck).

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/055-super-num-devs-mismatch/default.raw.xz_research.md`
