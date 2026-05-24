# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sync/semaphore/semaphore.go

Source group: `group-035841-fd475fa30fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sync/semaphore/semaphore.go`

### Purpose
Implements a **weighted semaphore** for goroutines (`golang.org/x/sync/semaphore`), allowing callers to acquire/release variable “token” counts to bound concurrent access to shared resources.

### Important symbols / behavior
- `type Weighted`
  - Fields: `size` (capacity), `cur` (currently held tokens), `mu` (`sync.Mutex`), `waiters` (`list.List` FIFO queue).
- `NewWeighted(n int64) *Weighted`
  - Initializes semaphore capacity.
- `Acquire(ctx context.Context, n int64) error`
  - Blocking acquire with cancellation.
  - Fast path: grant immediately if enough tokens and no queued waiters.
  - Queued path: enqueues waiter (`waiter{n, ready}`), waits on `ctx.Done()` or `ready`.
  - Special case `n > size`: waits only for context cancellation (request is impossible).
  - Handles cancellation races carefully (if acquired after cancel, rolls tokens back and wakes others).
- `TryAcquire(n int64) bool`
  - Non-blocking acquire; only succeeds if enough tokens and no waiters.
- `Release(n int64)`
  - Returns tokens; panics on over-release (`cur < 0`).
- `notifyWaiters()`
  - FIFO wake logic; does **not** skip large front waiter, intentionally preventing starvation of large requests.

### Dependencies
- `container/list`: waiter queue.
- `context`: cancellation/deadline integration.
- `sync`: mutex for state safety.

### Integration role
Vendored concurrency primitive likely reused across Podman/vendor code to cap parallel work (IO, process/container operations, shared subsystem access) with weighted fairness and cancellation-aware blocking.

### Risks / edge cases
- Caller misuse can panic on `Release` if token accounting is wrong.
- Large request (`n > size`) is guaranteed to fail only via context cancellation; can block indefinitely with non-canceling context.
- Strict FIFO fairness may reduce throughput in mixed-size workloads (head-of-line blocking by large waiter).
- `int64` token values accept invalid semantics (e.g., negative/zero) unless callsites enforce sane inputs.

### Study notes
- Confirm callsites always pair successful `Acquire` with `Release`.
- Verify contexts are cancelable/time-bounded to avoid stuck acquires.
- Check whether workload prefers fairness (current design) versus maximizing utilization (would require different queue policy).

