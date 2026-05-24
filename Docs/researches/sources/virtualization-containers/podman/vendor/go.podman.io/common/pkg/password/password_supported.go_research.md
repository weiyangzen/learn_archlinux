# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/password/password_supported.go

Source group: `group-035634-3c3e116eaf9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/password/password_supported.go`

### Purpose
Linux/macOS/*BSD implementation of `password.Read(fd int)` for secure terminal password input (no echo), with explicit interrupt handling to avoid leaving terminal in broken no-echo mode.

### Important symbols / configuration
- Build tag: `//go:build linux || darwin || freebsd || netbsd`
- `ErrInterrupt`: sentinel error (`"interrupted"`) returned on `SIGINT`/`SIGTERM`.
- `Read(fd int) ([]byte, error)`:
  - Captures terminal state via `terminal.GetState(fd)`.
  - Registers signal handlers (`signal.Notify`) for `SIGINT`, `SIGTERM`.
  - Runs two goroutines:
    - Interrupt goroutine restores terminal and sends `ErrInterrupt`.
    - Password goroutine calls `terminal.ReadPassword(fd)` and returns result.
  - First message on `errorChannel` wins.

### Dependencies
- Stdlib: `errors`, `os`, `os/signal`, `syscall`
- External: `golang.org/x/term` (`GetState`, `ReadPassword`, `Restore`)

### Integration role
- Shared vendored utility in Podman’s common package for CLI credential entry.
- Provides platform-safe UX around terminal state restoration under user cancellation/signals.

### Risks / edge cases
- Race/duplicate sends: both goroutines can write to `errorChannel` (buffer size 1), potentially leaving one goroutine blocked after `Read` returns.
- Non-deterministic outcome when interrupt and password completion happen close together.
- Only handles `SIGINT`/`SIGTERM`; other termination paths are outside this protection.
- Requires valid terminal FD; non-TTY FDs fail early at `GetState`.

### Study notes
- This file exists specifically to work around known Go terminal-state issues on interrupts (referenced in comment).
- Key design intent: prioritize terminal restoration correctness over minimal goroutine complexity.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/password/password_windows.go`

### Purpose
Windows-specific implementation of `password.Read(fd int)` for hidden password input with straightforward state save/restore.

### Important symbols / configuration
- Build tag: `//go:build windows`
- `Read(fd int) ([]byte, error)`:
  - `terminal.GetState(fd)` before read.
  - `terminal.ReadPassword(fd)` to capture input without echo.
  - `terminal.Restore(fd, oldState)` after read (best-effort).

### Dependencies
- External: `golang.org/x/term`
- No signal handling imports (unlike Unix-like implementation).

### Integration role
- Complements `password_supported.go` as OS-specific branch behind the same package API.
- Keeps call sites platform-agnostic by exposing identical `Read` signature.

### Risks / edge cases
- No interrupt-signal restoration path in this file; behavior under abrupt termination relies on platform/runtime behavior.
- Same FD/TTY validity requirement as other implementation.

### Study notes
- Simpler than Unix-like version because it omits concurrent signal monitoring and custom interrupt error propagation.
- Demonstrates build-tag split for consistent cross-platform API with divergent reliability handling.

