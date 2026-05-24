## Chunk Notes: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00007/00037`)

### Purpose
This chunk spans three amalgamated regions:
- Tail of VM opcode name/help table (`opcodes.c`).
- Most of `os_kv.c`: an experimental key/value-backed SQLite VFS (`kvvfs`), aimed especially at WASM/browser storage use.
- Early/large part of `os_unix.c`: Unix VFS core (file open/read/write/sync, locking models, shared-memory/WAL plumbing, mmap handling, syscall indirection).

### Important Symbols / Configuration
- `SQLITE_OS_KV`, `SQLITE_OS_KV_OPTIONAL`, `SQLITE_WASM`: gate kvvfs build and JS-overridden storage hooks.
- `KVVfsFile`, `sqlite3_kvvfs_methods`, `sqlite3KvvfsMethods`: kvvfs file state + swappable storage backends.
- `KVRECORD_KEY_SZ` (default `32`), `SQLITE_KVOS_SZ` (`133073`): key and internal buffer sizing limits.
- `kvvfsEncode` / `kvvfsDecode`: binary<->text codec (hex for nonzero bytes; base-26 run-length for zeros).
- `sqlite3OsKvvfsObject`: kvvfs vfs registration object.
- `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_ENABLE_SETLK_TIMEOUT`, `SQLITE_MAX_MMAP_SIZE`, `SQLITE_WASI`: major Unix VFS behavior switches.
- `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`: core Unix per-fd/per-inode/per-shm state.
- `aSyscall[]`: runtime-overridable syscall table (`open`, `fcntl`, `mmap`, etc.) used for sandboxing/testing/fault injection.
- Lock implementations present: POSIX advisory (`unixLock`), `nolock`, `dotlock`, `flock`, VxWorks semaphore, AFP/NFS variants.

### Dependencies
- Heavy POSIX dependency: `open/read/write/fcntl/fstat/ftruncate/fsync/fdatasync/mmap/munmap/gettimeofday`.
- Optional platform branches: Apple, Linux (F2FS atomic ioctl), VxWorks, WASI, Android behavior workarounds.
- SQLite internals: `sqlite3_vfs`, `sqlite3_io_methods`, mutex APIs, URI parameter parsing, error/log helpers.

### Integration Role
- This is storage/locking infrastructure beneath SQLite pager/WAL layers.
- In this vendored `go-sqlite3` amalgamation, these routines define runtime durability and concurrency semantics for all DB I/O.
- kvvfs is registered either as default (`sqlite3_os_init` when `SQLITE_OS_KV`) or optional (`sqlite3KvvfsInit` under Unix optional mode).
- Unix VFS chooses lock strategy via finder functions (`posixIoFinder`, `dotlockIoFinder`, etc.) and composes them into `sqlite3_io_methods`.

### Risks / Fragility
- kvvfs codec and journal text format are custom; malformed data handling is conservative but brittle (decode failures map to I/O errors).
- kvvfs intentionally weak OS-like behavior (e.g., `xRandomness` returns zeros, minimal lock semantics) may be unsuitable outside intended WASM/browser scenarios.
- Buffer sizing (`SQLITE_KVOS_SZ`) tightly couples max page size and encoding expansion; changes to page size assumptions are high risk.
- Unix locking code is race-sensitive and highly platform-conditional; regressions often appear only on specific filesystems/NFS/AFP/WASI/VxWorks paths.
- Fallback lock styles (`dotlock`, `flock`, semaphore) reduce concurrency to near-exclusive access and can affect throughput.

### Study Notes
- Treat `os_kv.c` as a specialized VFS adapter; focus on key naming (`"sz"`, `"jrnl"`, page-number keys) and sync points (`xSync`, `SQLITE_FCNTL_SYNC`).
- For Unix behavior, start from `fillInUnixFile()` + finder selection, then trace lock transitions in `unixLock()/posixUnlock()`.
- For WAL issues, follow `unixOpenSharedMemory() -> unixShmMap()/unixShmLock()/unixShmUnmap()`.
- Keep compile-time matrix in view; many branches are dead unless specific macros/platforms are active.
