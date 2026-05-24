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
