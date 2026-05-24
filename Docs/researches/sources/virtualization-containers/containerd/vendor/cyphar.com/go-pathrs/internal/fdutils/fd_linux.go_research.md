# Research: sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-028632-4d0dac11e0b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

**Purpose**
- Linux-only FD helper layer for safe/ergonomic descriptor handling in `go-pathrs`.
- Wraps low-level `fcntl`/`SyscallConn` usage and normalizes `*os.File` creation behavior.

**Important symbols / behavior**
- `DupFd(fd uintptr, name string)`: duplicates an fd via `F_DUPFD_CLOEXEC` (close-on-exec set atomically).
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error))`: generic wrapper around `file.SyscallConn().Control(...)` to run fd-level logic safely.
- `DupFile(file *os.File)`: duplicates a file by reusing `WithFileFd` + `DupFd`.
- `MkFile(fd uintptr)`: creates `*os.File` from raw fd, but resolves display name from `/proc/thread-self/fd/<n>` via `libpathrs.ProcReadlinkat`; closes fd on lookup failure.

**Dependencies**
- `golang.org/x/sys/unix`: `FcntlInt`, `F_DUPFD_CLOEXEC`, `Close`.
- `cyphar.com/go-pathrs/internal/libpathrs`: procfs-root constants + `ProcReadlinkat`.
- `os`, `fmt` from stdlib.

**Integration role**
- Shared utility for internal code paths that must manipulate descriptors without leaking exec-inheritable fds.
- Supports pathrs’ “safe path resolution” stack by providing controlled fd duplication and better fd naming for diagnostics/debugging.

**Risks / caveats**
- `MkFile` name comes from procfs symlink text; it is informational, not a trusted/safe path (explicit TODO notes this risk).
- `WithFileFd` returns zero-value `T` on outer errors; callers must check returned error consistently.
- `MkFile` assumes procfs/thread-self availability and closes fd on metadata lookup failure, which changes ownership/lifetime expectations.

**Study notes**
- `F_DUPFD_CLOEXEC` is preferred over `dup` + `fcntl(FD_CLOEXEC)` due to race-free CLOEXEC semantics.
- `SyscallConn().Control` is the sanctioned Go runtime path for fd access on `*os.File`.
- This file is Linux-gated (`//go:build linux`); portability is intentionally delegated to other platform files.

