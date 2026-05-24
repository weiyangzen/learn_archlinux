# Research: sources/virtualization-containers/podman/pkg/parallel/parallel.go

Source group: `group-034763-c6582df6d57c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/parallel/parallel.go`

### Purpose
Implements a small package-level concurrency gate for running queued jobs (`func() error`) with a configurable max parallelism. It exposes:
- `SetMaxThreads(...)` to initialize/update concurrency limit.
- `Enqueue(...)` to schedule a job and asynchronously return its eventual error via channel.

### Important Symbols / Configuration
- `jobControl *semaphore.Weighted`: global semaphore enforcing concurrent job count.
- `jobControlLock sync.RWMutex`: protects `jobControl` replacement vs active use.
- `SetMaxThreads(threads uint) error`:
  - Rejects `0`.
  - Replaces global semaphore with new capacity.
  - Logs configured thread count.
- `Enqueue(ctx, fn) <-chan error`:
  - Spawns a goroutine per enqueue.
  - Takes `RLock` for full enqueue execution path.
  - `Acquire(ctx, 1)` before running `fn`.
  - `Release(1)` after `fn`.
  - Sends either acquire error or function error, then closes channel.

### Dependencies
- Standard lib: `context`, `errors`, `fmt`, `sync`.
- External:
  - `golang.org/x/sync/semaphore` for weighted semaphore.
  - `github.com/sirupsen/logrus` for info logging.

### Integration Role
Acts as a shared throttling utility likely used across Podman operations that can fan out work (image/container tasks, I/O-bound steps, etc.) while limiting goroutine/job execution concurrency centrally.

### Risks / Edge Cases
- **Initialization hazard:** `Enqueue` assumes `jobControl` is non-nil; calling before `SetMaxThreads` can panic (`nil` dereference on `Acquire`).
- **Lock scope:** `RLock` is held across blocking `Acquire` and full `fn` execution. This prevents `SetMaxThreads` from acquiring write lock while any job is waiting/running, so reconfiguration can block for long periods.
- **Goroutine fan-out:** each enqueue creates a goroutine immediately; semaphore limits execution, not goroutine count.
- **Panic safety:** if `fn` panics, `Release(1)` is skipped (no `defer`), potentially leaking semaphore permits and deadlocking future work.
- **Context behavior:** canceled context during acquire returns wrapped error as intended; cancellation after acquire does not auto-stop `fn` (cooperative cancellation must be inside `fn`).

### Study Notes
- Pattern is “async queue by semaphore + per-job result channel,” minimal but global-state-heavy.
- Reconfiguration strategy favors safety of semaphore swap over dynamic live resizing.
- Useful follow-up: inspect call sites to verify `SetMaxThreads` ordering guarantees and panic handling expectations.

