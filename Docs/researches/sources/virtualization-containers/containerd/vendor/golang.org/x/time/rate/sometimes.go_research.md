# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/time/rate/sometimes.go

Source group: `group-029183-79ca7ed71a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/time/rate/rate.go`

**Purpose**
Implements a goroutine-safe token-bucket rate limiter (`Limiter`) with three access modes: immediate drop (`Allow`), reservation (`Reserve`), and blocking wait with context support (`Wait`).

**Important Symbols / Configuration**
- `type Limit float64`: tokens per second.
- `const Inf`: unlimited rate (`math.MaxFloat64`), effectively bypasses burst checks in some paths.
- `Every(interval)`: converts minimum interval to rate.
- `type Limiter` fields:
  - `limit`, `burst`: core policy.
  - `tokens`, `last`, `lastEvent`: current bucket state + future reservation boundary.
  - `mu`: synchronization for all state mutation.
- Key methods:
  - `AllowN(t, n)`: no waiting; succeeds/fails immediately.
  - `ReserveN(t, n)`: creates `Reservation` with `timeToAct`.
  - `WaitN(ctx, n)`: reserves then sleeps/cancels via context.
  - `SetLimitAt`, `SetBurstAt`: runtime reconfiguration with state advancement.
  - `TokensAt`: visibility into projected token balance.
- `Reservation`:
  - `OK`, `DelayFrom`, `CancelAt`.
  - Stores `limit` snapshot to make cancellation math stable if limiter config changes later.
- Conversion helpers:
  - `durationFromTokens`, `tokensFromDuration` with overflow/underflow guards.

**Dependencies**
- Standard library only: `context`, `fmt`, `math`, `sync`, `time`.

**Integration Role**
- Foundational throttling primitive used by higher-level components to bound event/API/work rates.
- Supports multiple backpressure strategies:
  - Drop excess work (`Allow`).
  - Queue/defer (`Reserve`).
  - Cooperative blocking with cancellation/deadlines (`Wait`).
- Vendor copy in containerd tree means behavior is pinned to this snapshot, not upstream head.

**Risks / Edge Cases**
- Zero-value limiter rejects everything (easy misconfiguration if `NewLimiter` not used).
- `WaitN` errors when `n > burst` unless `limit == Inf`.
- `SetLimitAt`/`SetBurstAt` can make prior reservations temporarily violate/underuse new policy (documented behavior).
- `Sometimes`-style long function execution not here, but `WaitN` cancellation correctness relies on caller honoring context and checking errors.
- Floating-point token arithmetic can introduce tiny precision drift in long-running/high-frequency scenarios.

**Study Notes**
- `reserveN` + `advance` are the core algorithmic points; read these first.
- `lastEvent` is crucial: it serializes future reservations and enables partial token restoration on cancel.
- `CancelAt` restoration intentionally avoids refunding tokens already effectively consumed by later reservations.

---

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/time/rate/sometimes.go`

**Purpose**
Provides lightweight “occasional execution” gating (`Sometimes`) for actions like log spam suppression without full token-bucket complexity.

**Important Symbols / Configuration**
- `type Sometimes` config fields:
  - `First`: run first N calls.
  - `Every`: run every Nth call (starting at first call).
  - `Interval`: run if enough wall time has elapsed since last run.
- `Do(f)` behavior:
  - Union of filters (not intersection).
  - First call always executes.
  - Serialized with `mu`; increments `count` per invocation.
  - Updates `last` only when `Interval > 0` and execution happens.

**Dependencies**
- Standard library: `sync`, `time`.

**Integration Role**
- Utility for low-cost conditional execution (especially log throttling/debug hooks).
- Coexists with `Limiter`: `Sometimes` is discrete-call gating, not rate-accurate throughput control.

**Risks / Edge Cases**
- `Do` holds mutex while running `f`; concurrent callers block behind `f`.
- Re-entrant use (if `f` calls `Do` on same instance) deadlocks.
- `time.Since(s.last)` uses wall-clock behavior; clock adjustments can affect interval triggering.
- Not suitable for heavy/slow callbacks due to serialized critical section.

**Study Notes**
- Semantics are intentionally simple: one mutex + call counter + last-run timestamp.
- Good when “run occasionally” is enough; switch to `Limiter` for precise burst/rate guarantees.

