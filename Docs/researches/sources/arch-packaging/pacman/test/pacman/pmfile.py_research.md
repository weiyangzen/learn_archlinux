# Research: sources/arch-packaging/pacman/test/pacman/pmfile.py

## Purpose
Utilities for materializing explicit files into test roots and tracking pre/post mutation snapshots.

## Important symbols/config
- `pmfile(path, content, mode=0o644)`:
  - `mkfile(root)` creates parent dirs, writes content with trailing newline normalization, applies mode.
- `snapshot(root, name)`:
  - Captures `md5` + `(mtime, ctime)` via `os.lstat`.
  - `ismodified()` compares stored vs current checksum/timestamps.

## Dependencies
- Internal: `util` (checksum + verbose logging).
- Standard: `os`, `stat`.

## Integration role
- Used by `pmtest` for filesystem fixture injection and by rule engine for `FILE_MODIFIED` assertions.

## Risks
- Modification detection depends on both hash and timestamps; metadata-only changes can trigger modifications as intended, but coarse timestamp resolution on some filesystems can still be tricky.

## Study notes
- Snapshot object intentionally uses `lstat` so symlink metadata changes are observable.
