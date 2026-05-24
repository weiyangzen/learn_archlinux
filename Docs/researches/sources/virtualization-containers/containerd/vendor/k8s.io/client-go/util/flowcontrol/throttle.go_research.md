# Research: sources/virtualization-containers/containerd/vendor/k8s.io/client-go/util/flowcontrol/throttle.go

Source group: `group-029382-6d58c0ade369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/client-go/util/flowcontrol/backoff.go`

**Purpose**
- Provides per-key exponential backoff state with optional jitter, expiration/reset behavior, and manual garbage collection.
- Used to dampen repeated retries for specific IDs (e.g., request targets/resources) without globally stalling all traffic.

**Important symbols / configuration**
- `type Backoff`: central state holder.
  - `perItemBackoff map[string]*backoffEntry`: per-key delay + last update.
  - `defaultDuration`, `maxDuration`: initial and cap for exponential growth.
  - `HasExpiredFunc`: pluggable expiration policy; default expires when `eventTime - lastUpdate > 2*maxDuration`.
  - `maxJitterFactor`, `rand`: optional randomized delay extension.
  - Embedded `sync.RWMutex` for concurrent access.
- `Next(id, eventTime)`: advances backoff for key; initializes on first use or expiration.
- `Get`, `Reset`, `DeleteEntry`: query/clear APIs.
- `IsInBackOffSince`, `IsInBackOffSinceUpdate`: two backoff-window checks with different time anchors.
- `GC()`: removes expired entries; must be called by users periodically.

**Dependencies**
- `k8s.io/utils/clock`: injectable clock for testability and fake time control.
- `math/rand`, `time`, `sync`: jitter, timing, thread safety.

**Integration role**
- A low-level retry-control primitive for higher-level Kubernetes/client-go behaviors.
- Tracks backoff independently per string key, allowing fine-grained throttling in multi-resource workflows.

**Risks / caveats**
- `GC()` is not automatic; forgetting it can leak `perItemBackoff` entries over long runtimes.
- Jitter uses shared `rand.Rand` under lock, so safe here; disabling jitter (`0`) preserves deterministic behavior.
- Expiration semantics depend on caller-provided `eventTime`; inconsistent event clocks can cause unexpected resets.
- `IsInBackOffSince` vs `IsInBackOffSinceUpdate` differ subtly; misuse can produce off-by-window retry timing.

**Study notes**
- Default algorithm: `initial (+jitter)`, then roughly `2x` each `Next`, capped at `maxDuration`.
- Expiration resets progression rather than decrementing gradually.
- Good candidate to pair-read with retry loops that pass the `id` and `eventTime` to understand real policy outcomes.

---

## `sources/virtualization-containers/containerd/vendor/k8s.io/client-go/util/flowcontrol/throttle.go`

**Purpose**
- Defines rate-limiter interfaces and token-bucket implementations (active/blocking and passive/non-blocking), plus fake limiters for tests.

**Important symbols / configuration**
- `PassiveRateLimiter`:
  - `TryAccept() bool`, `Stop()`, `QPS()`.
- `RateLimiter` extends passive with:
  - `Accept()` (blocking until token),
  - `Wait(ctx)` (context-aware wait).
- `tokenBucketPassiveRateLimiter`:
  - wraps `golang.org/x/time/rate.Limiter`,
  - `TryAccept()` via `AllowN(now,1)`.
- `tokenBucketRateLimiter`:
  - adds `Accept()` using `ReserveN(...).DelayFrom(now)` + injectable sleep clock,
  - `Wait(ctx)` via underlying limiter.
- Constructors:
  - `NewTokenBucketRateLimiter(qps, burst)` and passive variant.
  - Clock-injected variants for tests.
- Fakes:
  - `NewFakeAlwaysRateLimiter`: always allows.
  - `NewFakeNeverRateLimiter`: never allows; `Accept()` blocks until `Stop()`.

**Dependencies**
- `golang.org/x/time/rate`: core token-bucket logic.
- `k8s.io/utils/clock`: injectable real/fake clocks.
- `context`, `sync`, `time`, `errors`.

**Integration role**
- Common throttling primitive for client-go call paths needing QPS/burst control.
- Separates call sites that can poll (`TryAccept`) from those that can block (`Accept`/`Wait`).

**Risks / caveats**
- `Stop()` on real token-bucket limiter is a no-op; callers expecting shutdown side effects won’t get them.
- `Accept()` uses `ReserveN` without explicit cancel path; long delays are only bounded by limiter config (contrast with `Wait(ctx)`).
- Fake never limiter’s `Wait(ctx)` ignores context and always errors immediately (`"can not be accept"`), which may diverge from production behavior in tests.
- Very low `qps` or small `burst` can induce starvation-like latency if upstream assumes immediate progress.

**Study notes**
- Prefer `Wait(ctx)` when cancellation/deadline behavior matters.
- `burst` controls short spikes; `qps` controls steady-state throughput.
- Clock injection is central for deterministic timing tests; both passive and active variants support it.

