# Research: sources/gaming/wine/dlls/ntdll/unix/file.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ntdll/unix/file.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/unix/file.c/chunk-f782b3d22f55-00001-of-00002_research.md` |
| 2 | 262144-267147 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/unix/file.c/chunk-f782b3d22f55-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f782b3d22f55-00001-of-00002`

## CHUNK Research Notes: `sources/gaming/wine/dlls/ntdll/unix/file.c` (bytes `0-262144`)

### Purpose
Implements Wine `ntdll` Unix-side file/directory layer that maps Windows NT file semantics onto POSIX/host APIs.  
This chunk covers most core machinery: path translation, directory enumeration, metadata translation, file create/open/query/set, async read/write/ioctl plumbing, volume/device queries, and reparse-point handling.

### Important Symbols / Configuration
- Core globals:
  - `show_dot_files`, `start_umask`, `is_case_sensitive` (static FALSE), `dir_mutex`, `mnt_mutex`.
  - Directory cache: `dir_data_cache`, `dir_data_cache_size`, `struct dir_data`.
  - Ignored scan roots: `ignored_files[MAX_IGNORED_FILES]`.
- Key constants/macros:
  - DOS/NT path prefixes: `nt_prefixW`, `dos_prefixW`, `unc_prefixW`, `unix_prefixW`.
  - Xattr keys: `SAMBA_XATTR_DOS_ATTRIB`, `XATTR_REPARSE`.
  - `MAXIMUM_REPARSE_COUNT`, `MAX_DIR_ENTRY_LEN`, wildcard helpers.
- Platform gates (`#ifdef` heavy):
  - Linux VFAT/ext flags, mount parsing, `fstatfs`.
  - Apple `getattrlist`, CoreFoundation free-space key.
  - BSD/Solaris mount/device/statfs variants.
  - Android `getmntent` replacement.

### Dependencies
- Wine internals:
  - Server RPC macros: `SERVER_START_REQ`, `wine_server_call`, `server_get_unix_fd`, async registration/completion.
  - NT types/status/interfaces (`winternl`, `ntifs`, IOCTL headers, mountmgr).
  - Socket/serial/tape/cdrom helper entry points.
- Host OS:
  - `stat/lstat/fstatat`, `openat`, `readdir`, `poll`, xattrs, `ioctl`, `futimens/futimes`, mount tables (`mtab`, `fstab`, etc.).
- Registry:
  - `HKCU\Software\Wine\ShowDotFiles` consumed in `init_files()`.

### Integration Role
- Acts as the primary translation boundary between Win32/NT file syscalls and Unix filesystem behavior.
- Feeds Wine server object model with Unix paths and metadata.
- Ensures NT-compatible outputs for:
  - `NtCreateFile`, `NtOpenFile`, `NtDeleteFile`
  - `NtQueryDirectoryFile`, `NtQueryInformationFile`, `NtSetInformationFile`
  - `NtReadFile`/`NtWriteFile`(+scatter/gather), `NtDeviceIoControlFile`, `NtFsControlFile`
  - volume/device info queries and cancellation APIs.
- Implements WOW64 filesystem redirection logic on 32-bit side (`system32` ↔ `syswow64`, exceptions list).

### Risks / Edge Cases
- Case sensitivity behavior is heuristic/platform-dependent; global `is_case_sensitive = FALSE` affects short-name hashing/matching assumptions.
- Reparse handling is complex and recursive; bounded by `MAXIMUM_REPARSE_COUNT` but still high-risk for path corner cases.
- Directory enumeration uses process CWD switching (`fchdir`) guarded by `dir_mutex`; fragile if future code bypasses lock.
- Static caches (`fs_cache[64]`, drive cache, dir cache) can stale/outgrow and degrade behavior/perf.
- Xattr-based DOS attribute/reparse emulation is filesystem-dependent; missing/partial xattr support changes semantics.
- Many stubs/FIXMEs (`not implemented` paths, partial info classes, limited fsctl support) can cause app-specific incompatibilities.
- Async I/O completion paths combine server + Unix nonblocking loops; subtle status transitions (`SUCCESS` vs `PENDING`) are error-prone.

