# Research: sources/base-system/libarchive/libarchive/archive_write_disk_set_standard_lookup.c

Source group: `group-003636-2773ab7b11fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_write_disk_posix.c`
- **Purpose:** POSIX/Cygwin implementation of `archive_write_disk` extraction backend: creates filesystem objects, writes file data, applies metadata, and defers directory fixups until close.
- **Important symbols/config:** `struct archive_write_disk`, `struct fixup_entry`, `TODO_*` bitmask workflow, path sanitizers (`cleanup_pathname*`, `check_symlinks*`), object creation (`restore_entry`, `create_filesystem_object`), metadata setters (`set_mode`, `set_times`, `set_xattrs`, `set_fflags`, `set_ownership`), and optional Apple/HFS+ compression path (`TODO_HFS_COMPRESSION`, `hfs_*` helpers).
- **Dependencies:** Heavy compile-time feature matrix (`HAVE_*`, `ARCHIVE_XATTR_*`, `ARCHIVE_ACL_*`, Apple/FreeBSD/Linux-specific APIs), core libarchive internals (`archive_private.h`, `archive_entry.h`, ACL/string helpers), libc/syscalls (`openat`, `lstat`, `fchmod`, `utimensat`, xattr/ioctl/chflags).
- **Integration role:** Implements the vtable methods (`_header`, `_data`, `_data_block`, `_finish_entry`, `_close`, `_free`) used by `archive_write_disk_new()`. It is the central extraction-state machine for non-Windows targets.
- **Risks:** Security-sensitive pathname/symlink handling is complex and platform-dependent; many TOCTOU windows are acknowledged in comments; deferred fixup list increases end-of-run memory; partial metadata restore behavior differs by platform; HFS+ compression path is intricate and error-prone.
- **Study notes:** Trace lifecycle in order: `_archive_write_disk_header` → `restore_entry`/writes → `_archive_write_disk_finish_entry` → `_archive_write_disk_close` fixups. Pay attention to ordering constraints (owner/mode/xattr/acl/time) and how flags alter behavior (`SECURE_*`, `NO_OVERWRITE*`, `SAFE_WRITES`, `EXTRACT_*`).

### `sources/base-system/libarchive/libarchive/archive_write_disk_private.h`
- **Purpose:** Internal header exposing ACL application entrypoint for disk writer internals.
- **Important symbols/config:** `archive_write_disk_set_acls(...)`, forward declaration `struct archive_write_disk`, internal-use guard `__LIBARCHIVE_BUILD`.
- **Dependencies:** `archive_platform_acl.h`, `archive_acl_private.h`, `archive_entry.h`.
- **Integration role:** Shared private contract between platform-specific disk writers and ACL implementation units.
- **Risks:** Minimal; main risk is ABI/API drift if function signature changes without synchronized callers.
- **Study notes:** Small but critical glue point for ACL restoration pipeline.

### `sources/base-system/libarchive/libarchive/archive_write_disk_set_standard_lookup.c`
- **Purpose:** Optional UID/GID name resolution plugin for `archive_write_disk` using passwd/group databases with a small cache.
- **Important symbols/config:** `archive_write_disk_set_standard_lookup`, per-type cache `struct bucket`, `cache_size=127`, callbacks `lookup_uid`, `lookup_gid`, `cleanup`, `hash` (PJW-style).
- **Dependencies:** `getpwnam[_r]`, `getgrnam[_r]`, libc allocation/string APIs, `archive_write_disk_set_{user,group}_lookup`.
- **Integration role:** Installs lookup callbacks into disk writer so ownership restoration can map names from archive entries to local numeric IDs.
- **Risks:** Fixed-size hash cache can thrash on collisions; lookup behavior depends on system NSS/LDAP; fallback to provided IDs if names missing/unresolved.
- **Study notes:** This file is intentionally separate to keep heavy NSS linkage optional for size-constrained builds.

### `sources/base-system/libarchive/libarchive/archive_write_disk_windows.c`
- **Purpose:** Windows-native implementation of `archive_write_disk` (non-Cygwin), mirroring POSIX extraction semantics with Win32 APIs and wide-path handling.
- **Important symbols/config:** Windows `struct archive_write_disk` variant (`HANDLE fh`, `archive_wstring` paths), path canonicalization (`cleanup_pathname`, `permissive_name_w`), symlink/hardlink creation wrappers (`la_CreateSymbolicLinkW`, `la_CreateHardLinkW`), metadata writes (`set_times`, `la_chmod`, `set_fflags_platform`), deferred fixup list.
- **Dependencies:** Win32 file APIs (`CreateFileW/CreateFile2`, `FindFirstFileW`, `SetFileTime`, `DeviceIoControl`, reparse tags), archive internals and time conversion helpers.
- **Integration role:** Platform peer of the POSIX backend behind the same vtable contract and public `archive_write_disk_*` APIs.
- **Risks:** Long-path/permissive-path conversion is complicated; symlink semantics vary by Windows version/privilege; ACL/xattr support is mostly stubbed; ownership semantics are limited.
- **Study notes:** Compare with POSIX file for shared control flow, then focus on Windows-specific divergences (path rules, handle-based I/O, sparse marking, limited metadata fidelity).

