# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sync/semaphore/semaphore.go

Source group: `group-037624-d66d23bb50bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sync/semaphore/semaphore.go`

**Purpose**
- Implements a **weighted semaphore** (`Weighted`) to bound concurrent access to shared resources.
- Supports context-aware blocking acquisition (`Acquire`), non-blocking acquisition (`TryAcquire`), and release (`Release`).

**Important symbols / behavior**
- `type Weighted`:
  - `size`: total capacity (max tokens).
  - `cur`: currently allocated tokens.
  - `mu`: mutex protecting state.
  - `waiters`: FIFO queue (`container/list`) of pending requests.
- `type waiter`:
  - `n`: requested weight.
  - `ready`: channel closed when request is granted.
- `NewWeighted(n int64)`: constructs semaphore with capacity `n`.
- `Acquire(ctx, n)`:
  - Fast-path grants immediately when enough tokens and no queued waiters.
  - Rejects oversized requests (`n > size`) by waiting only for context cancellation (prevents queue blockage).
  - Enqueues waiter and waits on either `ctx.Done()` or `ready`.
  - Handles cancellation races carefully (token rollback if acquired after cancel).
- `TryAcquire(n)`:
  - Succeeds only if enough tokens **and** no waiters (preserves fairness).
- `Release(n)`:
  - Decrements `cur`; panics if over-release (`cur < 0`).
  - Calls `notifyWaiters`.
- `notifyWaiters()`:
  - FIFO wake-up.
  - Stops when front waiter cannot be satisfied (intentional anti-starvation for large requests).

**Dependencies**
- `container/list`: waiter queue.
- `context`: cancellation/deadline propagation.
- `sync.Mutex`: internal synchronization.

**Integration role in repo context**
- Vendored concurrency primitive likely used by higher-level Skopeo/container workflows to limit parallel operations with variable “cost” per operation (not visible in this file, but this package provides that capability).
- Ensures fairness and cancellation correctness under high concurrency.

**Risks / edge cases**
- `Release` panic on logic misuse (releasing more than acquired).
- Large request can block smaller ones behind FIFO head (throughput tradeoff for fairness).
- Request `n > size` never succeeds by design; caller must handle cancellation or avoid such requests.
- Correctness depends on callers pairing successful acquires with releases.

**Study notes**
- Key design choice: **strict head-of-queue discipline** avoids starvation of large requests.
- Cancellation handling in `Acquire` is race-aware and includes rollback semantics.
- `ctx.Done()` channel checks are used directly for efficiency and precise happens-before reasoning.

