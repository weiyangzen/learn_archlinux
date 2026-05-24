# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/linux/linux.go

Source group: `group-035423-b93ef1340d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/linux/doc.go`

- **Purpose**: Declares the `internal/linux` package intent: thin Linux syscall wrappers with automatic `EINTR` retry behavior.
- **Important symbols/configuration**: Package-level documentation only; no executable symbols.
- **Dependencies**: None in this file.
- **Integration role**: Serves as the package contract for callers inside `runc` internals; signals that wrappers are minimal and Linux-specific.
- **Risks**: Documentation can drift from implementation if wrappers grow beyond “minimal.”
- **Study notes**: Use this as the semantic entrypoint before reading `eintr.go` and `linux.go`.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/linux/eintr.go`

- **Purpose**: Centralizes retry loops for interrupted syscalls (`EINTR`), reducing duplicated error-handling logic.
- **Important symbols/configuration**:
  - `retryOnEINTR(fn func() error) error`
  - `retryOnEINTR2[T any](fn func() (T, error)) (T, error)` (generic two-return helper)
  - Uses `errors.Is(err, unix.EINTR)` for robust wrapped-error checks.
- **Dependencies**:
  - Stdlib: `errors`
  - External: `golang.org/x/sys/unix` (`unix.EINTR`)
- **Integration role**: Foundation utility used by higher-level wrappers in `linux.go` (`Open`, `Exec`, `Dup3`, etc.) to normalize transient interruption behavior.
- **Risks**:
  - Infinite retry if a syscall persistently returns `EINTR` (expected rare, but loop is unbounded).
  - No cancellation/timeout path in helper itself.
- **Study notes**:
  - Generic helper (`retryOnEINTR2`) keeps wrapper code concise and type-safe.
  - `errors.Is` means wrapped `EINTR` values are handled correctly.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/linux/linux.go`

- **Purpose**: Provides Linux syscall wrappers that combine `EINTR` retry semantics with Go-idiomatic error shaping (`os.NewSyscallError`, `os.PathError`).
- **Important symbols/configuration**:
  - Wrappers: `Dup3`, `Exec`, `Getwd`, `Open`, `Openat`, `Recvfrom`, `Sendmsg`, `SetMempolicy`, `Readlinkat`.
  - Special wrappers:
    - `SchedSetaffinity(pid, buf []byte)`: raw `unix.Syscall` to avoid `unix.CPUSet` size limitations.
    - `GetPtyPeer(ptyFd, unsafePeerPath, flags)`: raw `ioctl(TIOCGPTPEER)`; forcibly adds `O_NOCTTY|O_CLOEXEC`.
  - `Readlinkat` dynamically grows buffer from 4096 until non-truncating read.
- **Dependencies**:
  - Stdlib: `os`, `unsafe`
  - External: `golang.org/x/sys/unix`
  - Internal: `retryOnEINTR`, `retryOnEINTR2` from `eintr.go`
- **Integration role**:
  - Acts as an internal syscall boundary for `runc` Linux runtime code.
  - Encapsulates platform quirks and safety flags (TTY/control-terminal and FD leak prevention).
  - Standardizes syscall error types for upstream handling/logging consistency.
- **Risks**:
  - `SchedSetaffinity` dereferences `&buf[0]`; empty `buf` would panic.
  - `Readlinkat` unbounded growth loop if path behavior is pathological.
  - `GetPtyPeer` executes one raw syscall without `EINTR` retry (may be acceptable for `ioctl`, but asymmetry exists).
  - `unsafePeerPath` naming implies trust boundary; caller controls file name metadata on returned `*os.File`.
- **Study notes**:
  - Error wrapping choices are deliberate: path-based ops use `PathError`, others syscall-oriented wrappers.
  - Raw syscall usage appears targeted to fill gaps in `x/sys/unix` APIs or limits rather than broad bypassing.


