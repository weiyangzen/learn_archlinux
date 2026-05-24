# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/kmutex/kmutex.go

Source group: `group-033172-142cad36a6ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/kmutex/kmutex.go`

### Purpose
Implements a keyed mutex (`KeyedLocker`) so callers can serialize work per resource key (`string`) while allowing unrelated keys to proceed concurrently.

### Important symbols / configuration
- `type KeyedLocker interface { Lock(ctx, key); Unlock(key) }`
- `func New() KeyedLocker`: constructor returning real keyed locker.
- `type keyMutex`:
  - `mu sync.Mutex`: protects locker map and refcounts.
  - `locks map[string]*klock`: per-key lock state.
- `type klock`:
  - `*semaphore.Weighted` (size 1): acts like a mutex with context-aware acquire.
  - `ref int`: number of active/waiting users of this key lock.
- `Lock(ctx, key)`:
  - Creates key entry lazily.
  - Increments `ref` before waiting.
  - On `Acquire` failure (typically context cancellation/deadline), decrements `ref` and removes map entry when `ref==0`.
- `Unlock(key)`:
  - Panics if key not present.
  - Calls `Release(1)`, decrements `ref`, deletes key entry when unused.
  - Panic guards for negative `ref`.

### Dependencies
- Stdlib: `context`, `fmt`, `sync`.
- External: `golang.org/x/sync/semaphore` for context-aware weighted semaphore.

### Integration role
Used by containerd internals to coordinate per-entity critical sections (e.g., image/snapshot/task keyed operations) without globally serializing all operations.

### Risks / edge cases
- Strict API contract: `Unlock` without successful prior `Lock` panics.
- `ref` bookkeeping is correctness-critical; panic checks catch internal misuse.
- Fairness/starvation behavior depends on semaphore implementation, not explicit here.
- If callers ignore `Lock` errors and still call `Unlock`, panic likely.

### Study notes
- Pattern combines:
  - global mutex for map lifecycle + refcount management,
  - per-key semaphore for blocking/cancellation.
- `ref` counts both holder and waiters, enabling safe cleanup even when waits abort.

---

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/internal/kmutex/noop.go`

### Purpose
Provides a no-op `KeyedLocker` implementation for cases where locking is intentionally disabled.

### Important symbols / configuration
- `func NewNoop() KeyedLocker`
- `type noopMutex struct{}`
- `Lock(...) error` always returns `nil`.
- `Unlock(...)` does nothing.

### Dependencies
- Stdlib only: `context` (signature compatibility).

### Integration role
Drop-in replacement for `KeyedLocker` in single-threaded/testing/feature-flag scenarios where synchronization overhead is undesired.

### Risks / edge cases
- Removes all mutual exclusion guarantees; unsafe if used in genuinely concurrent mutation paths.
- Because it silently succeeds, misuse may be hard to detect compared with panic-on-misuse behavior in real locker.

### Study notes
- Useful for dependency injection and benchmarks.
- Keeps call sites uniform while changing concurrency semantics at construction time (`New` vs `NewNoop`).

