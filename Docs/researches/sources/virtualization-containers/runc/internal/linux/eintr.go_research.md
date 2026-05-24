# Research: sources/virtualization-containers/runc/internal/linux/eintr.go

Source group: `group-037026-ab98727585a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/internal/linux/doc.go`
- **Purpose**: Package-level declaration for `internal/linux`; states this package provides minimal Linux syscall wrappers with automatic `EINTR` retry behavior.
- **Important symbols/configuration**: Defines package intent only (`package linux`), no runtime logic.
- **Dependencies**: None in this file.
- **Integration role**: Documentation anchor for internal consumers in `runc` that need syscall wrappers with consistent retry/error semantics.
- **Risks**: Very low; mismatch risk only if docs drift from implementation.
- **Study notes**: Treat as design contract: wrappers should stay minimal and focus on Linux-specific syscall ergonomics and signal interruption handling.

### `sources/virtualization-containers/runc/internal/linux/eintr.go`
- **Purpose**: Centralized retry helpers that loop on `EINTR` for syscall-like functions.
- **Important symbols/configuration**:
  - `retryOnEINTR(fn func() error) error`
  - `retryOnEINTR2[T any](fn func() (T, error)) (T, error)` (generic variant for one return value + error)
  - Uses `errors.Is(err, unix.EINTR)` to detect interruption robustly through wrapped errors.
- **Dependencies**:
  - Standard `errors`
  - `golang.org/x/sys/unix` (`unix.EINTR`)
- **Integration role**: Foundational utility used by higher-level wrappers in `linux.go` to normalize interruption behavior across syscalls.
- **Risks**:
  - Infinite loop risk if a call continually returns `EINTR` (expected low in normal kernel behavior, but structurally unbounded).
  - Correctness depends on downstream functions returning `EINTR` in a way compatible with `errors.Is`.
- **Study notes**: Generic helper (`retryOnEINTR2`) reduces boilerplate and avoids duplicated retry loops in wrappers.

### `sources/virtualization-containers/runc/internal/linux/linux.go`
- **Purpose**: Concrete syscall wrappers adding `EINTR` retry, Go-style error shaping (`os.NewSyscallError`, `os.PathError`), and a few Linux-specific gaps not fully covered by `x/sys/unix`.
- **Important symbols/configuration**:
  - File/exec/open wrappers: `Dup3`, `Exec`, `Getwd`, `Open`, `Openat`, `Readlinkat`
  - Socket wrappers: `Recvfrom`, `Sendmsg`
  - NUMA/CPU affinity wrappers: `SchedSetaffinity`, `SetMempolicy`
  - PTY ioctl wrapper: `GetPtyPeer`
  - `GetPtyPeer` force-adds `O_NOCTTY | O_CLOEXEC` for safety.
  - `Readlinkat` starts with 4096-byte buffer and doubles on exact-fill to avoid truncation.
  - `SchedSetaffinity` uses raw `unix.Syscall(SYS_SCHED_SETAFFINITY, ...)` with caller-provided byte buffer size to bypass `unix.CPUSet` size limitations.
- **Dependencies**:
  - Standard: `os`, `unsafe`
  - External: `golang.org/x/sys/unix`
  - Internal: `retryOnEINTR`, `retryOnEINTR2`
- **Integration role**:
  - Internal abstraction layer for runc’s Linux interactions requiring resilient signal handling and consistent error context.
  - Bridges missing/insufficiently flexible APIs in `x/sys/unix` (`TIOCGPTPEER`, flexible affinity buffer sizing).
- **Risks**:
  - `SchedSetaffinity`: uses `&buf[0]`; empty `buf` would panic.
  - `GetPtyPeer`: no EINTR retry around raw ioctl syscall.
  - `Readlinkat`: unbounded buffer growth if pathological behavior returns exact size repeatedly.
  - Raw `unsafe` + syscall usage increases maintenance and portability hazards.
- **Study notes**:
  - Error wrapping is intentionally syscall/path specific, improving diagnostics for callers.
  - Safety flags in PTY path suggest prior concern about controlling-terminal acquisition and fd leaks.
  - This package should be read as a narrow compatibility/safety shim rather than a broad syscall abstraction.

