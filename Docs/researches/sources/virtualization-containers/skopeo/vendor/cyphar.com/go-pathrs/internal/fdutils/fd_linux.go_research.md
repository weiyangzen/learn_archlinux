# Research: sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-037230-0b5c4e73645a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

**Purpose**
- Linux-specific FD utility helpers for `go-pathrs` internals.
- Provides safe/ergonomic wrappers for duplicating descriptors and bridging `*os.File` to raw FD operations.
- Improves `os.NewFile` naming by resolving a real FD target path from `/proc`.

**Important symbols / behavior**
- `DupFd(fd uintptr, name string) (*os.File, error)`
  - Duplicates `fd` via `fcntl(F_DUPFD_CLOEXEC)`.
  - Ensures close-on-exec on the duplicated descriptor.
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error)) (T, error)`
  - Generic wrapper over `file.SyscallConn().Control(...)`.
  - Encapsulates raw FD access pattern and returns typed result.
- `DupFile(file *os.File) (*os.File, error)`
  - Convenience wrapper: obtains file FD then calls `DupFd`, preserving `file.Name()`.
- `MkFile(fd uintptr) (*os.File, error)`
  - Resolves `/proc/thread-self/fd/<n>` target using `libpathrs.ProcReadlinkat`.
  - Builds `*os.File` with resolved name instead of caller-supplied label.
  - On lookup failure, explicitly closes `fd` to avoid leaks.

**Dependencies**
- Standard: `fmt`, `os`.
- Syscalls: `golang.org/x/sys/unix` (`FcntlInt`, `F_DUPFD_CLOEXEC`, `Close`).
- Internal: `cyphar.com/go-pathrs/internal/libpathrs` (`ProcReadlinkat`, proc root/thread constants).

**Integration role**
- Foundational helper layer likely reused across path-resolution code that needs:
  - FD duplication with proper exec-safety.
  - Controlled raw-FD syscall access from Go `*os.File`.
  - Better diagnostic names for FD-backed `*os.File` objects.

**Risks / caveats**
- `MkFile` name comes from `/proc` symlink target; not a trust/safety boundary (noted by TODO).
- `WithFileFd` callback executes inside `SyscallConn.Control`; callback should stay minimal and non-blocking.
- `MkFile` takes ownership semantics implicitly on error path (it closes `fd`), so callers must not reuse that FD after failure.
- Linux-only build tag; non-Linux platforms need alternate implementations.

**Study notes**
- This file emphasizes FD lifecycle hygiene (`CLOEXEC`, close-on-error).
- Generic `WithFileFd[T]` is a useful internal pattern for reducing repeated `SyscallConn` boilerplate with typed returns.
- `libpathrs` proc helpers are central to how pathrs maps kernel FD state into user-visible metadata.

