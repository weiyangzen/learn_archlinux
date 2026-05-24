# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sync/semaphore/semaphore.go

Source group: `group-029137-c744e43aedec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sync/semaphore/semaphore.go`

### Purpose
Implements a **weighted semaphore** (`Weighted`) for bounding concurrent access to shared resources where each caller can request different capacity (`n int64`), with context-aware blocking and cancellation.

### Important symbols / behavior
- `type Weighted`
  - `size`: total capacity.
  - `cur`: currently held capacity.
  - `mu`: mutex protecting state.
  - `waiters`: FIFO queue (`container/list`) of blocked acquisitions.
- `NewWeighted(n int64)`: constructor with max capacity `n`.
- `Acquire(ctx, n)`:
  - Fast-path acquires immediately if enough tokens and no queued waiters.
  - If `n > size`, it never succeeds; waits for `ctx.Done()` and returns `ctx.Err()` (avoids blocking others behind impossible request).
  - Enqueues waiter and handles cancellation races carefully:
    - If canceled after being granted, it “puts tokens back” and wakes others.
- `TryAcquire(n)`:
  - Non-blocking; succeeds only if enough tokens and **no existing waiters** (preserves queue fairness).
- `Release(n)`:
  - Returns tokens, panics if over-release (`cur < 0`), then wakes waiters.
- `notifyWaiters()`:
  - FIFO grant policy.
  - Does **not** skip oversized front waiter even if smaller later waiters could run; intentional anti-starvation for large requests.

### Dependencies
- `container/list`: waiter queue.
- `context`: cancellation/deadline signaling.
- `sync`: mutex.

### Integration role
In containerd’s vendored tree, this is shared concurrency-control infrastructure likely used to cap parallel operations (I/O, pulls, unpacking, etc.) with weighted limits and cancellation propagation through contexts.

### Risks / edge cases
- `Release` mismatch causes panic (programming error, not recoverable locally).
- Large `n` at queue head can reduce throughput (head-of-line blocking), but preserves fairness.
- Callers must ensure `Acquire`/`Release` pairing under all code paths (including errors).
- `Acquire` with `n > size` blocks until context ends; incorrect context usage can appear as hang.

### Study notes
- Good reference for race-safe cancellation + queue-based fairness in Go synchronization.
- The “no bypass” queue policy is deliberate and documented with RW-lock analogy.
- Subtle memory-order reasoning is encoded in comments around `ctx.Done()` checks; worth revisiting for concurrent API design patterns.

