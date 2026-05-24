# Folder Research: sources/arch-packaging/pacman/scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 170
- Direct child folders: 3

## Direct Child Folders

- `sources/arch-packaging/pacman/scripts/completion`
- `sources/arch-packaging/pacman/scripts/libmakepkg`
- `sources/arch-packaging/pacman/scripts/po`

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/.gitignore`

- Status: `OK`
- This ignore file excludes generated script artifacts from the source tree so template inputs (`*.in`) remain the authoritative files.
- - Ignored generated binaries/scripts: `libmakepkg.pc`, `makepkg`, `makepkg-template`, `pacman-db-upgrade`, `pacman-key`, `repo-add`.

### `sources/arch-packaging/pacman/scripts/libmakepkg.pc.in`

- Status: `OK`
- `pkg-config` template for exposing libmakepkg metadata (location, version, project identity) to downstream consumers.
- - `libmakepkgdir=@libmakepkgdir@`: install-time substituted path to libmakepkg shell library.

### `sources/arch-packaging/pacman/scripts/makepkg-template.pl.in`

- Status: `OK`
- Perl utility that expands template markers in PKGBUILD-like files by loading versioned template snippets from template directories.
- - Defaults:

### `sources/arch-packaging/pacman/scripts/makepkg.sh.in`

- Status: `OK`
- Primary package build orchestrator for Arch-style PKGBUILDs. It validates environment/config, resolves dependencies, runs PKGBUILD functions, creates package/source archives, optionally signs and installs outputs.
- - Core constants/substitution points:

### `sources/arch-packaging/pacman/scripts/meson.build`

- Status: `OK`
- Meson build specification for generating and installing pacman script executables, wrappers/symlinks, completion files, and pkg-config metadata.
- - `wrapped_scripts`: generated internal scripts (`makepkg.sh.in`, `pacman-db-upgrade.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`) installed to internal `BINDIR`.

### `sources/arch-packaging/pacman/scripts/pacman-db-upgrade.sh.in`

- Status: `OK`
- One-shot migration utility to upgrade the local pacman database layout to newer formats and mark target ALPM DB version.
- - `myver=@PACKAGE_VERSION@`; library path default `@libmakepkgdir@`.

### `sources/arch-packaging/pacman/scripts/pacman-key.sh.in`

- Status: `OK`
- Administrative frontend for pacman trust management: initialize keyring, import/export keys, fetch/refresh keys, sign trusted keys, verify signatures, and update trust DB.
- - Version/config substitutions:

### `sources/arch-packaging/pacman/scripts/repo-add.sh.in`

- Status: `OK`
- Repository database manager for pacman package repos:
- - `repo-add`: add/update package entries in `.db`/`.files` archives.

### `sources/arch-packaging/pacman/scripts/wrapper.sh.in`

- Status: `OK`
- Generic in-tree wrapper launcher that executes the real built script from the source/build tree while setting the library search path.
- - Template placeholders:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
