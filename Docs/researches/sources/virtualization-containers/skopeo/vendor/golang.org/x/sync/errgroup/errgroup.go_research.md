# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sync/errgroup/errgroup.go

Source group: `group-037623-0c19903df18e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sync/errgroup/errgroup.go`

**Purpose**
Implements `errgroup.Group`: a `sync.WaitGroup`-like coordinator for goroutines that adds:
- first-error capture/return,
- optional fail-fast context cancellation,
- optional concurrency limiting.

**Important symbols / configuration**
- `type Group`:
  - `wg sync.WaitGroup`: tracks active goroutines.
  - `errOnce sync.Once` + `err error`: stores only the first non-nil error.
  - `cancel func(error)`: set by `WithContext`, used to cancel with cause.
  - `sem chan token`: buffered semaphore for goroutine limit.
- `WithContext(ctx)`:
  - wraps `context.WithCancelCause`.
  - returns `(*Group, derivedCtx)`.
- `Go(f)`:
  - blocks on semaphore when limit is reached.
  - starts goroutine, captures first error, triggers cancel on first error.
- `TryGo(f)`:
  - non-blocking version of `Go`; returns `false` if limit reached.
- `Wait()`:
  - waits for all started goroutines.
  - cancels associated context (if any) when done, then returns first error.
- `SetLimit(n)`:
  - `n < 0`: unlimited (`sem=nil`).
  - `n == 0`: no new goroutines can be added (calls to `Go` will block).
  - panics if changed while goroutines are active (`len(g.sem) != 0`).

**Dependencies**
- Standard library only: `context`, `sync`, `fmt`.
- Requires `context.WithCancelCause` availability (modern Go toolchain).

**Integration role**
This vendored file is a foundational concurrency primitive for higher-level code in the repository: it lets callers run subtasks in parallel with controlled fan-out and fail-fast cancellation semantics.

**Risks / edge cases**
- Panic handling is intentionally not intercepted; panics in worker functions crash normally.
- Contract “first `Go` before `Wait`” is documented but not enforced by code.
- `SetLimit` is unsafe during activity and will panic if modified with active goroutines.
- `SetLimit(0)` can cause indefinite blocking if caller still uses `Go`.
- Zero-value `Group` does not cancel on error unless created via `WithContext`.

**Study notes**
- Mental model: `WaitGroup` + “first error wins” + optional `Context` cancellation + optional semaphore.
- Prefer `WithContext` for request-scoped work so sibling tasks stop early on failure.
- Choose `Go` vs `TryGo` based on backpressure policy (block vs skip).

