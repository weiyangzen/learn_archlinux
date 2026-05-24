## Chunk `chunk-fabd3b12e3fb-00008-of-00037` (from `sqlite3-binding.c`)

### Purpose
This chunk covers a major part of SQLite’s OS abstraction layer:
- Tail of Unix VFS (`os_unix.c`): file open/delete/access/path canonicalization, dynamic loading, randomness/time, proxy-locking (macOS).
- Unix VFS registration (`sqlite3_os_init/sqlite3_os_end`).
- Start of Windows VFS (`os_win.c`): platform feature gates, syscall indirection table, Win32 memory allocator option, file/lock/shm I/O methods, temp path/full path handling.

It is the portability core that lets SQLite run safely across Unix/macOS/Windows with correct locking semantics (including WAL/shared-memory).

### Important symbols and configuration
- Unix VFS ops: `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`, `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`.
- macOS proxy locking: `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyTransformUnixFile`, `proxyFileControl`.
- VFS registration macro/table: `UNIXVFS(...)`, `aVfs[]`, `sqlite3_vfs_register(...)`.
- Windows VFS core types: `winFile`, `winVfsAppData`, `winShm`, `winShmNode`.
- Windows I/O methods: `winRead`, `winWrite`, `winLock`, `winUnlock`, `winShmMap`, `winFileControl`, `winOpen`, `winDelete`, `winAccess`.
- Compile-time switches heavily shaping behavior:
  - `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_PREFER_PROXY_LOCKING`, `__APPLE__`
  - `SQLITE_OS_WIN`, `SQLITE_OS_WINCE`, `SQLITE_WIN32_HAS_ANSI/WIDE`
  - `SQLITE_OMIT_WAL`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_WIN32_MALLOC`, `SQLITE_NO_SYNC`, `SQLITE_OMIT_LOAD_EXTENSION`

### Dependencies
- POSIX/Unix: `open`, `unlink`, `fstatfs`, `readlink/lstat/getcwd`, `nanosleep`, `gettimeofday`, `dlopen/dlsym`.
- macOS-specific: `confstr(_CS_DARWIN_USER_TEMP_DIR)`, `gethostuuid`, `statfs` flags, AFP/NFS locking styles.
- Windows APIs (via overrideable syscall table `aSyscall[]`): `CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage*`, `GetTempPath*`, etc.
- SQLite internal helpers: `fillInUnixFile`, `robust_open/close`, `sqlite3_randomness`, `sqlite3_vfs_register`, `sqlite3_uri_*`, mutex/memory/logging APIs.

### Integration role
- This code is the low-level I/O backend used by SQLite core in `go-sqlite3` vendor build.
- It translates SQLite pager/WAL lock states into OS-specific locks and shared-memory mappings.
- It also exposes runtime control hooks (`xFileControl`, `xSetSystemCall`) used by higher layers/tests.

### Risks and edge cases
- High complexity from conditional compilation; behavior differs substantially per platform/build flags.
- Proxy-locking is intricate (conch/proxy files, stale-lock breaking, host-ID checks); correctness depends on filesystem semantics.
- Potentially fragile stale lock handling (timing/retry based).
- Antivirus/network-share retry logic on Windows can mask latent I/O races.
- `nolock` modes (`unix-none`, `winIoNolockMethod`) can corrupt DB if used with concurrent writers.
- In this chunk, `proxyCheckReservedLock()` lockless path appears to do `pResOut=0` (pointer assignment) instead of `*pResOut=0`; if not a transcription artifact, that is a correctness risk.

### Study notes
- Read flow for Unix: `unixOpen` -> `fillInUnixFile` -> optional `proxyTransformUnixFile`.
- Read flow for Windows: `winOpen` + `winIoMethod` table + `winLock/winShm*` for WAL.
- Focus on how SQLite lock states map to byte ranges and how WAL shm locks are acquired/released.
- Keep track of URI/env controls: `SQLITE_FORCE_PROXY_LOCKING`, `readonly_shm`, `exclusive`, `psow`.
