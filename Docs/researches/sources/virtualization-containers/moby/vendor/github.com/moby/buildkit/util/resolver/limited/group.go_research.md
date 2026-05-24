# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/limited/group.go

Source group: `group-033691-fef31d2dfed7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/limited/group.go`

### Purpose
Implements per-registry concurrency limiting for BuildKit remote fetch/push operations. It wraps `remotes.Fetcher` and push/fetch handlers so requests to the same registry domain are throttled, with a small priority boost for JSON metadata requests.

### Important symbols / configuration
- `DefaultMaxConcurrency int64 = 4` / `Default = New(...)`
  - Global default limiter size per registry.
- `Group`
  - Fields:
    - `size`: base concurrency limit.
    - `sem map[string][2]*semaphore.Weighted`: semaphores keyed by registry domain.
  - Uses two semaphores per domain:
    - `s[0]` size=`g.size` (non-JSON gate).
    - `s[1]` size=`g.size+1` (global gate, allows one extra slot).
- `req.acquire(ctx, desc)`
  - Core acquisition logic.
  - Detects “high priority” via `strings.HasSuffix(desc.MediaType, "+json")`.
  - JSON requests skip `s[0]`, only consume `s[1]`, enabling one additional concurrent metadata request.
  - Adds context key guard (`contextKey`) to avoid double-acquisition when nested calls reuse wrapped context.
- `WrapFetcher`, `PushHandler`, `FetchHandler` (method + package-level helpers)
  - Integration entry points used by callers.
- `fetcher.Fetch`
  - Acquires permit, delegates to underlying fetcher, wraps returned `io.ReadCloser` to release permits on `Close`.
  - Adds finalizer warning/release path if caller forgets to close stream.
- `readCloser` / `readCloserSeeker`
  - Ensures release exactly once via `sync.Once`.
- `domain(ref string)`
  - Normalizes image ref to registry domain using `distribution/reference`.

### Dependencies
- Concurrency/context: `sync`, `golang.org/x/sync/semaphore`, `context`.
- Registry/image plumbing: containerd `content`, `images`, `remotes`; OCI descriptors.
- Reference parsing: `github.com/distribution/reference`.
- Logging: `bklog` for leak warning.
- Runtime finalizer: `runtime.SetFinalizer`.

### Integration role
Sits in BuildKit’s resolver path as a transport-level governor. It prevents overloading a single registry with too many parallel pulls/pushes while still favoring metadata (`+json`) operations that unblock manifest/config traversal.

### Risks / edge cases
- Priority heuristic is suffix-based (`+json`), so non-standard media types may not be prioritized as intended.
- Finalizer-based cleanup is best-effort; delayed GC can postpone permit release if callers leak readers.
- Semaphore map grows per unique domain string; no eviction strategy.
- If callers bypass wrappers, limits are not enforced.
- Context-key dedup assumes this package’s wrapping pattern; external context reuse could unintentionally skip acquisition only if key is already set.

### Study notes
- The dual-semaphore pattern is the key design: one strict lane for blobs + one shared lane with an extra slot for metadata.
- Read `remotes.FetchHandler` / `PushHandler` call paths in containerd to understand where this wrapper intercepts operations.
- Trace descriptor media types in typical pull/push flows to see when `+json` prioritization is activated.

