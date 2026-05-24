# Research: sources/virtualization-containers/containerd/core/runtime/v2/logging/logging_windows.go

Source group: `group-028410-f4f8676012ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/runtime/v2/logging/logging.go`

- **Purpose:** Defines the minimal cross-platform API surface for containerd v2 logging helpers: runtime log stream inputs plus the logger callback contract.
- **Important symbols/configuration:**
  - `Config`: carries `ID`, `Namespace`, and `Stdout`/`Stderr` as `io.Reader`.
  - `LoggerFunc`: `func(ctx context.Context, cfg *Config, ready func() error) error`; logger implementations must call `ready()` after setup so container start can proceed.
- **Dependencies:** only Go stdlib (`context`, `io`).
- **Integration role:** Shared type layer consumed by OS-specific `Run` implementations; enables external/custom logging binaries to plug into containerd shim flow.
- **Risks/edge cases:**
  - `Config` uses generic `io.Reader`; implementations must handle stream lifecycle/errors correctly.
  - `ready()` is contract-critical; forgetting or delaying it can block container startup.
- **Study notes:** This file is intentionally small and stable; behavior is mostly defined by the `Run` wrappers and by shim expectations around `ready()`.

---

## `sources/virtualization-containers/containerd/core/runtime/v2/logging/logging_unix.go`

- **Purpose:** Unix entrypoint for running a logging driver process with shim-provided FDs/env and signal-driven cancellation.
- **Important symbols/configuration:**
  - Build tag: `//go:build !windows`.
  - `Run(fn LoggerFunc)`:
    - Reads `CONTAINER_ID`, `CONTAINER_NAMESPACE`.
    - Binds log streams from fixed FDs: `3` (`Stdout`), `4` (`Stderr`), and wait pipe FD `5`.
    - `ready()` writes one byte to wait pipe then closes it.
    - Listens for `SIGTERM`, cancels context, and exits with `0/1` based on `fn` result.
- **Dependencies:** stdlib (`context`, `os`, `os/signal`, `fmt`) + `golang.org/x/sys/unix` for `SIGTERM`.
- **Integration role:** Process bootstrap glue between containerd shim and custom logger on Unix; enforces readiness handshake semantics before container start.
- **Risks/edge cases:**
  - Assumes FD layout (3/4/5) is correct; broken launcher contract causes nil/invalid stream behavior.
  - `signal.Notify` is not stopped explicitly (acceptable since process exits, but relevant if reused).
  - If `ready()` write fails, shim may treat logger as failed and block startup.
- **Study notes:** Key protocol detail is “write a byte then close” on wait pipe to disambiguate “ready called” vs crash.

---

## `sources/virtualization-containers/containerd/core/runtime/v2/logging/logging_windows.go`

- **Purpose:** Windows counterpart of logger bootstrap, using named pipes instead of inherited Unix FDs.
- **Important symbols/configuration:**
  - `Run(fn LoggerFunc)` wraps `runInternal` and maps error to process exit code.
  - `runInternal`:
    - Requires env `CONTAINER_STDOUT` and `CONTAINER_STDERR` (validated with `LookupEnv`).
    - Uses `CONTAINER_WAIT` via `GetEnv` then dials all three pipes with `winio.DialPipeContext`.
    - Builds `Config` with pipe `net.Conn` streams.
    - Handles `os.Interrupt` + `syscall.SIGTERM`; cancels context on signal.
    - Same readiness handshake: write one byte to wait pipe, then close.
- **Dependencies:** stdlib networking/signal packages + `github.com/Microsoft/go-winio` for Windows named pipes.
- **Integration role:** Adapts the same `LoggerFunc` contract to Windows IPC mechanics; keeps readiness and cancellation semantics aligned with Unix path.
- **Risks/edge cases:**
  - `CONTAINER_WAIT` is not presence-validated before dialing (empty value leads to dial failure path).
  - Pipe dial failures are startup-fatal; no retry/backoff.
  - Signal set differs from Unix and may affect shutdown behavior across environments.
- **Study notes:** Good place to compare parity with Unix implementation; only transport/bootstrap differs, while `LoggerFunc` lifecycle contract is intentionally identical.

