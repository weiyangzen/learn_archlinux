# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sync/semaphore/semaphore.go

Source group: `group-034292-c7f548cb4a00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sync/semaphore/semaphore.go`

### Purpose
Implements a **weighted semaphore** (`Weighted`) for bounding concurrent access to shared resources where each operation may consume different capacity (`n`). It supports blocking acquisition with context cancellation and non-blocking acquisition.

### Important symbols / behavior
- `type Weighted`
  - Fields:
    - `size int64`: total capacity.
    - `cur int64`: currently acquired weight.
    - `mu sync.Mutex`: protects internal state.
    - `waiters list.List`: FIFO queue of blocked acquisitions.
- `NewWeighted(n int64) *Weighted`
  - Constructor setting max capacity.
- `Acquire(ctx, n int64) error`
  - Fast path: acquires immediately if enough capacity and no waiters.
  - Queued path: enqueues waiter and blocks on `ready` or `ctx.Done()`.
  - Cancellation handling is careful about races:
    - If canceled after being granted, it returns tokens and wakes others.
    - If still queued, removes itself; may trigger wake-up if it was queue head.
  - If `n > size`, it fails via context completion (avoids blocking others behind an impossible request).
- `TryAcquire(n int64) bool`
  - Non-blocking acquisition; only succeeds with enough capacity and empty waiter queue.
- `Release(n int64)`
  - Decrements `cur`, panics on underflow (`released more than held`), then wakes eligible waiters.
- `notifyWaiters()`
  - FIFO wake logic.
  - Stops at first waiter that cannot be satisfied (prevents starvation of large requests by smaller ones jumping ahead).

### Dependencies
- `container/list`: waiter FIFO queue.
- `context`: cancellation / deadline propagation.
- `sync`: mutex synchronization.
- No project-local dependencies; standalone vendored utility from `golang.org/x/sync/semaphore`.

### Integration role
In Moby/container code, this primitive is typically used to cap concurrent operations (I/O, pulls, snapshots, etc.) with optional weighted costs and context-aware cancellation semantics. Vendoring ensures stable behavior independent of external module updates.

### Risks / edge cases
- `Release` underflow panics; misuse by callers is fatal.
- Large request (`n > size`) blocks until context done, so caller must supply timeout/cancel to avoid indefinite wait.
- Fairness is FIFO-biased; throughput can be lower under mixed request sizes, but prevents starvation of large requests.
- Integer assumptions: negative or zero `n` is not explicitly rejected; caller discipline is required.

### Study notes
- This implementation balances correctness under cancellation races with fairness guarantees.
- Key design choice: **do not skip unsatisfied head waiter**, preserving starvation resistance for big requests.
- Useful reference when analyzing higher-level Moby concurrency throttling patterns.

