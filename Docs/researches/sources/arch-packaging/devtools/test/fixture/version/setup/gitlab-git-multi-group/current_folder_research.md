# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group/PKGBUILD`

- Status: `OK`
- Fixture PKGBUILD used by `devtools` version-check tests to model a `pkgbase` split package that pulls multiple GitLab repositories from one group (`kicad/libraries`). It gives parser/test coverage for multi-source git...
- - `pkgbase=kicad-library`, `pkgname=($pkgbase{,-3d})`: split package pattern.

### `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group/nvchecker.assert.toml`

- Status: `OK`
- Tiny assertion fixture configuring `nvchecker` for the same package namespace as the paired PKGBUILD. It defines which git repository should be interpreted as the authoritative version source.
- - Table `[kicad-library]`: matches the PKGBUILD `pkgbase` identity.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
