## CHUNK: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (`chunk-eb3477f85b53-00008-of-00037`)

### Purpose
This chunk spans the end of Unix VFS implementation and the beginning of Windows VFS (`os_win.c`) inside SQLite amalgamation. It defines how SQLite opens/deletes/accesses files, resolves paths, loads extensions, handles randomness/time/sleep, and performs locking (including macOS proxy locking and Windows WAL/shared-memory locking).

### Important symbols and configuration
- Unix open/access/path:
  - `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`
  - `DbPath`, `appendOnePathElement`, `appendAllPathElements` for canonical path building + symlink resolution.
- Unix dynamic loading/time/random:
  - `unixDlOpen/unixDlSym/unixDlClose/unixDlError`
  - `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`, `unixGetLastError`
- Proxy locking (macOS only):
  - `proxyLockingContext`
  - `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyTransformUnixFile`, `proxyFileControl`
  - Controlled by `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_PREFER_PROXY_LOCKING`, `SQLITE_FORCE_PROXY_LOCKING`, `LOCKPROXYDIR`.
- Unix VFS registration:
  - `sqlite3_os_init`, `sqlite3_os_end`
  - Registers variants like `unix`, `unix-none`, `unix-dotfile`, `unix-afp`, `unix-proxy` depending on macros/platform.
- Windows VFS starts:
  - Core structs: `winFile`, `winVfsAppData`, `winShm`, `winShmNode`
  - Syscall indirection table `aSyscall[]` with `winSetSystemCall/winGetSystemCall/winNextSystemCall`
  - File ops: `winOpen`, `winRead`, `winWrite`, `winTruncate`, `winSync`, `winFileControl`, `winDelete`, `winAccess`
  - Locking: `winLock`, `winUnlock`, `winCheckReservedLock`, `winGetReadLock`
  - WAL shared-memory: `winShmMap`, `winShmLock`, `winShmBarrier`, `winShmUnmap`
  - Optional allocator: `SQLITE_WIN32_MALLOC` (`winMem*` functions).

### Dependencies
- POSIX/Unix: `open`, `unlink`, `stat/lstat/readlink`, `gettimeofday`, `nanosleep`, `dlopen`, `fstatfs`.
- macOS-specific: `statfs`, `MNT_LOCAL`, `gethostuuid`, AFP/NFS locking styles.
- Windows API: `CreateFile*`, `LockFile(Ex)`, `MapViewOfFile`, `CreateFileMapping*`, `FlushFileBuffers`, `GetFileAttributes*`, etc.
- SQLite core hooks:
  - `sqlite3_vfs`, `sqlite3_io_methods`, `sqlite3_file_control`
  - memory/logging/mutex APIs (`sqlite3_malloc64`, `sqlite3_log`, `sqlite3_mutex_*`)
  - URI option parsing (`sqlite3_uri_boolean`, `sqlite3_uri_parameter`).

### Integration role
- This is platform I/O substrate under pager/WAL.  
- Correctness of locking, fsync, path handling, and error mapping here directly determines transaction safety, concurrency behavior, and portability.
- Proxy locking bridges unreliable network filesystem semantics by moving byte-range locks to local proxy files while coordinating with conch files.

### Risks and sharp edges
- Heavy compile-time branching; behavior differs significantly by macro/platform.
- Proxy-locking stale-lock break logic is complex and timing-sensitive (`sleep`/mtime/host-id checks).
- Path canonicalization and symlink traversal limits (`SQLITE_MAX_SYMLINK`) can affect unusual filesystem layouts.
- Windows retry loops for AV/indexer interference may mask latency spikes.
- Mixed lock handles in WAL shared-memory (`bUseSharedLockHandle`) increase state complexity.
- Error handling often maps OS errors to SQLite codes; incorrect mapping can mislead upper layers.

### Study notes
- Treat Unix and Windows halves as separate subsystems with similar VFS contracts.
- For lock debugging, follow call chains from `xLock/xUnlock` and `xShmLock` rather than top-level open.
- For file-open bugs, inspect flag normalization/asserts first (`READONLY/READWRITE/CREATE/EXCLUSIVE/DELETEONCLOSE` invariants).
- For platform-specific incidents, check relevant macros in build config before reasoning about runtime behavior.
