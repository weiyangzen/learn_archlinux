# Research: sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-035106-0c054a5d4fc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

### Purpose
Linux-only FD utility helpers for `go-pathrs` internals. The file wraps low-level descriptor operations (`fcntl`, `SyscallConn.Control`, `/proc/self/fd` name resolution) into safer/ergonomic helpers around `*os.File`.

### Important symbols / configuration
- `//go:build linux`: compiled only on Linux.
- `DupFd(fd uintptr, name string) (*os.File, error)`:
  - Uses `unix.FcntlInt(..., F_DUPFD_CLOEXEC, 0)` to duplicate FD with close-on-exec.
  - Returns `os.NewFile` wrapping duplicated FD.
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error)) (T, error)`:
  - Generic wrapper over `file.SyscallConn().Control(...)`.
  - Provides controlled access to raw FD and propagates both outer syscall-conn errors and callback errors.
- `DupFile(file *os.File) (*os.File, error)`:
  - Convenience wrapper: duplicate from `*os.File` by delegating through `WithFileFd` and `DupFd`.
- `MkFile(fd uintptr) (*os.File, error)`:
  - Resolves FD’s real kernel-reported path via `/proc` helper (`ProcReadlinkat`).
  - On lookup failure, explicitly closes FD to avoid leaks.
  - Returns `os.NewFile(fd, resolvedName)` (name is informational, not a trust boundary).

### Dependencies
- Stdlib: `fmt`, `os`.
- `golang.org/x/sys/unix`: `FcntlInt`, `F_DUPFD_CLOEXEC`, `Close`.
- Internal package: `cyphar.com/go-pathrs/internal/libpathrs`:
  - `ProcReadlinkat`, `ProcDefaultRootFd`, `ProcThreadSelf`.

### Integration role
Bridges raw Linux FD operations into reusable primitives likely used by path-resolution code that must:
- duplicate descriptors safely across exec boundaries,
- run operations requiring stable raw FD access,
- construct `*os.File` handles with meaningful names from `/proc` metadata.

### Risks / edge cases
- `MkFile` name is derived from `/proc/.../fd`; comment already warns it may look path-like but should not be treated as a “safe” validated path.
- `WithFileFd` returns zero-value `T` on outer errors; callers must check error before using value.
- Correctness depends on Linux `/proc` availability/behavior and internal `libpathrs` proc helpers.
- FD lifecycle ownership is subtle: `MkFile` consumes FD and may close on error path; callers must not double-close.

### Study notes
- `F_DUPFD_CLOEXEC` choice is security-relevant (prevents FD leakage into exec’d processes).
- `WithFileFd` demonstrates idiomatic Go raw-FD access pattern using `SyscallConn().Control`.
- The TODO in `MkFile` indicates unresolved UX/safety signaling around `File.Name()` trust semantics.

