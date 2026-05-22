# Research: sources/arch-packaging/pacman/test/pacman/pmpkg.py

## Purpose
In-memory Arch package model plus archive generation/install helpers for pactest fixtures.

## Important symbols/config
- `pmpkg(name, version="1.0-1")` fields mirror package metadata:
  - desc/group/license/depends/optdepends/conflicts/provides/replaces
  - files/backup/install script function bodies
  - size/csize/isize/md5/pgpsig and reason/install dates
- Naming helpers: `fullname()`, `filename()`, `parse_filename()`.
- Archive generation:
  - `makepkg(path=None, fileobj=None)` writes `.PKGINFO`, optional `.INSTALL`, then tar members for declared file tree.
  - Supports directory entries, symlinks, and mode annotations from `util.getfileinfo`.
- Validation/finalization:
  - `finalize()` auto-adds missing parent directories and rejects absolute/duplicate path conflicts.
- Local DB helpers:
  - `filelist()`, `local_backup_entries()`, `installfile()`.

## Dependencies
- Internal: `util`.
- Standard: `tarfile`, `io.BytesIO`, `os`.

## Integration role
- Primary fixture format abstraction consumed by `pmtest` and serialized by `pmdb`.

## Risks
- File payload content defaults to `"<name>\n"` convention; good for deterministic tests but unlike real package payloads.
- Uses gzip tar output fixed to `GNU_FORMAT`; cross-tool nuances may matter for edge-case metadata tests.

## Study notes
- `finalize()` is critical; many tests rely on implicit parent directory insertion for realistic package trees.
