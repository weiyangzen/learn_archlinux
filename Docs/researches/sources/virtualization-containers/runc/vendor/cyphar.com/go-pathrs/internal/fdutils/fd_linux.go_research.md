# Research: sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-037070-a2e0d94efa70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

### Purpose
Linux-only FD utility helpers for `go-pathrs` internals:
- safely duplicate file descriptors/files with `CLOEXEC`
- run typed callbacks against the raw fd behind `*os.File`
- construct `*os.File` with a more meaningful name resolved from `/proc/thread-self/fd/*`

### Important symbols / configuration
- Build tag: `//go:build linux` (Linux-specific implementation).
- `DupFd(fd uintptr, name string) (*os.File, error)`
  - Uses `fcntl(F_DUPFD_CLOEXEC)` via `unix.FcntlInt`.
  - Ensures duplicated fd is close-on-exec.
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error)) (T, error)`
  - Generic wrapper over `file.SyscallConn().Control(...)`.
  - Centralizes safe extraction/use of raw fd.
- `DupFile(file *os.File) (*os.File, error)`
  - Convenience wrapper: duplicate from `*os.File` by calling `DupFd`.
- `MkFile(fd uintptr) (*os.File, error)`
  - Resolves fd target path via `libpathrs.ProcReadlinkat(...)`.
  - Creates `os.NewFile(fd, resolvedName)`.
  - On readlink failure: closes fd to avoid leaks.

### Dependencies
- Stdlib: `fmt`, `os`
- External: `golang.org/x/sys/unix` for low-level syscalls/constants.
- Internal: `cyphar.com/go-pathrs/internal/libpathrs` for procfs-safe path resolution (`ProcReadlinkat`, `ProcDefaultRootFd`, `ProcThreadSelf`).

### Integration role
This file is a foundational low-level adapter used by higher path-resolution logic:
- provides consistent fd lifecycle/dup semantics (`CLOEXEC` by default),
- reduces repeated raw-fd boilerplate via `WithFileFd`,
- improves debuggability/traceability by assigning `os.File` names based on actual fd target.

### Risks / caveats
- `MkFile` name is informational, not a security boundary (explicit TODO warns about possible misuse as “safe path”).
- `WithFileFd` returns zero value of `T` on outer syscall-conn errors; callers must rely on returned `error`.
- Assumes Linux procfs/thread-self behavior through `libpathrs`; portability is intentionally limited.
- fd ownership transfer in `MkFile`: on failure it force-closes input fd, which callers must account for.

### Study notes
- Compare with non-Linux variants (if present) to see API compatibility strategy.
- Trace all call sites of `MkFile` to confirm ownership expectations and error-path handling.
- Verify callers never interpret `os.File.Name()` from `MkFile` as a trusted/sanitized path.

