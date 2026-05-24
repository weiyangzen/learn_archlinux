# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/buildenv.sh.in`

- Status: `OK`
- Validates `makepkg.conf` arrays `BUILDENV` and `OPTIONS` against hardcoded allowed option names and registers the check function with the lint pipeline.
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_BUILDENV_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/ext.sh.in`

- Status: `OK`
- Checks that archive extension config variables start with required prefixes (`SRCEXT` with `.src.tar`, `PKGEXT` with `.pkg.tar`).
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_EXT_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/meson.build`

- Status: `OK`
- Defines Meson build/install rules for the `lint_config` shell modules in libmakepkg.
- - Module id: `libmakepkg_module = 'lint_config'`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/nproc.sh.in`

- Status: `OK`
- Validates `NPROC` configuration so it contains only decimal digits, and provides a default when unset.
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_NPROC_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/packager.sh.in`

- Status: `OK`
- Checks `PACKAGER` formatting to align with pacman expectations for parsing maintainer email addresses (used by WKD lookup flows).
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_PACKAGER_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/paths.sh.in`

- Status: `OK`
- Validates selected path-like config variables to ensure they do not contain newline characters.
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_PATHS_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/source_date_epoch.sh.in`

- Status: `OK`
- Validates reproducible-build timestamp setting `SOURCE_DATE_EPOCH` by allowing digits only.
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_SOURCE_DATE_EPOCH_SH`

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/variable.sh.in`

- Status: `OK`
- Enforces expected variable types in `makepkg.conf`: some symbols must be arrays, others must be scalars.
- - Include guard: `LIBMAKEPKG_LINT_CONFIG_VARIABLE_SH`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