### Study Notes
- Trace key call chains:
  - Name resolution: `get_nt_and_unix_names()` → `nt_to_unix_file_name*()` → `lookup_unix_name()` → `find_file_in_dir()` / reparse resolution.
  - Directory query: `NtQueryDirectoryFile()` → `get_cached_dir_data()` → `get_dir_data_entry()`.
  - File metadata: `fd_get_file_info()`/`get_file_info()` + `fill_file_info()`.
  - Async read/write: `NtReadFile`/`NtWriteFile` + `register_async` + completion callbacks.
- Pay attention to status mapping boundaries:
  - `errno_to_status()` is central and imperfect for uncommon host errors.
- This chunk ends mid-`NtQueryObject`; remaining object-query logic is in the next chunk.

### Chunk 2: `chunk-f782b3d22f55-00002-of-00002`

## `sources/gaming/wine/dlls/ntdll/unix/file.c` (chunk `f782b3d22f55-00002-of-00002`)

### Purpose
This chunk implements object metadata query/set paths in Wine’s NTDLL Unix layer, specifically:
- Tail of `NtQueryObject(...)` handling several `OBJECT_INFORMATION_CLASS` cases.
- Full `NtSetInformationObject(...)` with support for handle flag updates.

### Important symbols and configuration
- `NtSetInformationObject(HANDLE, OBJECT_INFORMATION_CLASS, void*, ULONG)`
- `ObjectTypeInformation`, `ObjectTypesInformation`, `ObjectHandleFlagInformation` switch cases.
- `OBJECT_TYPE_INFORMATION`, `OBJECT_TYPES_INFORMATION`, `OBJECT_HANDLE_FLAG_INFORMATION`.
- Wine server request macros and helpers:
  - `SERVER_START_REQ(...)` / `SERVER_END_REQ`
  - `wine_server_call(req)`
  - `wine_server_obj_handle(handle)`
  - `wine_server_set_reply(req, buffer, size)`
- Status/error handling:
  - `STATUS_SUCCESS`
  - `STATUS_INFO_LENGTH_MISMATCH`
  - `STATUS_BUFFER_OVERFLOW`
  - `STATUS_INVALID_BUFFER_SIZE`
  - `STATUS_NOT_IMPLEMENTED`
- Handle flags:
  - `HANDLE_FLAG_INHERIT`
  - `HANDLE_FLAG_PROTECT_FROM_CLOSE`

### Dependencies
- Strong dependency on Wine server RPC contract (`get_object_type`, `get_object_types`, `set_handle_info`) and reply layout (`struct object_type_info`, `reply->count`, `reply->old_flags`, `reply->total`).
- Depends on Windows-compatible structure sizing/alignment behavior (`DWORD_PTR` alignment, `MaximumLength`, explicit null terminator accounting).

### Integration role
- Acts as compatibility bridge between Windows NT object APIs and Wine server internals.
- Converts server-side object type data into Windows ABI-visible output buffers.
- Enforces NT-style buffer-sizing semantics (`used_len` out-size + mismatch status).
- Supports querying and setting inheritable/protect-close handle flags through shared server request path.

### Risks / edge cases
- Fixed temporary allocation in `ObjectTypesInformation` (`size` assumes max ~32 types, avg 16 chars) can underfit; currently only logs `FIXME` on overflow status.
- Manual pointer arithmetic and alignment (`total`, `pos`, casted pointer moves) are error-prone if server reply format changes.
- Buffer length checks vary by case; correctness relies on exact structure and terminator size math.
- Unsupported info classes return `STATUS_NOT_IMPLEMENTED`, which may cause app compatibility gaps.

### Study notes
- Trace the corresponding server-side handlers for `get_object_type(s)` and `set_handle_info` to verify reply-size guarantees.
- Compare `ObjectTypesInformation` packing/alignment with native Windows behavior for ABI fidelity.
- Investigate whether dynamic resize/retry should replace fixed-size `malloc(size)` for object types enumeration.
- Review call sites relying on `ObjectHandleFlagInformation` query path (implemented via `set_handle_info` with zero mask) to ensure semantics match expectations.
