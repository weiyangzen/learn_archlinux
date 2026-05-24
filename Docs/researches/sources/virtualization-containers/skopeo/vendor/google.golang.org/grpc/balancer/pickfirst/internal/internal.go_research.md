# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/pickfirst/internal/internal.go

Source group: `group-037690-3fa3ad9bf99b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/pickfirst/internal/internal.go`

**Purpose**
- Defines test-injectable internal helpers for gRPC `pickfirst` balancer behavior: address shuffling, random probability draws, and delayed callback scheduling.
- Keeps these as package-level variables so production uses standard library defaults while tests can override behavior.

**Important symbols / configuration**
- `RandShuffle = rand.Shuffle`
  - Hook for pseudo-random address ordering.
- `RandFloat64 = rand.Float64`
  - Hook for random value generation in `[0.0, 1.0)`.
- `TimeAfterFunc = func(d time.Duration, f func()) func() { ... }`
  - Wrapper around `time.AfterFunc`; returns a cancel function that calls `timer.Stop()`.

**Dependencies**
- `math/rand/v2` (aliased as `rand`) for randomization primitives.
- `time` for timer scheduling.

**Integration role**
- Sits under `balancer/pickfirst/internal`, so it is meant to support internal pickfirst logic (especially retry/backoff/connection-delay flows and randomized endpoint handling).
- Provides indirection points that other pickfirst code can call without hard-coding runtime primitives, enabling deterministic/unit testing.

**Risks / caveats**
- Package-level mutable vars are global state: test overrides can leak across tests if not restored.
- Potential data races if overrides occur concurrently with reads in parallel tests.
- `timer.Stop()` does not guarantee callback non-execution if already firing; callers need to handle callback race semantics correctly.

**Study notes**
- Check where these hooks are reassigned in tests to understand expected deterministic scenarios.
- Trace call sites in pickfirst for:
  - when shuffle is applied (resolver updates vs connection attempts),
  - how `RandFloat64` influences delay/jitter decisions,
  - lifecycle of the cancel func returned by `TimeAfterFunc`.

