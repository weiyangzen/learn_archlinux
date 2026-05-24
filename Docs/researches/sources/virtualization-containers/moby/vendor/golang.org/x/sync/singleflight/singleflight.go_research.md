# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sync/singleflight/singleflight.go

Source group: `group-034293-87310cf6b012`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sync/singleflight/singleflight.go`

### Purpose
Implements duplicate-call suppression keyed by string: for concurrent requests with the same key, only one function execution runs, and other callers wait and share the same result.

### Important symbols / behavior
- `Group`: coordinator with `mu sync.Mutex` and lazy `m map[string]*call`.
- `call`: per-key in-flight state:
  - `wg` gates waiters.
  - `val`, `err` set once before `wg.Done()`.
  - `dups` counts duplicate waiters.
  - `chans` stores `DoChan` subscribers.
- `Do(key, fn)`: synchronous API; returns `(val, err, shared)`.
  - Duplicates wait via `c.wg.Wait()`.
  - Re-throws panic (`panicError`) and propagates `runtime.Goexit` semantics.
- `DoChan(key, fn)`: async API returning `<-chan Result` (buffered size 1, never closed).
- `doCall`: core execution wrapper with double-defer to distinguish:
  - normal return
  - recovered panic (wrapped as `panicError` + stack)
  - `runtime.Goexit` (`errGoexit` sentinel)
- `Forget(key)`: removes key from map so future calls won’t coalesce with current entry.
- `panicError`:
  - captures panic value + stack (`debug.Stack()`), trims misleading goroutine header.
  - `Unwrap()` exposes inner error when panic value is an `error`.

### Dependencies
- Stdlib only: `sync`, `runtime`, `runtime/debug`, `bytes`, `errors`, `fmt`.
- Vendored path indicates Moby depends on upstream `golang.org/x/sync/singleflight` behavior.

### Integration role
- Typical use in container/runtime code: deduplicate expensive concurrent work (image metadata pulls, auth token fetches, cache fills, network probes) by stable key.
- `shared` flag enables observability (cache stampede suppression metrics).

### Risks / edge cases
- Key design is critical: too broad key causes false sharing; too narrow key loses dedup benefit.
- `DoChan` channel is not closed; consumers must read one result and not await close.
- Panic path intentionally crashes hard for `DoChan` waiters (`go panic(e); select {}`) to avoid silent deadlock/recovery masking.
- `Forget` can allow a second in-flight call for same key if used while prior call still running.
- If `fn` invokes `runtime.Goexit`, behavior is preserved across duplicates (waiters also `Goexit` in `Do` path).

### Study notes
- Concurrency contract is explicit in comments: fields written-before-`wg.Done` then read-after.
- Double-defer pattern is the key design detail; read `doCall` carefully for panic vs `Goexit` distinction.
- `shared` is computed as `c.dups > 0`, so first caller may also see `shared=true` if duplicates joined before completion.

