# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sync/semaphore/semaphore.go

Source group: `group-028102-ac643c322932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/sync/semaphore/semaphore.go`

### Purpose
Implements `golang.org/x/sync/semaphore`’s weighted semaphore: bounded concurrent access where callers acquire/release variable “weights” (token counts), with context-aware blocking and FIFO waiter handling.

### Important symbols / behavior
- `type Weighted`  
  - `size`: max tokens.  
  - `cur`: currently held tokens.  
  - `mu`: mutex guarding all state.  
  - `waiters`: FIFO queue (`container/list`) of pending requests.
- `NewWeighted(n int64)`: constructor with capacity `n`.
- `Acquire(ctx, n)`:
  - Fast path: immediately acquires if enough free tokens and no queued waiters.
  - If `n > size`, it intentionally waits for `ctx.Done()` and returns `ctx.Err()` (avoids blocking others on impossible request).
  - Enqueues waiter and blocks on either `ctx.Done()` or waiter `ready` channel.
  - Handles cancellation races carefully: if acquired after cancellation, returns tokens and re-notifies.
- `TryAcquire(n)`:
  - Non-blocking acquire.
  - Succeeds only if enough tokens **and** no queued waiters (preserves queue fairness).
- `Release(n)`:
  - Decrements `cur`, panics if over-released (`cur < 0`), then wakes eligible waiters.
- `notifyWaiters()`:
  - FIFO granting; stops at first waiter that cannot be satisfied.
  - Explicit anti-starvation policy for large requests (prevents small requests from jumping queue).

### Dependencies
- Standard library only: `container/list`, `context`, `sync`.
- No external runtime/config inputs beyond `context.Context` and token counts.

### Integration role
Vendor-provided concurrency primitive likely used by higher-level Buildah/container code to cap shared resource usage (e.g., parallel jobs, IO/network pressure, layered operations). It provides cancellable backpressure with predictable fairness semantics.

### Risks / edge cases
- `Release` misuse causes panic; callers must pair acquire/release accurately.
- Large `n` requests can wait indefinitely under sustained load unless context has deadline/cancel.
- FIFO fairness can reduce throughput (head-of-line blocking) when front waiter requests many tokens.
- No explicit validation for negative `n`; incorrect caller input may produce invalid accounting behavior.
- Cancellation-sensitive paths are complex; correctness relies on strict lock/channel ordering already implemented here.

### Study notes
- Key design tradeoff: fairness vs throughput is enforced in `notifyWaiters` by not scanning for smaller requests.
- `Acquire`’s done-channel checks encode happens-before reasoning to handle cancellation races correctly.
- `TryAcquire` intentionally rejects while queue is non-empty, even if capacity exists, to avoid overtaking blocked waiters.

