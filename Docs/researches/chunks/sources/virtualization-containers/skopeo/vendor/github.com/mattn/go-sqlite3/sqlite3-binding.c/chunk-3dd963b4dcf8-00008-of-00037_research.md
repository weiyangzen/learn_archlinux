### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk view)

**Purpose**
- This chunk is the SQLite VFS/OS layer implementation boundary: end of Unix VFS (`os_unix.c`), full proxy-locking block for macOS, Unix VFS registration, then large early/mid Windows VFS implementation (`os_win.c`).
- It translates SQLite file/lock/time/random/path operations into platform syscalls.

**Important symbols / configuration**
- Unix open/delete/path/time/load-ext: `unixOpen`, `unixDelete`, `unixAccess`, `unixFullPathname`, `unixDlOpen/unixDlSym`, `unixRandomness`, `unixSleep`, `unixCurrentTimeInt64`.
- Proxy locking (macOS only): `proxyLockingContext`, `proxyTakeConch`, `proxyConchLock`, `proxyBreakConchLock`, `proxyTransformUnixFile`, `proxyFileControl`, `proxyLock/proxyUnlock/proxyClose`.
- Unix VFS registration: `sqlite3_os_init`, `UNIXVFS(...)`, variants like `unix`, `unix-none`, `unix-dotfile`, `unix-afp`, `unix-proxy`.
- Windows capability gates/macros: `SQLITE_OS_WIN*`, `SQLITE_WIN32_HAS_ANSI/WIDE`, `SQLITE_WIN32_CREATEFILEMAPPINGA`, `SQLITE_ENABLE_SETLK_TIMEOUT`.
- Win syscall indirection table: `aSyscall[]`, `winSetSystemCall`, `winGetSystemCall`, `winNextSystemCall`.
- Win file I/O + locking: `winOpen`, `winRead`, `winWrite`, `winSync`, `winLock`, `winUnlock`, `winFileControl`.
- WAL shared memory on Windows: `winShmNode`, `winShm`, `winShmMap`, `winShmLock`, `winShmUnmap`.
- Optional Win allocator path: `SQLITE_WIN32_MALLOC`, `winMem*`.

**Dependencies**
- POSIX APIs: `open`, `unlink`, `stat/lstat/readlink`, `gettimeofday`, `nanosleep`, `dlopen/dlsym`.
- macOS-specific FS/locking behavior: `statfs`, AFP/NFS logic, conch/proxy lock files.
- Win32 APIs: `CreateFile*`, `LockFileEx`, `MapViewOfFile`, `FormatMessage`, `GetTempPath`, heap APIs, etc.
- SQLite core hooks: VFS method tables, `sqlite3_vfs_register`, `sqlite3_file_control`, URI params, WAL locking constants.

**Integration role**
- This is the critical portability shim used by SQLite core; `go-sqlite3` vendors it so container tooling (here via skopeo dependency tree) gets stable cross-platform DB behavior without external SQLite linkage assumptions.
- Locking mode selection and VFS variant registration here directly control runtime concurrency semantics.

**Risks / sharp edges**
- Very high compile-time branching means behavior differs substantially by platform/build flags.
- Proxy-locking/conch recovery can return `BUSY` or break stale locks; correctness depends on host-ID and file timestamps.
- “No-lock” modes (`unix-none`, `winIoNolockMethod`) can corrupt DB under concurrent writers.
- Windows retry logic for AV/share violations may hide intermittent filesystem contention and increase latency.
- Mmap + truncate interaction is conservative (truncate no-op with outstanding fetch refs), affecting vacuum/shrink expectations.
- Path canonicalization and symlink resolution have subtle security/consistency implications (`O_NOFOLLOW`, symlink expansion).

**Study notes**
- This chunk starts/ends mid-function; review adjacent chunks for full control flow of `unixOpen` and `winFullPathnameNoMutex`.
- For lock debugging, trace `xLock/xUnlock/xCheckReservedLock` method bindings per VFS name.
- For WAL issues on Windows, focus on `winShmLock` masks and `WIN_SHM_*` byte ranges plus timeout config (`SQLITE_ENABLE_SETLK_TIMEOUT`).
