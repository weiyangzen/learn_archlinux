# Group Research Trace: group-000981-1dd9479ddc49

## Scope Summary
This group covers one btrfs fsck regression case directory: `042-half-dropped-inode`.

- One binary fixture (`default.raw.xz`) provides a captured raw filesystem state reproducing half-dropped orphan inode behavior.
- One harness script (`test.sh`) integrates that fixture with the shared btrfs-progs fsck test framework.
- Together they validate that `btrfs check` does not emit false positives for transient/stale inode accounting during orphan cleanup.

## Per-File Research Outputs
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode/default.raw.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode/test.sh_research.md`

## Notes
- Binary file was handled as metadata/provenance analysis (path, size, type, digest, compression stats, and context), per contract.
- No files outside `Docs/researches` were modified.
