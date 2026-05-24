# Folder Research: sources/arch-packaging/pacman/lib/libalpm

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 61
- Recursive files: 112
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/pacman/lib/libalpm/po`

## Direct File Signals

### `sources/arch-packaging/pacman/lib/libalpm/.gitignore`

- Status: `OK`
- Build-artifact ignore list for the `libalpm` subdirectory when using autotools/libtool-style local builds.
- - `.deps`, `.libs`: compiler/linker intermediate directories.

### `sources/arch-packaging/pacman/lib/libalpm/add.c`

- Status: `OK`
- Core package add/upgrade commit path for libalpm transactions. Handles archive extraction, config-file merge policy (`.pacnew` behavior), DB entry writes, scriptlet execution, and progress/event signaling.
- - `alpm_add_pkg`: validates transaction state and queues package into `trans->add`.

### `sources/arch-packaging/pacman/lib/libalpm/add.h`

- Status: `OK`
- Internal header exposing package upgrade/install commit driver used by transaction code.
- - `_alpm_upgrade_packages(alpm_handle_t *handle)`: internal transaction-stage function.

### `sources/arch-packaging/pacman/lib/libalpm/alpm.c`

- Status: `OK`
- Top-level library lifecycle and capability reporting for libalpm handle initialization/release.
- - `alpm_initialize`: allocates handle, sets root/db paths, default hookdir, lockfile path, local DB registration, curl init, defaults.

### `sources/arch-packaging/pacman/lib/libalpm/alpm.h`

- Status: `OK`
- Primary public API contract for libalpm (handle, DB, package, dependency, callback/event/question/progress, options, transactions, misc utilities).
- - Opaque core types: `alpm_handle_t`, `alpm_db_t`, `alpm_pkg_t`.

### `sources/arch-packaging/pacman/lib/libalpm/alpm_list.c`

- Status: `OK`
- Standalone generic doubly linked list implementation used across libalpm and exposed publicly.
- - Allocation/free helpers: `alpm_list_add/append`, `alpm_list_free`, `alpm_list_free_inner`.

### `sources/arch-packaging/pacman/lib/libalpm/alpm_list.h`

- Status: `OK`
- Public declaration set for the standalone `alpm_list_t` API.
- - `alpm_list_t` node structure with `data/prev/next`.

### `sources/arch-packaging/pacman/lib/libalpm/backup.c`

- Status: `OK`
- Helper routines for package backup metadata entries (`name` + hash) used during upgrades and config-file merge decisions.
- - `_alpm_split_backup`: parses `"file\thash"` line into `alpm_backup_t` fields.

### `sources/arch-packaging/pacman/lib/libalpm/backup.h`

- Status: `OK`
- Internal declarations for backup-entry parsing, lookup, duplication, and cleanup.
- - `_alpm_split_backup`

### `sources/arch-packaging/pacman/lib/libalpm/base64.c`

- Status: `OK`
- Embedded base64 decoder (adapted from PolarSSL) used for signature decoding workflows.
- - Static `base64_dec_map[128]` lookup table.

### `sources/arch-packaging/pacman/lib/libalpm/base64.h`

- Status: `OK`
- Decoder-focused base64 header exposing error codes and decode API used by signature routines.
- - `POLARSSL_ERR_BASE64_BUFFER_TOO_SMALL`

### `sources/arch-packaging/pacman/lib/libalpm/be_local.c`

- Status: `OK`
- Backend implementation for local package database (installed package metadata), including validation, population, lazy loading, read/write/remove operations.
- - `ALPM_LOCAL_DB_VERSION = 9`: on-disk format guard.

### `sources/arch-packaging/pacman/lib/libalpm/be_package.c`

- Status: `OK`
- Backend for package files (`*.pkg.tar.*`): loading metadata/file lists, validation (checksum/signature), and changelog streaming from archive.
- - `_alpm_pkg_load_internal`: archive scan, `.PKGINFO` parse, optional full filelist/mtree extraction.

### `sources/arch-packaging/pacman/lib/libalpm/be_sync.c`

- Status: `OK`
- Backend for sync repositories: download/update DB archives, validate signatures, parse sync DB entries, and populate remote package caches.
- - `alpm_db_update`: orchestrates sync DB downloads with lock handling, payload setup, event emission, and post-download validation.

### `sources/arch-packaging/pacman/lib/libalpm/conflict.c`

- Status: `OK`
- Implements dependency conflict and filesystem conflict detection for transactions. Produces `alpm_conflict_t` and `alpm_fileconflict_t` records consumed during transaction preparation/commit.
- - Public entries: `alpm_checkconflicts`, `alpm_conflict_free`, `alpm_fileconflict_free`.

### `sources/arch-packaging/pacman/lib/libalpm/conflict.h`

- Status: `OK`
- Declares internal conflict-analysis interfaces for dependency and file conflict checks.
- - `_alpm_conflict_dup`

### `sources/arch-packaging/pacman/lib/libalpm/db.c`

- Status: `OK`
- Implements database registration/unregistration, server URL management, package/group cache lifecycle, and database search/query operations.
- - Registration: `alpm_register_syncdb`, `alpm_db_unregister`, `alpm_unregister_all_syncdbs`.

### `sources/arch-packaging/pacman/lib/libalpm/db.h`

- Status: `OK`
- Defines internal database structures, status flags, backend operation vtable, and cache/database helper declarations.
- - Types: `alpm_dbinfrq_t`, `_alpm_dbstatus_t`, `struct db_operations`, `struct _alpm_db_t`.

### `sources/arch-packaging/pacman/lib/libalpm/deps.c`

- Status: `OK`
- Implements dependency parsing/comparison, dependency checking, topological sorting with cycle detection, recursive dependency expansion, and repository-based dependency resolution.
- - Parsing/comparison: `alpm_dep_from_string`, `_alpm_depcmp_literal`, `_alpm_depcmp_provides`, `_alpm_depcmp`, `alpm_dep_compute_string`.

### `sources/arch-packaging/pacman/lib/libalpm/deps.h`

- Status: `OK`
- Declares internal dependency utility interfaces used by sync/transaction logic.
- - `_alpm_dep_dup`

### `sources/arch-packaging/pacman/lib/libalpm/diskspace.c`

- Status: `OK`
- Performs mountpoint-aware disk space and read-only checks for downloads and package transactions.
- - Entry points: `_alpm_check_downloadspace`, `_alpm_check_diskspace`.

### `sources/arch-packaging/pacman/lib/libalpm/diskspace.h`

- Status: `OK`
- Defines mountpoint accounting types and declares disk-space check APIs.
- - Enums: `mount_used_level`, `mount_fsinfo`.

### `sources/arch-packaging/pacman/lib/libalpm/dload.c`

- Status: `OK`
- Implements package/file download orchestration: libcurl transfer management, retry policy, server blacklisting, optional sandboxed child execution, signature side-download, and cache finalization.
- - Public/internal entries: `_alpm_download`, `alpm_fetch_pkgurl`, `_alpm_dload_payload_reset`.

### `sources/arch-packaging/pacman/lib/libalpm/dload.h`

- Status: `OK`
- Declares download payload structure and download executor APIs.
- - `struct dload_payload`: URL/source fields, destination/temp paths, resume flags, signature flags, server iterators, status fields, curl handles, local file handle.

### `sources/arch-packaging/pacman/lib/libalpm/error.c`

- Status: `OK`
- Maps libalpm error codes to readable localized strings and provides handle error getter.
- - `alpm_errno(alpm_handle_t *handle)`.

### `sources/arch-packaging/pacman/lib/libalpm/filelist.c`

- Status: `OK`
- Provides filelist set operations and membership lookup helpers used by conflict and ownership logic.
- - `_alpm_filelist_difference`.

### `sources/arch-packaging/pacman/lib/libalpm/filelist.h`

- Status: `OK`
- Declares internal filelist difference/intersection/sort functions.
- - `_alpm_filelist_difference`

### `sources/arch-packaging/pacman/lib/libalpm/graph.c`

- Status: `OK`
- Implements lightweight graph node allocation and teardown helpers for dependency traversal.
- - `_alpm_graph_new`.

### `sources/arch-packaging/pacman/lib/libalpm/graph.h`

- Status: `OK`
- Defines graph vertex type and state enum for dependency traversal.
- - Enum `_alpm_graph_vertex_state`: unprocessed/processing/processed.

### `sources/arch-packaging/pacman/lib/libalpm/group.c`

- Status: `OK`
- Implements allocation and cleanup for package group objects.
- - `_alpm_group_new`

### `sources/arch-packaging/pacman/lib/libalpm/group.h`

- Status: `OK`
- Declares internal group helper APIs.
- - `_alpm_group_new`

### `sources/arch-packaging/pacman/lib/libalpm/handle.c`

- Status: `OK`
- Implements handle lifecycle, db lock manageImplements handle lifecyettImplements haface (callbacks, paths, lists, siglevels, download behavior, sandbox toggles).
- - Lifecycle/locking: `_alpm_handle_new`, `_alpm_handle_free`, `_alpm_handle_lock`, `_alpm_handle_unlock`, `alpm_unlock`.

### `sources/arch-packaging/pacman/lib/libalpm/handle.h`

- Status: `OK`
- Defines internal `alpm_handle_t` layout and callback dispatch helper macros.
- - Dispatch macros: `EVENT`, `QUESTION`, `PROGRESS`.

### `sources/arch-packaging/pacman/lib/libalpm/hook.c`

- Status: `OK`
- Implements hook file parsing, validation, trigger matching, ordering, and execution for pre/post transaction phases.
- - Hook models: `_alpm_hook_t`, `_alpm_trigger_t`, op/type enums.

### `sources/arch-packaging/pacman/lib/libalpm/hook.h`

- Status: `OK`
- Declares hook entry point and canonical hook file suffix.
- - `ALPM_HOOK_SUFFIX` = `.hook`

### `sources/arch-packaging/pacman/lib/libalpm/libarchive-compat.h`

- Status: `OK`
- Provides inline compatibility wrappers for selected libarchive APIs.
- - `_alpm_archive_read_free`

### `sources/arch-packaging/pacman/lib/libalpm/log.c`

- Status: `OK`
- Implements action logging to logfile/syslog and callback-based internal logging dispatch.
- - `alpm_logaction`: lazy-open logfile, timestamp+prefix write, optional syslog mirroring.

### `sources/arch-packaging/pacman/lib/libalpm/log.h`

- Status: `OK`
- Declares internal logging helper API and shared caller prefix constant.
- - `ALPM_CALLER_PREFIX` (`"ALPM"`)

### `sources/arch-packaging/pacman/lib/libalpm/meson.build`

- Status: `OK`
- Defines Meson source list for building `libalpm`.
- - `libalpm_sources = files(...)` enumerates core modules and headers integrated in library build.

### `sources/arch-packaging/pacman/lib/libalpm/package.c`

- Status: `OK`
- Implements package object API accessors, signature retrieval, requiredby/optionalfor computation, package duplication/free lifecycle, and package metadata validation rules.
- - Accessors: broad `alpm_pkg_get_*` family and changelog/mtree wrappers.

### `sources/arch-packaging/pacman/lib/libalpm/package.h`

- Status: `OK`
- Defines package core data model (`_alpm_pkg_t`), operations vtable, and internal package helper declarations.
- - `struct pkg_operations`: backend-overridable metadata/list/changelog/mtree accessors.

### `sources/arch-packaging/pacman/lib/libalpm/pkghash.c`

- Status: `OK`
- Implements package hash table with list iteration support, including resize, add/remove, and lookup behavior.
- - `_alpm_pkghash_create`, `_alpm_pkghash_add`, `_alpm_pkghash_add_sorted`, `_alpm_pkghash_remove`, `_alpm_pkghash_find`, `_alpm_pkghash_free`.

### `sources/arch-packaging/pacman/lib/libalpm/pkghash.h`

- Status: `OK`
- Declares package hash-table structure and public internal operations.
- - Struct fields: `hash_table`, `list`, bucket/entry counts, resize limit.

### `sources/arch-packaging/pacman/lib/libalpm/rawstr.c`

- Status: `OK`
- Implements locale-independent case-insensitive string comparison helpers adapted from libcurl.
- - `_alpm_raw_cmp`

### `sources/arch-packaging/pacman/lib/libalpm/remove.c`

- Status: `OK`
- Implements package removal transaction behavior for libalpm: target registration, dependency-safe remove preparation, file unlink/backup handling, and per-package/system-wide removal execution.
- - `alpm_remove_pkg`: validates handle/transaction state and appends duplicated local package to `trans->remove`.

### `sources/arch-packaging/pacman/lib/libalpm/remove.h`

- Status: `OK`
- Declares internal remove-transaction entry points used by transaction and sync code.
- - `_alpm_remove_prepare(alpm_handle_t*, alpm_list_t**)`

### `sources/arch-packaging/pacman/lib/libalpm/sandbox.c`

- Status: `OK`
- Implements sandbox enablement checks, privilege dropping setup for child processes, and IPC relay for sandboxed log/download callbacks.
- - `_alpm_use_sandbox`: requires root caller, configured `sandboxuser`, and at least one sandbox feature enabled.

### `sources/arch-packaging/pacman/lib/libalpm/sandbox.h`

- Status: `OK`
- Declares sandbox utility and callback relay interfaces for libalpm internals.
- - `_alpm_use_sandbox(alpm_handle_t*)`

### `sources/arch-packaging/pacman/lib/libalpm/sandbox_fs.c`

- Status: `OK`
- Applies filesystem write restrictions (Linux Landlock) for sandboxed operations, allowing read-only root and scoped writable download directory.
- - `_alpm_sandbox_fs_restrict_writes_to(handle, path)` is the only exported internal API.

### `sources/arch-packaging/pacman/lib/libalpm/sandbox_fs.h`

- Status: `OK`
- Declares internal filesystem sandbox API.
- - `_alpm_sandbox_fs_restrict_writes_to(alpm_handle_t *handle, const char *path)` returns `bool`.

### `sources/arch-packaging/pacman/lib/libalpm/sandbox_syscalls.c`

- Status: `OK`
- Installs seccomp syscall filter for sandboxed operations, denying high-risk privileged/kernel-control interfaces.
- - `_alpm_sandbox_syscalls_filter(handle)`

### `sources/arch-packaging/pacman/lib/libalpm/sandbox_syscalls.h`

- Status: `OK`
- Declares internal syscall-filter sandbox API.
- - `_alpm_sandbox_syscalls_filter(alpm_handle_t *handle)` returns `bool`.

### `sources/arch-packaging/pacman/lib/libalpm/signing.c`

- Status: `OK`
- Central signature subsystem: decodes base64 signatures, verifies package/db signatures through GPGME, processes trust/validity outcomes, and handles key lookup/import flows.
- - `alpm_decode_signature`: base64 decode helper.

### `sources/arch-packaging/pacman/lib/libalpm/signing.h`

- Status: `OK`
- Declares internal signing and key-management functions used across libalpm transaction/sync logic.
- - Signature path/verification: `_alpm_sigpath`, `_alpm_gpgme_checksig`

### `sources/arch-packaging/pacman/lib/libalpm/sync.c`

- Status: `OK`
- Implements sync/upgrade transaction lifecycle: sysupgrade target selection, dependency/conflict resolution, download planning/retrieval, keyring/integrity checks, package loading, and final sync commit.
- - Upgrade selection: `alpm_sync_get_new_version`, `alpm_sync_sysupgrade`, `check_literal`, `check_replacers`.

### `sources/arch-packaging/pacman/lib/libalpm/sync.h`

- Status: `OK`
- Declares internal sync transaction stage functions.
- - `_alpm_sync_prepare(alpm_handle_t*, alpm_list_t**)`

### `sources/arch-packaging/pacman/lib/libalpm/trans.c`

- Status: `OK`
- Implements high-level transaction state machine: init, prepare, commit, interrupt, release, plus scriptlet execution helper.
- - `alpm_trans_init`: lock handling + transaction allocation.

### `sources/arch-packaging/pacman/lib/libalpm/trans.h`

- Status: `OK`
- Defines internal transaction state enum/structure and core helper prototypes.
- - `alpm_transstate_t`: `STATE_IDLE`, `STATE_INITIALIZED`, `STATE_PREPARED`, `STATE_DOWNLOADING`, `STATE_COMMITTING`, `STATE_COMMITTED`, `STATE_INTERRUPTED`.

### `sources/arch-packaging/pacman/lib/libalpm/util.c`

- Status: `OK`
- Large utility implementation for filesystem helpers, archive extraction, chroot command execution, cache/download directory management, checksum/hash operations, pattern matching, parsing helpers, and generic memory/f...
- - Path/file helpers: `_alpm_makepath_mode`, `_alpm_copyfile`, `_alpm_get_fullpath`, `_alpm_access`.

### `sources/arch-packaging/pacman/lib/libalpm/util.h`

- Status: `OK`
- Declares core utility macros, constants, and helper prototypes used across libalpm.
- - Memory/assert/error macros: `MALLOC`, `CALLOC`, `REALLOC`, `STRDUP`, `FREE`, `ASSERT`, `RET_ERR`, `GOTO_ERR`.

### `sources/arch-packaging/pacman/lib/libalpm/version.c`

- Status: `OK`
- Implements ALPM package version comparison (`alpm_pkg_vercmp`) using RPM-derived EVR parsing and segment-wise comparison logic.
- - `parseEVR`: splits `[epoch:]version[-release]` and normalizes absent epoch to `0`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
