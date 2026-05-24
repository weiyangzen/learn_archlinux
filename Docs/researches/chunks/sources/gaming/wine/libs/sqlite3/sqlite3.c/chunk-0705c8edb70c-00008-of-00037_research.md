## Chunk `chunk-0705c8edb70c-00008-of-00037` — `sources/gaming/wine/libs/sqlite3/sqlite3.c` (partial)

### Purpose
This chunk spans the tail of Unix VFS (`os_unix.c`) and a large beginning/mid-section of Windows VFS (`os_win.c`) inside amalgamated `sqlite3.c`. It implements platform-specific file I/O, locking, path handling, shared-memory/WAL primitives, syscall indirection, and OS initialization/registration.

### Important symbols and configuration
- Unix path/access/time:
  - `unixAccess`, `unixFullPathname`, `DbPath`, `appendOnePathElement`, `appendAllPathElements`
  - `unixDlOpen/unixDlSym/unixDlError/unixDlClose`
  - `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`, `unixGetLastError`
- Apple proxy locking (only when `__APPLE__ && SQLITE_ENABLE_LOCKING_STYLE`):
  - `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyLock/proxyUnlock/proxyClose`, `proxyFileControl`
  - Conch/proxy constants: `PROXY_HOSTIDLEN`, `PROXY_CONCHVERSION`, `PROXY_MAXCONCHLEN`
- Unix VFS registration:
  - `sqlite3_os_init`, `sqlite3_os_end`, `UNIXVFS(...)`, VFS names (`unix`, `unix-none`, `unix-dotfile`, `unix-proxy`, etc. by build flags)
- Windows platform setup:
  - OS/API feature macros: `SQLITE_WIN32_HAS_ANSI`, `SQLITE_WIN32_HAS_WIDE`, path-size constants, NTDDI gates
  - `winFile`, `winVfsAppData`, control bits `WINFILE_RDONLY/WINFILE_PERSIST_WAL/WINFILE_PSOW`
  - Overrideable syscall table `aSyscall[]` + `winSetSystemCall/winGetSystemCall/winNextSystemCall`
- Windows I/O and locking:
  - Core methods: `winOpen`, `winClose`, `winRead`, `winWrite`, `winTruncate`, `winSync`, `winFileSize`
  - Locking: `winLock`, `winUnlock`, `winCheckReservedLock`, `winGetReadLock`
  - No-lock variant: `winNolockLock/winNolockUnlock/...`
- WAL/shared memory on Windows:
  - `winShmNode`, `winShm`, `winShmMap`, `winShmLock`, `winShmUnmap`, `winLockSharedMemory`
- Windows path/encoding utilities:
  - `winConvertFromUtf8Filename`, `winUtf8ToUnicode`, `winUnicodeToUtf8`, `winMbcsToUtf8`, etc.
  - Temp and access helpers: `winGetTempname`, `winAccess`, `winDelete`, `winFullPathnameNoMutex`

### Dependencies
- Unix/POSIX: `stat/lstat/readlink/getcwd/access/gettimeofday/nanosleep/dlopen/dlsym`, file locks, errno.
- Apple-specific: `gethostuuid`, `statfs`, AFP/NFS/locking-style branches.
- Windows: large Win32 API surface (`CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage`, heap APIs, etc.), with runtime syscall indirection for testing/fault injection/sandboxing.
- SQLite core integration points: `sqlite3_vfs`, `sqlite3_io_methods`, `sqlite3_file_control`, WAL lock constants, global config (`sqlite3GlobalConfig`), mutex subsystem, test/fault macros.

### Integration role
- This code is the OS boundary for SQLite storage semantics.
- It maps SQLite’s abstract operations (`xOpen/xRead/xLock/xShmMap/...`) to platform primitives and chooses locking styles/VFS variants at init.
- It directly governs correctness of concurrency (journal/WAL locking), durability (`xSync`), and filename resolution.

### Risks and sharp edges
- Heavy compile-time branching (`SQLITE_*`, OS-specific macros) makes behavior highly configuration-dependent.
- Proxy locking logic is complex; stale-conch breaking and host-ID matching can be failure-prone in distributed/network FS scenarios.
- No-lock modes (`unix-none`, Win no-lock methods) can corrupt DB under concurrent writers.
- Windows retry loops for AV/share violations can mask latency and produce timing-sensitive behavior.
- Mmap + truncate/fetch interaction is subtle (explicit guards for outstanding fetch refs).
- Path conversion (UTF-8/UTF-16, Cygwin, long-path prefixes) is a frequent portability bug vector.
- Uses deprecated/version-gated APIs (`GetVersionEx` paths) with compatibility fallbacks.

### Study notes
- Trace one end-to-end call path per platform: `xOpen -> xLock -> xRead/xWrite -> xSync -> xClose`.
- For locking, compare state transitions in `winLock` and proxy-lock flows (`proxyTakeConch` + `proxyLock`).
- Review `aSyscall[]` + `winSetSystemCall` to understand testability and runtime override behavior.
- Validate WAL understanding through `winShmLock/winShmMap` and DMS lock protocol.
- Keep platform guards visible while reading; many functions exist only in specific build targets.
