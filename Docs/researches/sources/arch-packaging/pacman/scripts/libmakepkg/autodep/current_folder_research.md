# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/autodep

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/autodep/library_depends.sh.in`

- Status: `OK`
- Implements `makepkg` autodependency detection for ELF runtime library requirements.
- When `autodeps` is enabled, it scans executable files in `$pkgdir`, extracts needed shared libraries, and appends missing `prefix:soname` entries into `depends`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/autodep/library_provides.sh.in`

- Status: `OK`
- Implements automatic `provides` population for shared libraries installed by a package.
- When `autodeps` is enabled, it inspects library directories in `$pkgdir`, detects shared objects with SONAMEs, and appends `prefix:soname` entries to `provides`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/autodep/meson.build`

- Status: `OK`
- Defines Meson build/install logic for the `libmakepkg/autodep` shell modules in this directory.
- It templates and installs `library_depends.sh.in` and `library_provides.sh.in` into makepkg’s data path.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
