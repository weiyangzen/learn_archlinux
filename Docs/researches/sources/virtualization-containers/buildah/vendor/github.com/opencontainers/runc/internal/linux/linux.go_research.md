# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/linux/linux.go

Source group: `group-027793-01bb8793d15b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/linux/doc.go`
- **Purpose:** Declares the `linux` internal package intent: thin Linux syscall wrappers with automatic `EINTR` retry behavior.
- **Important symbols/config:** Package-level doc only; no runtime symbols.
- **Dependencies:** None in this file.
- **Integration role:** Serves as the contract for the sibling files (`eintr.go`, `linux.go`), signaling reliability-focused wrappers for call sites inside `runc`.
- **Risks:** Documentation is minimal; behavior details (which calls retry, which don’t) must be learned from implementation.
- **Study notes:** Treat this as the package design statement: “minimal wrappers + EINTR handling,” not a comprehensive API spec.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/linux/eintr.go`
- **Purpose:** Centralizes retry logic for interrupted syscalls.
- **Important symbols/config:**
  - `retryOnEINTR(fn func() error) error`
  - `retryOnEINTR2[T any](fn func() (T, error)) (T, error)` (generic two-return variant)
  - Uses `errors.Is(err, unix.EINTR)` for robust errno matching.
- **Dependencies:** Go `errors`; `golang.org/x/sys/unix` for `EINTR`.
- **Integration role:** Foundational helper used by higher-level wrappers in `linux.go` to make syscall-facing code less repetitive and more interruption-safe.
- **Risks:**
  - Unbounded retry loop if a call keeps returning `EINTR` indefinitely.
  - No backoff/timeout/cancellation path; assumes eventual non-`EINTR` outcome.
- **Study notes:** This pattern is intentionally tiny and reusable; key detail is `errors.Is` rather than direct equality.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/linux/linux.go`
- **Purpose:** Exposes wrapped Linux operations with consistent error shaping and `EINTR` retry where needed.
- **Important symbols/config:**
  - Wrappers: `Dup3`, `Exec`, `Getwd`, `Open`, `Openat`, `Recvfrom`, `Sendmsg`, `SetMempolicy`, `Readlinkat`.
  - Special low-level paths:
    - `SchedSetaffinity(pid, buf []byte)` uses raw `unix.Syscall` to bypass `unix.CPUSet` size limits.
    - `GetPtyPeer(ptyFd, unsafePeerPath, flags)` issues `ioctl(TIOCGPTPEER)` and force-adds `O_NOCTTY|O_CLOEXEC`.
  - Error normalization via `os.NewSyscallError`, `os.PathError`.
- **Dependencies:** `os`, `unsafe`, `golang.org/x/sys/unix`, and retry helpers from `eintr.go`.
- **Integration role:** Acts as a reliability/safety boundary for `runc` internals: retries interruptible calls, standardizes errors, and handles Linux-specific gaps not covered cleanly by `x/sys/unix`.
- **Risks:**
  - `SchedSetaffinity` dereferences `buf[0]`; empty `buf` would panic.
  - `GetPtyPeer` does not use retry helper; potential `EINTR` handling inconsistency.
  - `Readlinkat` doubles buffer until non-full read; could grow large on pathological inputs.
  - `unsafe` syscall argument passing requires careful invariants.
- **Study notes:** Focus on two design themes: uniform retry/error behavior, and explicit escape hatches where standard wrappers are insufficient (`sched_setaffinity`, `TIOCGPTPEER`).

