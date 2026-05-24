# Folder Research: sources/arch-packaging/pacman/src/pacman

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 28
- Recursive files: 78
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/pacman/src/pacman/po`

## Direct File Signals

### `sources/arch-packaging/pacman/src/pacman/.gitignore`

- Status: `OK`
- Ignore local build artifacts for `pacman` and `pacman-conf` binaries in this source directory.
- - `.deps`, `.libs`: autotools/libtool temporary build dirs.

### `sources/arch-packaging/pacman/src/pacman/callback.c`

- Status: `OK`
- Implements libalpm callback handlers for events, questions, transaction progress, download progress, and logging; owns pacman’s interactive/visual terminal behavior.
- - Event and prompt handlers: `cb_event`, `cb_question`, `cb_progress`, `cb_download`, `cb_log`.

### `sources/arch-packaging/pacman/src/pacman/callback.h`

- Status: `OK`
- Public callback interface for pacman’s libalpm integration and download progress UI tuning.
- - `cb_event`, `cb_question`, `cb_progress`, `cb_download`, `cb_log`.

### `sources/arch-packaging/pacman/src/pacman/check.c`

- Status: `OK`
- Implements package verification for `-Qk` and `-Qkk`: fast existence/type checks and full mtree-based property/integrity checks.
- - Entry points: `check_pkg_fast`, `check_pkg_full`.

### `sources/arch-packaging/pacman/src/pacman/check.h`

- Status: `OK`
- Declares local package check APIs used by query mode.
- - `int check_pkg_fast(alpm_pkg_t *pkg);`

### `sources/arch-packaging/pacman/src/pacman/conf.c`

- Status: `OK`
- Central configuration subsystem: parses `pacman.conf` (including includes), resolves defaults/sysroot behavior, prepares repository definitions, and initializes libalpm with callbacks/options.
- - Global: `config_t *config`.

### `sources/arch-packaging/pacman/src/pacman/conf.h`

- Status: `OK`
- Defines pacman runtime configuration data model and operation/flag enums shared across command modules.
- - Core structs:

### `sources/arch-packaging/pacman/src/pacman/database.c`

- Status: `OK`
- Implements `pacman -D` operations: install-reason mutation and database consistency checks for local and sync DBs.
- - Entry point: `pacman_database`.

### `sources/arch-packaging/pacman/src/pacman/deptest.c`

- Status: `OK`
- Implements dependency satisfiability test mode (`-T`), used heavily by tooling such as `makepkg`.
- - Entry point: `pacman_deptest(alpm_list_t *targets)`.

### `sources/arch-packaging/pacman/src/pacman/files.c`

- Status: `OK`
- Implements `pacman -F` file database operations: sync files DB refresh, file ownership lookup, package file listing, regex and machine-readable modes.
- - Entry point: `pacman_files`.

### `sources/arch-packaging/pacman/src/pacman/ini.c`

- Status: `OK`
- Implements a small pacman-style INI parser with callback-driven section/directive processing.
- - `parse_ini(const char *file, ini_parser_fn cb, void *data)`.

### `sources/arch-packaging/pacman/src/pacman/ini.h`

- Status: `OK`
- Declares callback type and public API for pacman INI parsing.
- - `typedef int (ini_parser_fn)(...)`

### `sources/arch-packaging/pacman/src/pacman/meson.build`

- Status: `OK`
- Defines Meson source-file groups for building `pacman` and `pacman-conf` binaries.
- - `pacman_sources` list includes command modules, callbacks, config, and shared util files.

### `sources/arch-packaging/pacman/src/pacman/package.c`

- Status: `OK`
- Package presentation and metadata formatting layer for query/sync/files operations.
- - Rich package dump: `dump_pkg_full`.

### `sources/arch-packaging/pacman/src/pacman/package.h`

- Status: `OK`
- Exports package display/query helper APIs used across operations.
- - Detailed dump: `dump_pkg_full`.

### `sources/arch-packaging/pacman/src/pacman/pacman-conf.c`

- Status: `OK`
- Standalone CLI utility to query parsed `pacman.conf` values (`pacman-conf`).
- - Program globals: `directives`, `repo_name`, `repo_list`, `verbose`, separator `sep`.

### `sources/arch-packaging/pacman/src/pacman/pacman.c`

- Status: `OK`
- Main CLI frontend for pacman: parses arguments, validates option combinations, initializes runtime/config, and dispatches operation modules.
- - Global target list: `pm_targets`.

### `sources/arch-packaging/pacman/src/pacman/pacman.h`

- Status: `OK`
- Declares operation entry points for pacman command modules and shared caller prefix constant.
- - `PACMAN_CALLER_PREFIX` for log action tagging.

### `sources/arch-packaging/pacman/src/pacman/query.c`

- Status: `OK`
- Implements local query mode (`-Q`): package/file ownership lookup, local search, group listing, filtering (explicit/deps/native/foreign/unrequired/upgrades), and optional integrity/list/changelog/detail output.
- - Entry point: `pacman_query`.

### `sources/arch-packaging/pacman/src/pacman/remove.c`

- Status: `OK`
- Implements remove mode (`-R`): target resolution (package or local group), transaction prepare/commit, dependency-break reporting, and hold-package confirmation logic.
- - Entry point: `pacman_remove`.

### `sources/arch-packaging/pacman/src/pacman/sighandler.c`

- Status: `OK`
- Provides signal handling for interruption, segmentation faults, and terminal resize behavior.
- - Install/remove APIs: `install_soft_interrupt_handler`, `remove_soft_interrupt_handler`, `install_segv_handler`, `install_winch_handler`.

### `sources/arch-packaging/pacman/src/pacman/sighandler.h`

- Status: `OK`
- Declares signal handler installation/removal APIs used by main executable.
- - `install_segv_handler`

### `sources/arch-packaging/pacman/src/pacman/sync.c`

- Status: `OK`
- Implements sync-mode (`-S`) workflows: repo refresh, search/info/group/list, cache/db cleanup, target/group resolution, system upgrade, and transaction prepare/commit execution.
- - Entry points: `pacman_sync`, `sync_prepare_execute`.

### `sources/arch-packaging/pacman/src/pacman/upgrade.c`

- Status: `OK`
- Implements package-file/url upgrade mode (`-U`): fetch remote package URLs, load local/remote package files into a transaction, then delegate prepare/commit flow.
- - Entry point: `pacman_upgrade`.

### `sources/arch-packaging/pacman/src/pacman/util-common.c`

- Status: `OK`
- Provides reusable low-level utility helpers shared by parser/config/check paths: path helpers, safe I/O wrappers, string trimming/duplication, quote-aware word splitting, and byte-to-hex conversion.
- - Byte/string/path helpers: `hex_representation`, `mbasename`, `mdirname`.

### `sources/arch-packaging/pacman/src/pacman/util-common.h`

- Status: `OK`
- Header for shared low-level utility functions used across pacman sources.
- - Conversion/path helpers: `hex_representation`, `mbasename`, `mdirname`.

### `sources/arch-packaging/pacman/src/pacman/util.c`

- Status: `OK`
- Implements pacman’s core CLI utility layer: transaction setup/teardown, repo validity checks, text/table rendering, package target summaries, optional dependency presentation, interactive selection prompts, terminal c...
- - Transaction and repo handling:

### `sources/arch-packaging/pacman/src/pacman/util.h`

- Status: `OK`
- This header defines the public utility surface for pacman CLI internals. It centralizes transaction helpers, terminal/display helpers, user-prompt functions, path resolution, and pacman-specific formatted logging wrap...
- - `pm_target_t`: transaction display model containing `remove`, `install`, and `is_explicit` markers.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
