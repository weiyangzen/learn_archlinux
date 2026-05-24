## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `chunk-0705c8edb70c-00007-of-00037`)

**Purpose (this chunk)**
- Finishes `os_kv.c` (SQLite key/value VFS, `kvvfs`) and begins `os_unix.c` (main Unix VFS backend).
- `kvvfs` maps DB/journal content to text-encoded key/value records (designed for WASM/browser storage use-cases).
- `os_unix` defines platform feature macros, syscall indirection, file/inode/shm state, locking strategies, and core Unix I/O methods.

**Important symbols/configuration**
- K/V VFS objects:
  - `sqlite3OsKvvfsObject` method table with `kvvfsOpen/Delete/Access/...`.
  - `kvvfs_db_io_methods`, `kvvfs_jrnl_io_methods`.
  - `sqlite3_kvvfs_methods` + global `sqlite3KvvfsMethods` indirection (`xRead/xWrite/xDelete`, `nKeySize`) for WASM-side method swapping.
- K/V storage helpers:
  - `kvstorageMakeKey`, `kvstorageRead/Write/Delete`, `KVSTORAGE_KEY_SZ`.
  - `kvvfsEncode` / `kvvfsDecode` custom binary<->text format (hex for nonzero bytes, base-26 run-length for zero bytes).
  - `kvvfsReadDb/WriteDb`, `kvvfsReadJrnl/WriteJrnl`, `kvvfsSyncJrnl`, `kvvfsTruncate*`, `kvvfsFileControlDb`.
- Build switches around kvvfs:
  - `SQLITE_OS_KV`, `SQLITE_OS_UNIX`, `SQLITE_OS_KV_OPTIONAL`, `SQLITE_WASM`, `SQLITE_OS_KV_ALWAYS_LOCAL`.
- Unix VFS core types:
  - `unixFile`, `unixInodeInfo`, `unixShmNode`, `unixShm`, `UnixUnusedFd`, `unixFileId`.
- Unix locking + I/O strategy functions:
  - POSIX path: `unixLock/unixUnlock/posixUnlock`, `unixCheckReservedLock`.
  - Alternative lock styles: `nolock*`, `dotlock*`, `flock*`, `afp*`, `semX*`, `nfsUnlock`.
  - Syscall override interface: `aSyscall[]`, `unixSetSystemCall`, `unixGetSystemCall`, `unixNextSystemCall`.
- Unix VFS operational core:
  - `robust_open`, `robust_ftruncate`, `seekAndRead`, `seekAndWriteFd`, `unixRead`, `unixWrite`, `unixSync`, `unixTruncate`, `unixFileControl`, `unixOpen`, `fillInUnixFile`.

**Dependencies**
- Heavy POSIX dependencies: `open/close/read/write/pread/pwrite/fcntl/flock/mmap/munmap/mremap/stat/fstat/lseek/fsync/fdatasync/ioctl`.
- Platform-specific headers and branches (`__APPLE__`, `__linux__`, `OS_VXWORKS`, `SQLITE_WASI`, Android paths).
- Tight coupling to SQLite core constants and VFS contracts (`sqlite3_io_methods`, `sqlite3_vfs`, `SQLITE_FCNTL_*`, lock byte layout, WAL shared-memory protocol).

**Integration role**
- `kvvfs` provides a compact, text-storable backend for SQLite pages and rollback journal data; in WASM builds, JS can replace low-level storage calls.
- `os_unix` is the production Unix VFS backbone: open/close/read/write/sync/lock/shm/mmap behavior used by pager/WAL layers.
- Finder-based I/O method selection (`IOMETHODS(...)` + finder functions) connects runtime file type/filesystem characteristics to lock implementations.

**Risks / edge cases**
- `kvvfs` durability/concurrency is limited vs full filesystem VFS:
  - no shared-memory methods; locking is mostly stubbed (`kvvfsCheckReservedLock` always 0).
  - journal is fully buffered/encoded in memory; decode/encode correctness is critical.
- Custom encoding/decoding paths are nontrivial; malformed text or partial writes can surface as `SQLITE_IOERR`/short read behavior.
- Unix locking logic is complex and highly platform-conditional; subtle regressions can appear in:
  - multi-handle same-inode coordination,
  - close-deferred fd handling (`pUnused`),
  - NFS/AFP/dotlock fallback semantics,
  - setlk-timeout behavior.
- Fallback lock styles (`dotlock`, `flock`, named semaphores) trade correctness portability for reduced concurrency.

**Study notes**
- Follow two call chains first:
  - `unixOpen -> fillInUnixFile -> (finder) -> lock style methods`.
  - `unixRead/unixWrite/unixSync/unixLock` interactions with pager and WAL.
- For kvvfs understanding, track key schema:
  - DB size key `"sz"`, page keys as decimal page numbers, journal key `"jrnl"`.
- Treat this chunk as a boundary chunk: it contains both tail of `os_kv.c` and major initialization of `os_unix.c`; later chunks likely continue Unix VFS methods and VFS registration.
