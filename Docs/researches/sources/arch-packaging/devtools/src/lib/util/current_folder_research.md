# Folder Research: sources/arch-packaging/devtools/src/lib/util

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/util/git.sh`

- Status: `OK`
- Utility wrapper for small Git-related operations used by devtools scripts, especially deterministic patch extraction and SSH preflight checks against the configured GitLab host.
- - `DEVTOOLS_INCLUDE_UTIL_GIT_SH`: include guard preventing double sourcing.

### `sources/arch-packaging/devtools/src/lib/util/makepkg.sh`

- Status: `OK`
- Encapsulates common `makepkg`-driven workflows for source package generation, integrity checksum regeneration, and loading `makepkg.conf` into the calling shell environment.
- - `DEVTOOLS_INCLUDE_UTIL_MAKEPKG_SH`: include guard.

### `sources/arch-packaging/devtools/src/lib/util/pacman.sh`

- Status: `OK`
- Provides repository metadata helpers backed by a local pacman DB cache for deriving repo/package relationships from PKGBUILD and pkgbase inputs.
- - `DEVTOOLS_INCLUDE_UTIL_PACMAN_SH`: include guard.

### `sources/arch-packaging/devtools/src/lib/util/pkgbuild.sh`

- Status: `OK`
- Implements mutation helpers for PKGBUILD version fields and integrity checksum blocks, using makepkg schema/hash knowledge where needed.
- - `DEVTOOLS_INCLUDE_UTIL_PKGBUILD_SH`: include guard.

### `sources/arch-packaging/devtools/src/lib/util/srcinfo.sh`

- Status: `OK`
- Generates `.SRCINFO` content/files from PKGBUILD, with parallelized section generation for split packages to improve performance.
- - `DEVTOOLS_INCLUDE_UTIL_SRCINFO_SH`: include guard.

### `sources/arch-packaging/devtools/src/lib/util/term.sh`

- Status: `OK`
- Terminal UX utility layer for cursor control, multi-line erase, animated spinner rendering with status-file handoff, and simple yes/no prompting.
- - `DEVTOOLS_INCLUDE_UTIL_TERM_SH`: include guard.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
