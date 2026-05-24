# Research: sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go

Source group: `group-027611-8255a0819362`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/cyphar.com/go-pathrs/internal/fdutils/fd_linux.go`

### Purpose
Linux-specific FD helpers for `go-pathrs` that standardize safe-ish duplication and wrapping of file descriptors into `*os.File`, with close-on-exec behavior and better naming for debug/usability.

### Important symbols / configuration
- `DupFd(fd uintptr, name string) (*os.File, error)`
  - Uses `fcntl(F_DUPFD_CLOEXEC)` to duplicate an FD with `CLOEXEC` set.
- `WithFileFd[T any](file *os.File, fn func(fd uintptr) (T, error)) (T, error)`
  - Generic wrapper around `file.SyscallConn().Control(...)` for safe FD access.
- `DupFile(file *os.File) (*os.File, error)`
  - Convenience wrapper: duplicates an `*os.File` via `DupFd`.
- `MkFile(fd uintptr) (*os.File, error)`
  - Resolves real name from `/proc/thread-self/fd/<n>` (via `libpathrs.ProcReadlinkat`) and returns `os.NewFile(fd, resolvedName)`.
  - On readlink failure, explicitly closes `fd` to avoid leaks.
- Build tag: `//go:build linux` (Linux-only implementation).

### Dependencies
- Stdlib: `fmt`, `os`.
- Syscalls: `golang.org/x/sys/unix` (`FcntlInt`, `F_DUPFD_CLOEXEC`, `Close`).
- Internal package: `cyphar.com/go-pathrs/internal/libpathrs` for procfs-based FD name resolution.

### Integration role
- Low-level utility layer used by path-resolution internals that manipulate raw FDs.
- Bridges raw descriptor operations and Go `*os.File` APIs while preserving descriptor semantics (`CLOEXEC`) and improving file name metadata.

### Risks / edge cases
- `MkFile` name is informational, not a safety guarantee; code comment flags potential user confusion.
- `WithFileFd` returns zero-value `T` on outer syscall-conn errors; callers must always check error.
- FD lifecycle assumptions are critical: `MkFile` takes ownership style behavior on error (closes fd), which callers must expect.
- Procfs dependency in `MkFile` means behavior relies on `/proc` availability and expected thread-self fd layout.

### Study notes
- Good example of wrapping `SyscallConn().Control` ergonomically with generics.
- `F_DUPFD_CLOEXEC` choice is deliberate for subprocess safety.
- The TODO in `MkFile` hints at a future API/UX hardening area: explicit non-path-safe naming convention.

