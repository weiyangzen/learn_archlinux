## Chunk `chunk-eb3477f85b53-00007-of-00037` (partial `sqlite3.c`)

### Purpose
- This chunk transitions from VDBE opcode-name metadata into two major OS/VFS layers:
- `os_kv.c`: an experimental key/value-backed SQLite VFS (`kvvfs`), mainly for WASM/local/session storage style environments.
- `os_unix.c` (partial): the core Unix VFS implementation, including locking models, syscall indirection, file I/O, sync/truncate/mmap/WAL shared-memory support, and `sqlite3_io_methods` wiring.

### Important symbols and configuration
- Opcode tail (`opcodes.c`): opcode name/help table entries `Delete` through `Abortable`; mainly for diagnostics/explainability.
- `KVVfsFile`: per-handle state for kvvfs (`zClass`, journal buffer, db size/page size, encoded page buffer).
- `sqlite3_kvvfs_methods sqlite3KvvfsMethods`: indirection table so WASM builds can replace record read/write/delete with JS implementations.
- kvvfs codec:
- `kvvfsEncode()` encodes binary pages/journal to text (hex + base-26 zero-run encoding).
- `kvvfsDecode()` reverses text back to binary.
- kvvfs I/O methods: `kvvfsReadDb/Jrnl`, `kvvfsWriteDb/Jrnl`, `kvvfsSyncJrnl`, file-size/lock/file-control methods.
- Unix core structs:
- `unixFile`: per-open FD state (lock level, inode link, mmap state, flags, shm pointer, error tracking).
- `unixInodeInfo`: process-local lock accounting per inode.
- `unixShmNode` / `unixShm`: WAL shared-memory bookkeeping and lock state.
- Compile-time feature gates heavily shape behavior:
- `SQLITE_OS_KV`, `SQLITE_OS_UNIX`, `SQLITE_OS_KV_OPTIONAL`
- `SQLITE_WASM`, `SQLITE_WASI`
- `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_ENABLE_SETLK_TIMEOUT`
- `SQLITE_MAX_MMAP_SIZE`, `SQLITE_OMIT_WAL`
- `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, platform macros (`__APPLE__`, `__linux__`, `OS_VXWORKS`)

### Dependencies
- POSIX/syscall layer: `open/close/read/write/pread/pwrite/fcntl/ftruncate/fsync/fdatasync/stat/mmap/munmap/ioctl`.
- SQLite internals: `sqlite3_vfs`, `sqlite3_io_methods`, mutexes, logging, randomness, URI params, memory allocators.
- Optional platform APIs: AFP/macOS `fsctl`, VxWorks semaphores, Linux F2FS ioctls.

### Integration role
- kvvfs provides an alternate storage backend where “files” are persisted as text key/value entries (`sz`, `jrnl`, page-number keys).
- unix VFS section is the main production path on Unix-likes, selecting locking strategies (`posix`, `nolock`, `dotlock`, `flock`, `afp`, `nfs`, `proxy`, `vxworks sem`) and attaching them via `IOMETHODS(...)`.
- Shared-memory (`-shm`) and WAL lock orchestration are integrated here and tied into SQLite pager/WAL behavior through `xShmMap/xShmLock/xShmUnmap`.

### Risks and edge cases visible in this chunk
- kvvfs durability/concurrency is intentionally limited: coarse/no-op locking behavior, minimal randomness, experimental status.
- kvvfs relies on fixed-size text buffers/keys (`KVRECORD_KEY_SZ`, `SQLITE_KVOS_SZ`), so malformed or oversized encoded data paths are sensitive.
- Locking code is highly branchy and platform-specific; correctness depends on strict lock-order/mutex invariants (documented in comments).
- POSIX lock semantics are explicitly called out as tricky; internal inode-level lock accounting is critical to avoid cross-thread/process anomalies.
- WAL shared-memory path has many failure modes (readonly shm, map/extend races, lock contention), with nuanced fallback/error mapping.

### Study notes
- Trace lock lifecycle first: `unixLock()`/`posixUnlock()` plus `unixFileLock()` and `sqliteErrorFromPosixError()`.
- For WAL behavior, follow: `unixOpenSharedMemory()` → `unixShmMap()` → `unixShmLock()` → `unixShmUnmap()`.
- For kvvfs understanding, focus on encoding boundary: page/journal text serialization (`kvvfsEncode/Decode`) and sync points (`kvvfsSyncJrnl`, `SQLITE_FCNTL_SYNC` in db file-control).

