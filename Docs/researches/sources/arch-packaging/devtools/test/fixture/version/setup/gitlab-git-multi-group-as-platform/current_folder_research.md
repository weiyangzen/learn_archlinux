# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/PKGBUILD`

- Status: `OK`
- This `PKGBUILD` is a test fixture for devtools version-check logic. It models a split package (`kicad-library` and `kicad-library-3d`) whose sources are fetched from multiple GitLab repositories under a nested group p...
- - `pkgbase=kicad-library`, `pkgname=($pkgbase{,-3d})`: split-package shape.

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/nvchecker.assert.toml`

- Status: `OK`
- This assertion fixture defines the expected nvchecker source mapping for `kicad-library` using GitLab with a multi-segment namespace, used by devtools tests to validate version-source inference in "as-platform" scenar...
- - `[kicad-library]`: package key expected to match `pkgbase` from `PKGBUILD`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
