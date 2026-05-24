# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/util

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/compress.sh.in`

- Status: `OK`
- Provides stream-compression helpers for makepkg so tar data from stdin can be compressed consistently based on archive extension.
- - `compress_as(ext_or_filename)`: resolves compressor from extension and executes it in a pipeline.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/config.sh.in`

- Status: `OK`
- Loads `makepkg.conf` and related override files while preserving key environment variable precedence for caller overrides.
- - `source_makepkg_config([override_conf])`:

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/dirsize.sh.in`

- Status: `OK`
- Computes byte size of all files under current directory while avoiding double-counting multiply hardlinked files.
- - `dirsize()`:

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/error.sh.in`

- Status: `OK`
- Defines standardized makepkg/libmakepkg exit/error codes as shell globals.
- - Guard: `LIBMAKEPKG_UTIL_ERROR_SH` prevents duplicate sourcing.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/meson.build`

- Status: `OK`
- Build-system manifest for installing util module shell scripts into makepkg data directory with template processing.
- - `libmakepkg_module = 'util'`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/message.sh.in`

- Status: `OK`
- Provides formatted output primitives (informational, prompt, warning, error) used throughout makepkg.
- - `colorize()`: initializes color/style globals (`ALL_OFF`, `BOLD`, `BLUE`, `GREEN`, `RED`, `YELLOW`) via `tput` fallback ANSI escapes, then marks them readonly.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/option.sh.in`

- Status: `OK`
- Implements option resolution logic for makepkg build/package flags across config and PKGBUILD scopes.
- - `in_opt_array(needle, haystack...)`:

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/parseopts.sh.in`

- Status: `OK`
- Portable `getopt_long`-like parser for makepkg scripts, supporting short and long options with required/optional arguments.
- - `parseopts(shortspec, longspec..., --, argv...)` populates global `OPTRET` array.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/pkgbuild.sh.in`

- Status: `OK`
- Provides PKGBUILD introspection and attribute extraction helpers, including split-package overrides, source aggregation, and version/arch helpers.
- - Introspection:

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/schema.sh.in`

- Status: `OK`
- Declares canonical groups of PKGBUILD variable names (arrays/strings/arch-specific/overrides) and known checksum algorithms.
- - `known_hash_algos=({ck,md5,sha{1,224,256,384,512},b2})`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/source.sh.in`

- Status: `OK`
- Parses PKGBUILD `source` entries and resolves URL/protocol/filename/path/query metadata plus configured download agent.
- - Parsing helpers:

### `sources/arch-packaging/pacman/scripts/libmakepkg/util/util.sh.in`

- Status: `OK`
- General-purpose helper module for membership checks, path handling, safe directory/file operations, and controlled sourcing.
- - `in_array(needle, haystack...)`: generic membership test.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
