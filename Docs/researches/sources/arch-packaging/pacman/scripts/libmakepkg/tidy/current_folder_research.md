# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-docs.sh.in`

- Status: `OK`
- Implements the `tidy_docs` cleanup step in makepkg’s tidy pipeline. It removes documentation directories from package contents when the `docs` packaging option is disabled.
- - Guard: `LIBMAKEPKG_TIDY_DOCS_SH` prevents double sourcing.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-libtool.sh.in`

- Status: `OK`
- Defines `tidy_libtool`, a tidy step that removes generated libtool archive files (`*.la`) from package payloads when disabled via packaging options.
- - Guard variable: `LIBMAKEPKG_TIDY_LIBTOOL_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-staticlibs.sh.in`

- Status: `OK`
- Provides `tidy_staticlibs`, which removes static libraries (`*.a`) when the `staticlibs` packaging option is disabled, but only if a corresponding shared object exists.
- - Sourcing guard: `LIBMAKEPKG_TIDY_STATICLIBS_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-purge.sh.in`

- Status: `OK`
- Implements configurable file purging through `tidy_purge`, removing user-specified unwanted files from package staging.
- - Guard variable: `LIBMAKEPKG_TIDY_PURGE_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-strip.sh.in`

- Status: `OK`
- Primary symbol-handling tidy module. `tidy_strip` strips unneeded symbols from binaries/libraries and optionally builds debug packages with split debug symbols and source mapping.
- - Guard: `LIBMAKEPKG_TIDY_STRIP_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-zipman.sh.in`

- Status: `OK`
- Defines `tidy_zipman`, which compresses man/info pages and preserves correct hardlink/symlink relationships after compression.
- - Guard variable: `LIBMAKEPKG_TIDY_ZIPMAN_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/90-emptydirs.sh.in`

- Status: `OK`
- Provides final cleanup step `tidy_emptydirs` to remove empty directories from staged package content when configured.
- - Sourcing guard: `LIBMAKEPKG_TIDY_EMPTYDIRS_SH`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/tidy/meson.build`

- Status: `OK`
- Meson build-definition file that installs the tidy module scripts for libmakepkg.
- - `libmakepkg_module = 'tidy'`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
