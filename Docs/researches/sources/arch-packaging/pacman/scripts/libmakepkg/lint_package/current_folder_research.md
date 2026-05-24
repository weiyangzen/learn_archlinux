# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/build_references.sh.in`

- Status: `OK`
- Implements a package lint hook (`warn_build_references`) for `makepkg` that scans installed package files for leaked absolute build paths (`$srcdir` and `$pkgdir`) and emits warnings when found.
- - `LIBMAKEPKG_LINT_PACKAGE_BUILD_REFERENCES_SH`: include guard to prevent double sourcing.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/dotfiles.sh.in`

- Status: `OK`
- Defines a lint check (`check_dotfiles`) that rejects hidden files/directories directly under package root (`$pkgdir/.*`), excluding `.` and `..`.
- - `LIBMAKEPKG_LINT_PACKAGE_DOTFILES_SH`: guard against repeated sourcing.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/file_names.sh.in`

- Status: `OK`
- Implements `lint_file_names`, a package lint check that detects newline characters in packaged paths, which are incompatible with ALPM local database format.
- - `LIBMAKEPKG_LINT_PACKAGE_FILE_NAMES_SH`: source-once sentinel.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/meson.build`

- Status: `OK`
- Meson build definition for installing `libmakepkg` lint-package shell modules after template substitution/editing.
- - `libmakepkg_module = 'lint_package'`: module namespace used in output target naming and install path.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/missing_backup.sh.in`

- Status: `OK`
- Adds a warning lint hook (`warn_missing_backup`) that verifies each declared `backup` array entry points to an existing file during package creation.
- - `LIBMAKEPKG_LINT_PACKAGE_MISSING_BACKUP_SH`: include guard.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
