# Research: sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-032845-a84c871c6584`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

**Purpose**
- Linux-specific FD helper layer for `go-pathrs`, focused on safe/ergonomic duplication and controlled FD access.
- Wraps low-level syscalls with Go-friendly `*os.File` handling and clearer error surfaces.

**Important symbols / behavior**
- `DupFd(fd uintptr, name string) (*os.File, error)`
  - Uses `fcntl(F_DUPFD_CLOEXEC)` via `unix.FcntlInt`.
  - Guarantees duplicated FD has `CLOEXEC`, reducing descriptor leaks across `exec`.
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error)) (T, error)`
  - Generic wrapper over `file.SyscallConn().Control(...)`.
  - Centralizes safe extraction/use of raw FD while preserving `os.File` ownership model.
- `DupFile(file *os.File) (*os.File, error)`
  - Convenience composition: `WithFileFd` + `DupFd`.
- `MkFile(fd uintptr) (*os.File, error)`
  - Reads canonical-ish FD name from `/proc/thread-self/fd/<n>` through `libpathrs.ProcReadlinkat`.
  - If readlink fails, explicitly closes `fd` to avoid leaks.
  - Returns `os.NewFile(fd, resolvedName)` rather than caller-supplied label.

**Dependencies**
- `golang.org/x/sys/unix`: `FcntlInt`, `Close`, Linux syscall constants.
- `cyphar.com/go-pathrs/internal/libpathrs`: procfs-safe helpers (`ProcReadlinkat`, proc root/thread constants).
- Go stdlib: `os`, `fmt`.

**Integration role in repository**
- Serves as shared FD utility substrate for path-resolution internals in vendored `go-pathrs`.
- Supports higher-level safe path operations that need:
  - FD duplication with strict flags,
  - Temporary raw-FD access,
  - User-visible file naming derived from procfs metadata.

**Risks / edge cases**
- `MkFile` name is informational, not a trust boundary; TODO comment warns about possible misuse as a “safe path”.
- Reliance on procfs (`/proc/thread-self/fd`) means behavior depends on proc availability/permissions.
- `WithFileFd` returns zero value of `T` on syscall-conn/control setup failure; callers must check error strictly.
- FD lifecycle assumptions matter: `MkFile` takes ownership of `fd` on success; closes it on specific failure path.

**Study notes**
- Pattern emphasizes “least surprise” FD hygiene: always `CLOEXEC`, close-on-error, constrained raw-FD exposure.
- Good example of combining Go runtime FD safety (`SyscallConn.Control`) with explicit Unix semantics.
- If auditing callsites, verify they never treat `os.File.Name()` from `MkFile` as authorization-proof path data.

