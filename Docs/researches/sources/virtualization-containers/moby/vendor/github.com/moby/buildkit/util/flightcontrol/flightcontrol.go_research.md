# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/flightcontrol/flightcontrol.go

Source group: `group-033664-2eeaf1e6918e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/flightcontrol/cached.go`

### Purpose
Adds memoization on top of `Group[T]`: same key returns cached `(value,error)` instead of re-running `fn`. Intended for short-lived groups because cache has no eviction.

### Important symbols / configuration
- `type CachedGroup[T any]`
- `CacheError bool`: controls whether non-cancellation errors are cached; documented unsafe to mutate after first `Do`.
- `g Group[T]`: underlying dedup/synchronization engine.
- `cache map[string]result[T]` guarded by `mu`.
- `Do(ctx,key,fn)`: wraps `g.g.Do(...)`, checks cache first, runs `fn` if miss, conditionally stores result.

### Dependencies
- `context`: cancellation/cause logic.
- `sync.Mutex`: protects cache map.
- `github.com/pkg/errors`: `errors.Is` against cancellation cause.

### Integration role
- Composes with `flightcontrol.Group` to provide both:
1. in-flight coalescing (`Group`),
2. post-completion reuse (`CachedGroup`).
- Prevents repeated expensive work across calls keyed by deterministic strings.

### Risks
- Unbounded memory growth (`cache` never pruned).
- `CacheError=true` can pin transient failures indefinitely.
- Cancellation detection is strict (`errors.Is(err, context.Cause(ctx))`); wrapped/translated errors may still be cached unexpectedly if not matching.
- `CacheError` mutation after use is race-prone / behaviorally inconsistent as noted in comment.

### Study notes
- Caching decision:
  - cache on `err == nil`
  - or on error only if `CacheError`
  - except context-cancellation errors are bypassed.
- Cache lookup returns cached success always; cached error only when `CacheError` remains true.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/flightcontrol/flightcontrol.go`

### Purpose
Implements a generic keyed singleflight-like coordinator with:
- retry semantics for failed shared calls,
- cooperative cancellation across multiple waiters,
- progress fan-out so late/joining callers receive historical + live progress.

### Important symbols / configuration
- `type Group[T any]` with map `m[key]*call[T]`.
- `Do(...)`: loops on internal `do(...)`; retries only when `errRetry`; exponential-ish backoff (1.2x) capped by 15s then returns `errRetryTimeout`.
- `do(...)`: creates/reuses per-key `call`, starts cleanup goroutine removing key after completion.
- `type call[T]`:
  - shared execution state (`result`, `err`, `ready`, `cleaned`, `once`),
  - aggregated contexts (`ctxs`) and custom shared context (`sharedContext`),
  - progress plumbing (`progressState`, `progressCtx`, `closeProgressWriter`).
- `wait(ctx)`:
  - joins existing call or triggers first run,
  - returns `errRetry` when joining a call that already failed/ended during cleanup boundary, forcing outer `Do` retry.
- `sharedContext.checkDone()`: marks shared context done only when all joined contexts are done.
- `progressState`:
  - stores progress by ID (`items`),
  - `add()` replays sorted history by timestamp then subscribes writer,
  - `run()` streams live updates and closes writers on EOF,
  - `close()` unsubscribes a specific writer.

### Dependencies
- Stdlib: `context`, `sync`, `time`, `math/rand`, `io`, `slices`.
- BuildKit: `github.com/moby/buildkit/util/progress`.
- Errors: `github.com/pkg/errors` for wrapping/`Is`.

### Integration role
- Core concurrency utility likely used by BuildKit subsystems to deduplicate expensive keyed operations while preserving per-caller cancellation and consistent progress UX.
- `call` also acts as a `context.Context`-compatible object (`Deadline`, `Done`, `Err`, `Value`) for the shared function.

### Risks
- Backoff uses `time.Sleep` (non-context-aware); retries can outlive caller intent until next loop check.
- Random backoff uses global `math/rand`; acceptable here but nondeterministic in tests.
- Progress goroutine comment `TODO: remove this, wrap writer instead` indicates technical debt in progress pipeline.
- `Value()` fallback behavior (progressCtx then first caller ctx) may be surprising if metadata differs across callers.
- Potential resource pressure if many keys/calls and heavy progress histories (`items` retained for replay until call completion lifecycle ends).

### Study notes
- Error flow is intentionally split:
  - underlying execution error may return directly to active waiters,
  - certain race windows return `errRetry` to force fresh call creation.
- Cleanup ordering matters:
  - key removed only after `ready` then `cleaned` closed,
  - waiters encountering post-ready failures wait for cleanup before retrying.
- Progress semantics:
  - late subscribers get deterministic replay ordered by `Timestamp`,
  - live streaming via shared writer list,
  - per-waiter close on cancellation via `progressState.close(pw)`.

