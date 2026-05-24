## Chunk Notes: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00007/00037`)

### Purpose in this chunk
This segment transitions from VDBE opcode name metadata into two major SQLite VFS implementations:
- `os_kv.c`: an experimental key/value-backed VFS (`kvvfs`), mainly aimed at WASM/browser-style storage.
- `os_unix.c`: the core Unix VFS, including locking strategies, syscall indirection, shared-memory/WAL plumbing, mmap I/O, and file-control logic.

### Important symbols and configuration
- VDBE opcode table tail: opcode names like `AggStep`, `VOpen`, `TableLock`, etc., used for explain/debug/introspection mapping.
- `#if SQLITE_OS_KV || (SQLITE_OS_UNIX && defined(SQLITE_OS_KV_OPTIONAL))`: gates `kvvfs`.
- `KVVfsFile`, `sqlite3OsKvvfsObject`, `sqlite3KvvfsMethods`: core KV-VFS state and method indirection layer (swappable in WASM).
- KV storage helpers: `kvrecordRead/Write/Delete`, `kvvfsEncode`, `kvvfsDecode`, `kvvfsDecodeJournal`.
- Unix VFS core structs: `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`.
- Locking mode implementations: POSIX (`unixLock`), no-lock, dotfile, flock, VxWorks semaphore, AFP/NFS (Apple).
- Compile-time pivots:
  - `SQLITE_ENABLE_LOCKING_STYLE`, `SQLITE_WASI`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_MAX_MMAP_SIZE`, `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`
  - platform guards (`__APPLE__`, `__linux__`, `OS_VXWORKS`).

### Dependencies
- Heavy POSIX/syscall surface: `open/close/fcntl/fstat/pread/pwrite/mmap/munmap/mremap/ioctl/flock`.
- Filesystem/time APIs: `stat`, `gettimeofday`, `fsync/fdatasync`, `utime`, `statfs`.
- SQLite core mutex/logging/error macros and VFS/io-method interfaces.

### Integration role
- In this vendored `go-sqlite3` amalgamation, this chunk provides the portability/storage substrate beneath pager/WAL.
- `os_kv.c` is optional/specialized, while `os_unix.c` is the mainstream backend for Linux/macOS builds.
- The syscall indirection table (`aSyscall`) enables testing/fault injection/sandbox overrides without changing higher layers.

### Risks and edge cases to watch
- KV-VFS is explicitly “experimental”; weaker durability/concurrency semantics than standard file VFS.
- KV encoding/decoding and journal text format are compact but subtle; malformed/truncated data paths can yield `IOERR`.
- Multiple lock styles have different concurrency guarantees (`dotlock`/`flock` collapse to coarse exclusive behavior).
- POSIX lock semantics are tricky across threads/processes; code uses inode-level bookkeeping to mitigate.
- Shared-memory (`-shm`) lifecycle and DMS lock logic are correctness-critical for WAL safety.
- Extensive platform `#ifdef` branching increases risk of less-tested combinations.

### Study notes
- Read in this order for comprehension:
  1. `unixFile`/`unixInodeInfo` data model.
  2. `unixLock`/`posixUnlock` state transitions.
  3. WAL shared-memory path: `unixOpenSharedMemory` → `unixShmMap` → `unixShmLock`.
  4. `unixFileControl` and `fcntl` operations used by pager.
  5. KV-VFS encode/decode + journal sync path for contrast.
- Chunk ends mid-`unixOpen`; full open-path behavior needs next chunk for completion.
