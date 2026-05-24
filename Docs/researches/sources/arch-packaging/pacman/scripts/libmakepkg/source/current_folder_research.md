# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/source

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/bzr.sh.in`

- Status: `OK`
- Implements Bazaar (`bzr`) source handling for makepkg: remote fetch/update, working-copy materialization into `$srcdir`, and conditional checksum generation for pinned revisions.
- - Guard: `LIBMAKEPKG_SOURCE_BZR_SH` prevents double sourcing.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/file.sh.in`

- Status: `OK`
- Handles non-VCS source files: downloading through protocol-specific client commands, extraction/decompression into `$srcdir`, and checksum calculation.
- - Guard: `LIBMAKEPKG_SOURCE_FILE_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/fossil.sh.in`

- Status: `OK`
- Implements Fossil SCM source backend for makepkg: clone/pull repository database and open/update a working checkout in `$srcdir`.
- - Guard: `LIBMAKEPKG_SOURCE_FOSSIL_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/git.sh.in`

- Status: `OK`
- Primary Git source backend for makepkg: mirror clone/fetch into cache, working-copy checkout in `$srcdir`, and checksum generation for pinned refs.
- - Guard: `LIBMAKEPKG_SOURCE_GIT_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/hg.sh.in`

- Status: `OK`
- Implements Mercurial (`hg`) source handling: clone/pull repository cache, materialize checkout in `$srcdir`, and optional checksum generation for pinned revisions/tags.
- - Guard: `LIBMAKEPKG_SOURCE_HG_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/local.sh.in`

- Status: `OK`
- Handles local, non-URL source entries by verifying they exist in expected build context; no network fetching or extraction logic.
- - Guard: `LIBMAKEPKG_SOURCE_LOCAL_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/meson.build`

- Status: `OK`
- Build-system manifest for installing `libmakepkg/source` shell modules. Defines source module list and generates install targets from `.sh.in` templates.
- - `libmakepkg_module = 'source'`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/source/svn.sh.in`

- Status: `OK`
- Implements Subversion (`svn`) source backend: checkout/update repository cache and copy working tree into `$srcdir`.
- - Guard: `LIBMAKEPKG_SOURCE_SVN_SH`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
