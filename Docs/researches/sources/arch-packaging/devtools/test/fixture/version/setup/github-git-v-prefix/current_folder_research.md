# Folder Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/PKGBUILD`

- Status: `OK`
- This `PKGBUILD` is a test fixture for version/setup logic in `devtools`, specifically a GitHub git-source tag format that uses a `v` prefix (`#tag=v${pkgver}`). It provides deterministic input for parsing and validati...
- - `pkgname=vim`

### `sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/nvchecker.assert.toml`

- Status: `OK`
- This assertion fixture defines expected `nvchecker` configuration for the companion PKGBUILD: version tracking from a Git source with a required `v` prefix.
- - Table: `[vim]`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
