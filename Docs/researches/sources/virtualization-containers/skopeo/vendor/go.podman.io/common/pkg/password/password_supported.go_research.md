# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/password/password_supported.go

Source group: `group-037466-a16421ff0927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/password/password_supported.go`

- **Purpose**: Linux/macOS/*BSD implementation of `password.Read(fd int)` that reads terminal input without echo and tries to recover terminal state on interrupt signals.
- **Important symbols/configuration**:
  - Build tag: `//go:build linux || darwin || freebsd || netbsd`
  - `ErrInterrupt`: sentinel error (`"interrupted"`) returned when SIGINT/SIGTERM is caught during read.
  - `Read(fd int)`: main API.
  - Uses a local `Buffer` struct to send `{[]byte, error}` through a channel.
- **Dependencies**:
  - `golang.org/x/term`: `GetState`, `ReadPassword`, `Restore`.
  - `os/signal`, `syscall`: signal subscription for `SIGINT`, `SIGTERM`.
- **Integration role**:
  - Provides cross-platform password prompt behavior for non-Windows targets in vendored Podman common code.
  - Works around terminal-state corruption risk referenced in Go issue `#31180`.
- **Risks / edge cases**:
  - Two goroutines can race to send into `errorChannel` (interrupt handler and password read); function returns first result only, leaving other sender potentially blocked after return.
  - Interrupt goroutine loops on channel; if multiple signals arrive before function exits, additional sends may block.
  - `signal.Notify` is process-global behavior; this function temporarily participates in global signal handling.
- **Study notes**:
  - Key design intent is “always restore tty mode on interruption.”
  - Error contract differs from plain `ReadPassword`: callers should handle `ErrInterrupt` explicitly.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/password/password_windows.go`

- **Purpose**: Windows-specific implementation of `password.Read(fd int)` using terminal state snapshot/restore around password read.
- **Important symbols/configuration**:
  - Build tag: `//go:build windows`
  - `Read(fd int)`: gets terminal state, calls `ReadPassword`, restores state if available.
- **Dependencies**:
  - `golang.org/x/term`: `GetState`, `ReadPassword`, `Restore`.
- **Integration role**:
  - Platform split counterpart to Unix-like file; keeps API shape identical while using simpler logic (no signal channel handling).
- **Risks / edge cases**:
  - No explicit interrupt signal handling in this file; relies on `ReadPassword`/platform behavior.
  - Returns empty byte slice on `GetState` failure, matching other platform behavior.
- **Study notes**:
  - Behavior symmetry with non-Windows path is mostly API-level; interruption semantics differ (no `ErrInterrupt` path here).

