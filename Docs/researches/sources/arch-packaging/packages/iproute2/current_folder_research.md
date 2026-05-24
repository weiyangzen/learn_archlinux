# Folder Research: sources/arch-packaging/packages/iproute2

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 10
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/iproute2/LICENSES`
- `sources/arch-packaging/packages/iproute2/keys`

## Direct File Signals

### `sources/arch-packaging/packages/iproute2/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (e.g., AUR/packaging pipelines). It defines package identity, versioning, dependency graph, sources, and checksums for `iproute2`.
- - `pkgbase = iproute2`, `pkgname = iproute2`

### `sources/arch-packaging/packages/iproute2/.git`

- Status: `OK`
- Git submodule/worktree pointer file that redirects this package directory to a gitdir under the superproject’s `.git/modules/...` hierarchy.
- - Single directive:

### `sources/arch-packaging/packages/iproute2/.nvchecker.toml`

- Status: `OK`
- Version-check configuration for `nvchecker`, defining how to detect new upstream `iproute2` releases.
- - Table: `[iproute2]`

### `sources/arch-packaging/packages/iproute2/0001-make-iproute2-fhs-compliant.patch`

- Status: `OK`
- Downstream patch that adjusts iproute2 install/runtime paths to be more FHS-aligned, separating architecture-independent data from library paths.
- - Patch metadata:

### `sources/arch-packaging/packages/iproute2/LICENSE`

- Status: `OK`
- Repository-local license text for Arch packaging metadata/scripts in this package directory.
- - Copyright holder string:

### `sources/arch-packaging/packages/iproute2/PKGBUILD`

- Status: `OK`
- Canonical Arch build recipe for packaging `iproute2` version `7.0.0-1` from upstream git tag plus one downstream FHS patch.
- - Package identity:

### `sources/arch-packaging/packages/iproute2/REUSE.toml`

- Status: `OK`
- REUSE compliance manifest assigning SPDX copyright/license metadata to file groups in this package directory.
- - `version = 1`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
