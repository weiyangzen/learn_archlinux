# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go

Source group: `group-028172-d51ec3befa64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go`

- **Purpose**: Parses gRPC `loadBalancingConfig` JSON arrays and selects the first supported child LB policy, wrapping it as internal `lbConfig` for graceful switching.
- **Important symbols/config**:
  - `type lbConfig`: embeds `serviceconfig.LoadBalancingConfig`, stores `childBuilder` and parsed `childConfig`.
  - `ChildName(...)`: helper to expose selected child policy name.
  - `ParseConfig(cfg json.RawMessage)`: core parser for policy list (`[]map[string]json.RawMessage`), enforcing each entry has exactly one key.
- **Dependency surface**:
  - `encoding/json`, `fmt`.
  - gRPC interfaces: `balancer.Builder`, `balancer.ConfigParser`, `serviceconfig.LoadBalancingConfig`.
  - Uses `balancer.Get(name)` registry lookup.
- **Integration role**:
  - Produces config objects consumed by `Balancer.UpdateClientConnState` in `gracefulswitch.go`.
  - Implements gRPC-standard “try policies in order” behavior by skipping unregistered names and accepting first usable policy.
- **Risks/edge cases**:
  - Type assertion in `ChildName` (`l.(*lbConfig)`) will panic if called with non-`lbConfig`.
  - If all policies are unknown/unregistered, returns hard error (`no supported policies found`), which can fail resolver updates.
  - Parser errors from child policy are wrapped with policy name, improving diagnosability.
- **Study notes**:
  - This file is config-selection logic only; no switching behavior.
  - Important nuance: valid child without `ConfigParser` is accepted with `nil` child config.

---

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go`

- **Purpose**: Implements a wrapper balancer that transitions from current LB policy to new LB policy without abrupt traffic disruption (“graceful switch”).
- **Important symbols/config**:
  - `type Balancer`: orchestrator with `balancerCurrent`, `balancerPending`, lifecycle flags, and concurrency guards (`mu`, `currentMu`, `activeGoroutines`).
  - `switchTo(...)` / `SwitchTo(...)`: create new child policy as current or pending.
  - `swap()`: promotes pending to current, updates `ClientConn` state, asynchronously closes previous current.
  - `UpdateClientConnState(...)`: auto-switches when `state.BalancerConfig` is `*lbConfig`, then forwards child config.
  - `updateSubConnState(...)`: routes SubConn events to owning child wrapper.
  - `balancerWrapper`: child-facing `ClientConn` shim tracking SubConn ownership and forwarding state/events.
- **Dependency surface**:
  - Core gRPC APIs: `balancer`, `base` (error picker), `connectivity`, `resolver`.
  - Synchronization: `sync.Mutex`, `sync.WaitGroup`.
- **Integration role**:
  - Sits between gRPC channel and real LB implementations.
  - Uses child `UpdateState` signals to decide when to keep old policy vs promote new policy.
  - Ensures resolver errors and `ExitIdle` target the latest relevant child.
- **Switching semantics (key behavior)**:
  - If no current policy exists, first child becomes current.
  - New child normally becomes pending; current remains active until pending is sufficiently ready or current degrades.
  - Immediate swap triggers when pending leaves `Connecting`, or when current is not `Ready`.
  - If current exits `Ready` while pending exists, pending is promoted immediately.
- **Concurrency/safety design**:
  - `mu` protects balancer pointers/state maps.
  - `currentMu` serializes `UpdateSubConnState` vs close path to avoid race where current is closed mid-update.
  - `activeGoroutines` waits for async close goroutines during `Close()`.
- **Risks/edge cases**:
  - `SwitchTo` is marked deprecated; external users should prefer config-driven switching.
  - Potentially subtle lock ordering requirements (`currentMu` before `mu`) must be preserved to avoid deadlocks.
  - Wrapper rejects stale/deleted balancers in `NewSubConn`/`UpdateAddresses`; callers may see transient errors.
  - Correctness depends on assumption that gRPC calls into this balancer are synchronous as documented in comments.
- **Study notes**:
  - `lastState` caching in each wrapper is central: pending state can be promoted without waiting for a fresh update.
  - SubConn ownership bookkeeping (`map[SubConn]bool`) is critical for safe event routing and shutdown cleanup.
  - `ResolveNow` is intentionally ignored from non-latest balancers to prevent stale-policy resolver churn.

