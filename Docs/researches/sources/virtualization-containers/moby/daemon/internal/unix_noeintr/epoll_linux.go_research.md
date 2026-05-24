# Research: sources/virtualization-containers/moby/daemon/internal/unix_noeintr/epoll_linux.go

Source group: `group-032500-188785f51713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/unix_noeintr/epoll_linux.go`

### Purpose
Linux-specific wrappers around epoll syscalls that transparently retry when interrupted by signals (`EINTR`), so callers get stable behavior without repeating retry loops.

### Important symbols / configuration
- `EpollCreate() (int, error)`
  - Calls `unix.EpollCreate1(unix.EPOLL_CLOEXEC)`.
  - Uses `EPOLL_CLOEXEC` to set close-on-exec on the epoll fd.
- `EpollCtl(epFd, op, fd int, event *unix.EpollEvent) error`
  - Wraps `unix.EpollCtl` with EINTR retry.
- `EpollWait(epFd int, events []unix.EpollEvent, msec int) (int, error)`
  - Wraps `unix.EpollWait` with EINTR retry.

### Dependencies
- Standard library: `errors` for `errors.Is`.
- External: `golang.org/x/sys/unix` for epoll APIs, constants, and `EINTR`.

### Integration role
This file centralizes robust epoll syscall handling for daemon internals on Linux, reducing duplicated EINTR handling and making event-loop code cleaner and less error-prone.

### Risks / caveats
- Infinite retry loops are possible if a process is continuously interrupted by signals.
- Only `EINTR` is retried; all other errors propagate directly.
- Linux-only behavior by API choice (`epoll`).

### Study notes
- Pattern is a tight `for { syscall; if EINTR continue; return }`.
- `EPOLL_CLOEXEC` is a deliberate fd lifecycle hardening choice (avoids fd leaks across exec).


## FILE: `sources/virtualization-containers/moby/daemon/internal/unix_noeintr/fs_unix.go`

### Purpose
General Unix syscall wrappers (non-Darwin, non-Windows) that retry on `EINTR` for common filesystem/mount operations.

### Important symbols / configuration
- Build constraint: `//go:build !darwin && !windows`.
- Package note: TODO suggests possible future move (e.g., shared utility package) and auto-generation.
- Core helper:
  - `Retry(f func() error)` loops until error is not `EINTR`.
- Wrapped operations:
  - `Mount`, `Unmount`
  - `Open`, `Close`, `Openat`, `Openat2`
  - `Fstat`, `Fstatat`
- Wrappers capture return values in outer variables and mutate them inside `Retry` closure.

### Dependencies
- Standard library: `errors`.
- External: `golang.org/x/sys/unix` syscall layer and `EINTR`.

### Integration role
Provides a uniform EINTR-resilient syscall surface for daemon code dealing with mounts and file descriptors, preventing scattered per-call retry logic and consistency bugs.

### Risks / caveats
- `Retry` has no backoff/limit; repeated signals can cause unbounded loop time.
- Correctness depends on operation idempotency expectations under interrupted syscalls.
- Scope is partial: only listed syscalls are wrapped; callers using raw `unix.*` must handle EINTR themselves.

### Study notes
- This file is an internal reliability shim, not an abstraction that changes syscall semantics beyond EINTR retry.
- Useful for auditing: search callers to ensure they use `unix_noeintr` wrappers where signal interruption is expected.

