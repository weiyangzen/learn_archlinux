# Research: sources/virtualization-containers/moby/vendor/golang.org/x/time/rate/sometimes.go

Source group: `group-034347-ca833798d48c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/time/rate/rate.go`

**Purpose**
Implements a goroutine-safe token-bucket rate limiter (`Limiter`) with three usage styles: drop (`Allow`), reserve-and-delay (`Reserve`), and block-with-context (`Wait`).

**Important symbols / configuration**
- `type Limit float64`: events/second.
- `const Inf`: unlimited rate (`math.MaxFloat64`), effectively bypasses burst checks.
- `Every(interval)`: converts min interval to rate.
- `Limiter` fields:
  - `limit`, `burst`: core config.
  - `tokens`, `last`, `lastEvent`: runtime state for refill and future reservations.
  - `mu`: serialization for concurrent access.
- Runtime APIs:
  - Inspection/mutation: `Limit()`, `Burst()`, `Tokens()`, `TokensAt()`, `SetLimit(At)`, `SetBurst(At)`.
  - Consumption: `Allow(N)`, `Reserve(N)`, `Wait(N)`.
- `Reservation`: captures scheduled permission (`ok`, `tokens`, `timeToAct`, `limit`) and supports `Cancel(At)` rollback.
- Conversion helpers:
  - `durationFromTokens`, `tokensFromDuration` with overflow/zero-rate guards.
  - `InfDuration` sentinel for impossible waits.

**Dependencies**
Only Go stdlib: `context`, `fmt`, `math`, `sync`, `time`.

**Integration role**
Core shared primitive for throttling in vendored components. `WaitN` ties limiter behavior to cancellation/deadlines via `context.Context`, making it suitable for request/IO pipelines that need bounded waiting.

**Risks / edge cases**
- Zero-value limiter rejects all events (easy misconfig if not using `NewLimiter`).
- `WaitN` errors when `n > burst` unless `limit == Inf`.
- `SetLimitAt` / `SetBurstAt` can temporarily violate expectations of previously made reservations (documented behavior).
- `Reservation.CancelAt` only partially restores tokens when later reservations exist.
- Float math (`tokens float64`) can introduce tiny precision artifacts in long-running/high-frequency workloads.
- Locking is coarse-grained; high contention paths may see mutex bottlenecks.

**Study notes**
- `reserveN` is the behavioral center; `Allow/Reserve/Wait` are policy wrappers over it.
- `advance(t)` is pure (no mutation) and used before state commits, simplifying reasoning.
- `lastEvent` tracks future commitments, enabling cancellation-aware restoration logic.
- Good file to study token-bucket correctness tradeoffs under concurrency and cancellation.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/time/rate/sometimes.go`

**Purpose**
Provides `Sometimes`, a lightweight “occasional execution” helper for side actions (commonly logging) without full token-bucket semantics.

**Important symbols / configuration**
- `Sometimes` filters:
  - `First`: run first `N` calls.
  - `Every`: run every `N`th call.
  - `Interval`: run when duration since last run has elapsed.
- `Do(f)` applies **union semantics** (not intersection):
  - First call always runs.
  - Later calls run if any configured filter matches.
- Internal state:
  - `count` call counter.
  - `last` last execution time (only updated when `Interval > 0`).
  - `mu` serializes all calls.

**Dependencies**
Only stdlib: `sync`, `time`.

**Integration role**
Small utility for reducing noisy repeated actions (status logs, warnings, diagnostics) in hot paths with minimal API surface.

**Risks / edge cases**
- `Do` holds mutex while executing `f`; slow `f` blocks all callers.
- Re-entrant use (`f` calls `Do` on same instance) deadlocks (explicitly documented).
- `time.Since(s.last)` uses wall-clock behavior; clock adjustments can affect interval triggering.
- Combining filters is OR-based; callers expecting AND behavior may over-execute.

**Study notes**
- Simpler than `Limiter`: no queuing, no context/deadline handling, no burst/rate math.
- Best for lightweight best-effort throttling, not strict throughput control.

