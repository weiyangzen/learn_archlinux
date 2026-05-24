# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cond/cond.go

Source group: `group-033653-b38fe862d829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cond/cond.go`

### Purpose
Implements `StatefulCond`, a small wrapper around `sync.Cond` that behaves like a one-bit latched condition: once `Signal()` is called, the next `Wait()` will not block (even if no goroutine was waiting at signal time).

### Important symbols / behavior
- `NewStatefulCond(l sync.Locker) *StatefulCond`
  - Accepts an external/main lock (`main`) used by caller code.
  - Creates an internal mutex (`mu`) and `sync.Cond` bound to `mu`.
- `StatefulCond` fields:
  - `main sync.Locker`: caller’s lock, released/reacquired around wait.
  - `mu sync.Mutex`: internal lock for condition state.
  - `c *sync.Cond`: condition variable on `mu`.
  - `signalled bool`: sticky signal bit.
- `Wait()`
  - Unlocks `main`, then checks/waits under `mu`.
  - Blocks only if `signalled == false`.
  - Clears `signalled` before returning, then re-locks `main`.
- `Signal()`
  - Under `mu`, sets `signalled = true`, then calls `c.Signal()`.

### Dependencies
- Only Go standard library `sync`.

### Integration role
This utility is for BuildKit internals where signaling should not require taking the caller’s main lock. It reduces lock-coupling and avoids missed wakeups in the “signal-before-wait” case by persisting signal state in `signalled`.

### Risks / caveats
- Coalescing semantics: multiple `Signal()` calls before a `Wait()` are collapsed into one (`bool` state, not a counter).
- No `Broadcast()` support in this wrapper.
- Correctness depends on callers following the intended lock discipline around `main` and `Wait()` usage.

### Study notes
- This is effectively a lightweight latch + condition variable hybrid.
- Key design detail: `Wait()` temporarily releases `main`, but synchronization correctness is maintained via internal `mu` + sticky `signalled` flag.