### `sources/base-system/libarchive/libarchive/archive_write_filter.3`
- **Purpose:** Man page for configuring write-side output filters (compression/encoding/program).
- **Important symbols/config:** `archive_write_add_filter_*`, `archive_write_add_filter_by_name`, program filter variant.
- **Dependencies:** Public libarchive write API (`archive.h`).
- **Integration role:** User-facing documentation mapping filter selection to archive output behavior.
- **Risks:** Docs mention supported filters, but runtime availability can depend on build options.
- **Study notes:** Clarifies return convention (`ARCHIVE_OK`/`ARCHIVE_FATAL`) and that filtered output is blocked correctly.

### `sources/base-system/libarchive/libarchive/archive_write_finish_entry.3`
- **Purpose:** Man page for `archive_write_finish_entry`.
- **Important symbols/config:** Emphasizes automatic invocation by `archive_write_header`/`archive_write_close`; for `archive_write_disk`, it flushes pending metadata changes.
- **Dependencies:** Public API docs set.
- **Integration role:** Defines lifecycle boundary per-entry.
- **Risks:** Misuse (not handling non-OK returns) can hide partial-write/metadata failures.
- **Study notes:** Useful when diagnosing per-entry failures surfaced late in finish/close stages.

### `sources/base-system/libarchive/libarchive/archive_write_format.3`
- **Purpose:** Man page for selecting output archive format (explicit, by name, or by extension).
- **Important symbols/config:** `archive_write_set_format_*`, `archive_write_set_format_filter_by_ext[_def]`, supported extension mapping list.
- **Dependencies:** Public API and format constants in `archive.h`.
- **Integration role:** Front-door for format selection before `archive_write_open*`.
- **Risks:** By-extension selection is heuristic and limited to listed suffixes.
- **Study notes:** Distinguish “format only” calls from extension-based calls that also choose filters.

### `sources/base-system/libarchive/libarchive/archive_write_free.3`
- **Purpose:** Man page for teardown APIs: `archive_write_fail`, `archive_write_close`, `archive_write_finish` (deprecated), `archive_write_free`.
- **Important symbols/config:** `archive_write_fail` marks object unusable; `archive_write_free` may call close implicitly.
- **Dependencies:** Public write API.
- **Integration role:** Documents cleanup/error-handling contract for writers.
- **Risks:** Calling only `archive_write_free` can lose detailed close error context.
- **Study notes:** For robust callers, invoke `archive_write_close` explicitly, inspect errors, then `archive_write_free`.

### `sources/base-system/libarchive/libarchive/archive_write_header.3`
- **Purpose:** Man page for `archive_write_header`.
- **Important symbols/config:** Header emission from `struct archive_entry`; return spectrum includes `ARCHIVE_RETRY/WARN/FATAL`.
- **Dependencies:** `archive_entry` API.
- **Integration role:** Defines the per-entry start operation in write pipeline.
- **Risks:** Non-fatal returns still require caller policy decisions (continue vs abort).
- **Study notes:** Pair with `archive_write_data` and `archive_write_finish_entry` semantics when tracing writer behavior.

### `sources/base-system/libarchive/libarchive/archive_write_new.3`
- **Purpose:** Man page for constructor `archive_write_new`.
- **Important symbols/config:** Allocates/initializes writer object; returns `NULL` on error.
- **Dependencies:** Core libarchive object model.
- **Integration role:** First call in writer setup chain.
- **Risks:** Minimal; caller must still set format/filter/open target before writing.
- **Study notes:** This is the root of standard API choreography documented across other man pages.

### `sources/base-system/libarchive/libarchive/archive_write_open.3`
- **Purpose:** Man page for opening writer destinations via generic callbacks and convenience wrappers.
- **Important symbols/config:** `archive_write_open2` (preferred), `archive_write_open_fd`, `_FILE`, `_filename`, `_memory`; callback typedef contracts and error propagation expectations.
- **Dependencies:** Public write API and client-provided callbacks.
- **Integration role:** Freezes configuration and binds archive stream to sink implementation.
- **Risks:** Callback misuse can break blocking guarantees, especially for tape/block devices; free callback semantics differ from close callback.
- **Study notes:** Key reference for custom sink implementations and lifecycle guarantees (open/close/free ordering).

### `sources/base-system/libarchive/libarchive/archive_write_open_fd.c`
- **Purpose:** Convenience adapter that opens a writer on an existing file descriptor.
- **Important symbols/config:** `struct write_fd_data`, callbacks `file_open/file_write/file_free`, binary-mode switch on Windows/Cygwin, `archive_write_set_skip_file` from `fstat`.
- **Dependencies:** `archive_write_open2`, `write(2)`, `fstat`, block-padding settings via `archive_write_set_bytes_in_last_block`.
- **Integration role:** Bridges generic callback API to fd sinks while applying sane defaults for skip-file protection and last-block behavior.
- **Risks:** Write loop handles `EINTR`, but caller still depends on fd validity and external buffering assumptions.
- **Study notes:** Good template for implementing other custom `archive_write_open2` transports.

### `sources/base-system/libarchive/libarchive/archive_write_open_file.c`
- **Purpose:** Convenience adapter for `FILE*` outputs.
- **Important symbols/config:** `struct write_FILE_data`, callbacks using `fwrite`, simple `file_open` no-op, cleanup frees wrapper only.
- **Dependencies:** `archive_write_open2`, stdio.
- **Integration role:** Lightweight sink wrapper for stdio streams.
- **Risks:** Not safe for strict block-device/tape semantics (as noted in docs); stdio buffering can obscure write granularity.
- **Study notes:** Minimal adapter; contrast with `archive_write_open_fd.c` for safer device-oriented behavior.

