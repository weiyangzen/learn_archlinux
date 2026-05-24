# Research: sources/base-system/glibc/manual/llio.texi

Source group: `group-002417-ed24f269380c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/manual/llio.texi`

### Purpose
This file is the GNU C Library manual chapter for low-level I/O on file descriptors. It documents descriptor-based APIs (`open/read/write/lseek/fcntl/mmap/select/aio/...`), their flags, error semantics, thread/cancellation safety annotations, and portability notes (POSIX, GNU, Linux-specific behavior). It is reference documentation, not implementation code.

### Important Symbols and Configuration
- Core open/close APIs: `open/open64/openat/openat2/open_how/creat/close/close_range/closefrom`.
- Data transfer APIs: `read/write`, positional I/O (`pread/pwrite` + `*64`), vectored I/O (`readv/writev/preadv/pwritev`, `*v2` flags).
- Positioning/types: `lseek/lseek64`, `off_t/off64_t`, `ssize_t`, `SEEK_*` and BSD aliases (`L_SET`, etc.).
- Stream bridging: `fdopen`, `fileno`, `fileno_unlocked`, `STDIN_FILENO`/`STDOUT_FILENO`/`STDERR_FILENO`.
- Memory mapping: `mmap/mmap64/munmap/msync/mremap/madvise`, with many `MAP_*` and `MADV_*` options.
- Multiplexing/sync: `select` + `fd_set` macros, `sync/fsync/fdatasync`.
- AIO surface: `aiocb/aiocb64`, `aio_read/write`, `lio_listio`, `aio_error/return/suspend/cancel/fsync`, `aio_init`.
- Control/locking: `fcntl` commands (`F_GETFL`, `F_SETFL`, `F_GETFD`, `F_SETFD`, `F_SETLK*`, `F_OFD_*`, `F_SETOWN`), `struct flock`, `FD_CLOEXEC`, `O_*` flags.
- Key compile-time behavior: extensive `_FILE_OFFSET_BITS == 64` transparent remapping of APIs/types on 32-bit systems.

### Dependencies
- Headers referenced throughout: `fcntl.h`, `unistd.h`, `stdio.h`, `sys/uio.h`, `sys/mman.h`, `sys/select.h`, `aio.h`, `sys/ioctl.h`, `poll.h`, `sys/epoll.h`.
- Standards and platform tags are embedded per API (`POSIX.1`, `Unix98`, GNU, Linux, BSD), clarifying portability boundaries.
- Cross-references to other manual nodes (`File Status Flags`, `Interrupted Primitives`, `Descriptor-Relative Access`, etc.) indicate this chapter is a central hub in the manual graph.

### Integration Role
- Serves as canonical documentation layer for libc users and maintainers on low-level I/O contracts.
- Connects high-level stream behavior to descriptor primitives and explains when crossing layers is safe/unsafe.
- Captures Linux/glibc extensions (`openat2`, `close_range`, `memfd_create`, OFD locks, `preadv2/pwritev2`, etc.) alongside portable POSIX APIs.

### Risks and Gotchas
- Mixing streams and descriptors can corrupt logical position/buffer state unless streams are “cleaned” (`fflush`, repositioning rules).
- Many operations are cancellation points; manual repeatedly warns about resource leaks without cleanup handlers.
- Partial I/O is normal (`read/write/readv/writev`); caller must loop.
- `EINTR`/`EAGAIN` handling is subtle and repeatedly required.
- Portability traps: Linux-only flags/syscalls, possible `ENOSYS`, `FD_SETSIZE` limits with `select`, `O_PATH`/`O_TMPFILE` behavior differences.
- Concurrency semantics: shared file offsets across dup/fork links; historical write-offset race notes; append semantics and `pwrite` + `O_APPEND` Linux quirk.
- Locking complexity: process-associated locks vs open-file-description locks have different lifetime/conflict behavior.

### Study Notes
- Best read path: `Opening/Closing` → `I/O Primitives` → `File Position` → `Streams vs Descriptors` → `Flags/fcntl` → `Locks` → `mmap/select` → `AIO`.
- Track three axes while studying: portability (POSIX vs GNU/Linux), offset width model (`off_t` vs `off64_t`), and synchronization model (blocking, nonblocking, async).
- Treat this as behavioral contract documentation; pair with syscall manpages/kernel docs when implementing Linux-specific paths.

