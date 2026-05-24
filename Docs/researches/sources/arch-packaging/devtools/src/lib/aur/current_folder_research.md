# Folder Research: sources/arch-packaging/devtools/src/lib/aur

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/aur/drop-from-repo.sh`

- Status: `OK`
- Implements the `pkgctl` helper that migrates an Arch package repository from official repos to AUR: rewrites/sets AUR remote, ensures branch and metadata compatibility, pushes to AUR, optionally disowns package, and r...
- - Include guard: `DEVTOOLS_INCLUDE_AUR_DROP_FROM_REPO_SH` prevents double sourcing.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
