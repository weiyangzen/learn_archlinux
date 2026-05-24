# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/PKGBUILD`

- Status: `OK`
- This is a test fixture `PKGBUILD` used by devtools version-check/test logic. It models a split package (`kicad-library` and `kicad-library-3d`) whose source tarball comes from a GitLab archive URL in a nested/grouped...
- - `pkgbase=kicad-library`

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/nvchecker.assert.toml`

- Status: `OK`
- This fixture assertion file defines expected nvchecker-style source metadata for the `kicad-library` package, mapping it to a git upstream. It is likely used to verify that version-check setup code resolves the PKGBUI...
- - TOML table: `[kicad-library]`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
