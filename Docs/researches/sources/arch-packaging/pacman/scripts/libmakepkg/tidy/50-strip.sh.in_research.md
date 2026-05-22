# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-strip.sh.in

## Purpose
Primary symbol-handling tidy module. `tidy_strip` strips unneeded symbols from binaries/libraries and optionally builds debug packages with split debug symbols and source mapping.

## Important symbols and config
- Guard: `LIBMAKEPKG_TIDY_STRIP_SH`.
- Imports: `util/message.sh`, `util/option.sh`.
- Registers options and hook:
  - `packaging_options+=('strip' 'debug')`
  - `tidy_modify+=('tidy_strip')`
- Core helper functions:
  - `build_id()`: extracts ELF build-id via `readelf -n`.
  - `source_files()`: runs `debugedit` to rewrite/list source paths into `dbgsrcdir`.
  - `package_source_files()`: copies referenced source files into debug source tree.
  - `safe_objcopy()` / `safe_strip_file()` / `safe_strip_lto()`: temp-file based wrappers to avoid partial corruption.
  - `collect_debug_symbols()`: generates `.debug` files, debuglink, `.build-id` symlinks, optional `gdb-add-index`.
  - `process_file_stripping()`: chooses strip flags based on ELF type and object format.
- Main flow in `tidy_strip()`:
  - If `strip=y`: process writable single-link files in parallel (`NPROC` throttle), then multi-link files sequentially with inode map for debug hardlink replication.
  - If `strip!=y` and `debug=y`: still copies source files for debug symbols.
- Key configuration variables consumed:
  - `STRIP_SHARED`, `STRIP_STATIC`, `STRIP_BINARIES`
  - `pkgdirbase`, `pkgbase`, `DBGSRCDIR`, `srcdir`, `NPROC`
  - Template substitutions: `@DEBUGSUFFIX@`, `@INODECMD@`

## Dependencies
- Toolchain utilities: `readelf`, `strip`, `objcopy`, `ar`, `debugedit`, optional `gdb-add-index`, `mktemp`.
- Shell features: associative arrays, process substitution, background jobs, `wait -n`.

## Integration role
Central heavy-lifting tidy module (`50-` stage) that transforms artifacts and coordinates debug-package generation, linking build metadata and source files for debugging workflows.

## Risks
- Highly sensitive to external tool availability/behavior (`debugedit`, binutils variants).
- Parallel stripping complexity can hide intermittent failures if subprocess output is quiet.
- Heuristic ELF classification and special-case skips (e.g., guile `.go`) may miss edge formats.
- Path rewriting/symlink math for build-id links is nontrivial and vulnerable to layout assumptions.

## Study notes
- Distinguishes single-link vs hardlinked files to avoid duplicate work while preserving debug references.
- Uses temporary-file rewrite pattern to reduce risk of in-place truncation during strip/objcopy operations.
