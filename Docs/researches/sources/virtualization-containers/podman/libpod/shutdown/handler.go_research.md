# Research: sources/virtualization-containers/podman/libpod/shutdown/handler.go

Source group: `group-034658-b72bdaa05d1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/libpod/shutdown/handler.go`

### Purpose
Centralized shutdown orchestration for Podman/libpod: listens for `SIGINT`/`SIGTERM`, runs registered shutdown callbacks in deterministic LIFO order, then terminates process with a configurable exit code.

### Important symbols / configuration
- `Start() error`
  - Initializes `sigChan`/`cancelChan`, enables `signal.Notify`, and spawns shutdown goroutine.
  - On signal: logs, blocks inhibition/readers, locks handler registry, runs handlers, `os.Exit(exitCode)`.
  - Idempotent-ish start check: returns early if `sigChan != nil`.
- `Stop() error`
  - Cancels signal loop via `cancelChan <- true`; returns `ErrNotStarted` if never started.
  - Uses `handlerLock` to serialize with signal path.
- `Register(name, handler)` / `Unregister(name)`
  - Maintains `handlers map[string]func(os.Signal) error` and `handlerOrder []string`.
  - Duplicate names rejected via `ErrHandlerExists`.
  - Invocation order is LIFO (`append([]string{name}, handlerOrder...)`).
- `Inhibit()` / `Uninhibit()`
  - Wrap `shutdownInhibit.RLock/RUnlock` to temporarily prevent shutdown path from progressing.
  - Signal path acquires `shutdownInhibit.Lock()`, so active inhibitors block full shutdown handling.
- `SetExitCode(i int)`
  - Global process exit code used after handlers complete (default `1`).
- Key globals: `stopped`, `sigChan`, `cancelChan`, `handlerLock`, `shutdownInhibit`, `ErrNotStarted`, `exitCode`.

### Dependencies
- Stdlib: `os`, `os/signal`, `syscall`, `sync`, `time`, `errors`.
- External logging: `github.com/sirupsen/logrus` (PID-tagged logger).

### Integration role
- Acts as libpod’s process-lifecycle glue:
  - Subsystems register cleanup hooks (containers, storage, runtime resources, temp artifacts).
  - On termination signals, cleanup runs in reverse registration order, then process exits.
  - Supports temporary critical sections (`Inhibit`) where shutdown should pause.

### Risks / edge cases
- Global mutable state without full lifecycle reset:
  - `Stop()` closes channels but does not reset `sigChan`/`cancelChan`; subsequent `Start()` behavior may be inconsistent.
- `SetExitCode` lacks validation despite comment (“should be positive”); negative/zero values possible.
- Potential deadlock risk if callers mis-pair `Inhibit`/`Uninhibit` (stuck shutdown).
- `Stop()` sends on `cancelChan`; if called after goroutine/channel close race, panic risk is mitigated by `stopped`/lock flow but still sensitive to ordering.
- `handlerLock` held while running handlers in signal path: protects registry consistency but means long handlers block register/unregister and stop sequencing.
- Uses `os.Exit`, so deferred cleanup in other goroutines does not run after handler execution.

### Study notes
- Concurrency model uses two locks with distinct purposes:
  - `handlerLock`: registry and stop/signal serialization.
  - `shutdownInhibit`: external pause gate (read-lock by workers, write-lock by signal path).
- Handler execution order is intentionally stack-like (LIFO), suitable for dependency teardown.
- This file is process-level infrastructure; correctness depends heavily on caller discipline (short handlers, balanced inhibit calls, sane exit code policy).

