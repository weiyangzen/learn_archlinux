# Research: sources/virtualization-containers/podman/pkg/domain/infra/abi/terminal/terminal_common.go

Source group: `group-034709-f78b41c60dd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/domain/infra/abi/terminal/sigproxy_commn.go`

**Purpose**
- Implements signal proxying from Podman client process to a running container during attach/start flows.
- Ensures terminal/OS signals (caught in client) are forwarded to container process via `ctr.Kill(...)`.

**Important Symbols / Configuration**
- `ProxySignals(ctr *libpod.Container)`: main entrypoint.
- Build tags: `(linux || freebsd) && !remote` (local non-remote clients only).
- `shutdown.Stop()`: stops default SIGINT/SIGTERM shutdown handling so signals are redirected to container.
- `signal.CatchAll(sigBuffer)` with `signal.SignalBufferSize`: subscribes to broad signal set.
- Error handling special-cases:
  - `define.ErrCtrStateInvalid`
  - `define.ErrNoSuchCtr`
  - `define.ErrCtrRemoved`

**Dependencies**
- Internal: `libpod.Container`, `define` errors, `shutdown`, `pkg/signal`.
- Stdlib: `os`, `syscall`, `errors`.
- Logging: `logrus`.

**Integration Role**
- Called before/around attach operations (`StartAttachCtr` in sibling file) when `sigProxy` is enabled.
- Bridges host signal lifecycle with container runtime lifecycle to preserve expected CLI behavior.

**Risks / Edge Cases**
- Type assertion `s.(syscall.Signal)` assumes `CatchAll` always emits that type; panic risk if violated.
- On forwarding failure, code re-sends the signal to self (`syscall.Kill(getpid, sig)`), intentionally terminating proxy path; behavior is deliberate but abrupt.
- Goroutine lifecycle depends on signal channel closure via `signal.StopCatch`.

**Study Notes**
- Key design: if container is gone, stop proxying and replay signal locally so signal semantics are not lost.
- This is critical for Ctrl-C/Ctrl-\ behavior consistency during interactive sessions.

---

### `sources/virtualization-containers/podman/pkg/domain/infra/abi/terminal/terminal.go`

**Purpose**
- Provides terminal-mode and resize handling utilities for interactive attach/exec.
- Manages raw TTY transitions and log formatting compatibility while terminal is raw.

**Important Symbols / Configuration**
- `RawTtyFormatter`: custom logrus formatter appending `\r` after formatted output.
- `getResize() *resize.TerminalSize`: reads current stdin terminal size.
- `resizeTty(ctx, resizeChan)`: listens for `SIGWINCH`, emits resize events, and sends initial size immediately.
- `handleTerminalAttach(...)`: orchestrates resize goroutine, saves terminal state, sets raw terminal.
- `restoreTerminal(state)`: restores terminal and resets formatter to `logrus.TextFormatter`.
- Build tags: `!remote && (linux || freebsd)`.

**Dependencies**
- `github.com/moby/term` for save/restore/raw mode/winsize.
- `go.podman.io/common/pkg/resize` for resize payload type.
- `os/signal` + Podman `pkg/signal` alias (`lsignal.SIGWINCH`).
- `context`, `os`, `fmt`, `logrus`.

**Integration Role**
- Shared utility layer used by attach/exec entrypoints (`terminal_common.go`) to safely enter interactive mode.
- Provides resize channel semantics consumed by container attach/exec calls.

**Risks / Edge Cases**
- If `term.SetRawTerminal` fails after formatter change, cleanup responsibility is on caller path; partial state transitions possible.
- `signal.Notify` subscription is not explicitly stopped; relies on goroutine/context lifecycle.
- `getResize` failure degrades gracefully (nil event), but may skip initial resize until next signal.

**Study Notes**
- Resize loop is carefully structured to avoid busy-wait and to send initial dimensions without waiting for user resize.
- Log formatter swap avoids raw-mode display artifacts.

---

### `sources/virtualization-containers/podman/pkg/domain/infra/abi/terminal/terminal_common.go`

**Purpose**
- High-level attach/exec helpers that combine stream wiring, TTY setup, resize propagation, and optional signal proxying.

**Important Symbols / Configuration**
- `ExecAttachCtr(...) (int, error)`:
  - Detects terminal via `term.IsTerminal(stdin)`.
  - Enables raw mode + resize only when both host terminal and `execConfig.Terminal` are true.
  - Calls `ctr.Exec(execConfig, streams, resizechan)`.
- `StartAttachCtr(...) error`:
  - Builds `define.AttachStreams` from `stdout/stderr/stdin`.
  - Dynamically toggles `AttachOutput/Error/Input` based on nil streams.
  - Optional `ProxySignals(ctr)` before `ctr.Attach(...)` to avoid startup race.
  - Prints container ID if both `stdout` and `stderr` are nil.
- Build tags: `(linux || freebsd) && !remote`.

**Dependencies**
- Internal: `libpod.Container`, `libpod.ExecConfig`, `define.AttachStreams`, `resize`, sibling terminal helpers.
- External: `golang.org/x/term` for terminal detection.
- Stdlib: `bufio`, `context`, `fmt`, `os`.
- Logging: `logrus`.

**Integration Role**
- Acts as ABI/domain boundary logic for CLI/container runtime interaction.
- Coordinates lower-level terminal utilities with libpod attach/exec APIs.

**Risks / Edge Cases**
- `resize := make(chan resize.TerminalSize)` is always allocated in `StartAttachCtr`; if not terminal, downstream must tolerate no writers.
- Behavior depends on `stdin` vs `os.Stdin`: terminal detection uses process stdin fd, not passed `stdin` handle.
- Deferred restore on interactive paths logs errors but cannot fully recover if terminal state restoration fails.

**Study Notes**
- Ordering comment is important: signal proxy is installed before attach/start to prevent dropped early signals.
- Stream nil-handling enables detached-like workflows while still leveraging attach API path.

