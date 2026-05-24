# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go

Source group: `group-037687-230ff8adf648`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go`

**Purpose**
- Implements an experimental gRPC balancer policy that shards by `resolver.Endpoint`: one homogeneous child balancer per unique endpoint.
- Aggregates all child connectivity states into a single parent `balancer.State` and exposes a parent picker that round-robins across child pickers in the currently dominant aggregate state class.

**Important symbols / configuration**
- `NewBalancer(...)`: constructor; injects `childBuilder` and `Options`.
- `Options.DisableAutoReconnect`: if `false`, idle children are auto-poked via `ExitIdle`; if `true`, caller must trigger idle exit through exposed child state balancer handles.
- `ChildState`: exported per-child snapshot (`Endpoint`, child `balancer.State`, and restricted `Balancer` handle implementing `ExitIdler`).
- `ChildStatesFromPicker(...)`: extracts all child snapshots from this policy’s picker type.
- `rotateEndpoints(...)`: random rotation of resolver endpoints before processing updates, reducing fixed-order bias.
- `updateState()`: core aggregator; precedence is `Ready > Connecting > Idle > TransientFailure`, with fallback error picker when no children exist.
- `balancerWrapper`: per-child adapter that intercepts child `UpdateState`, persists state, optionally auto-reconnects idle child, and notifies parent.

**Dependencies**
- gRPC balancer APIs: `balancer`, `base` (error picker), `connectivity`, `resolver`.
- Concurrency primitives: `sync.Mutex`, `sync/atomic` (`atomic.Pointer`, `atomic.Bool`, atomic counter in picker).
- RNG: `math/rand/v2` (`rand.IntN` via overridable var `randIntN`).

**Integration role**
- Sits between resolver updates and child LB implementations.
- Fan-out path: parent `UpdateClientConnState` creates/updates/removes per-endpoint children and forwards resolver attrs + balancer config to each child with single-endpoint resolver state.
- Fan-in path: child states are captured by wrappers and recomputed into one parent state/picker pushed via `cc.UpdateState`.
- Supports resolver error broadcast and parent-level `ExitIdle` broadcast.

**Risks / edge cases**
- Locking discipline is critical: comments enforce `childMu` vs `mu` ordering to avoid deadlocks; `ExitIdle` uses goroutine to avoid synchronous re-entrancy deadlocks.
- `UpdateClientConnState` returns first child error only, while continuing processing; can hide additional per-endpoint failures.
- If all endpoints are filtered out or absent, returns `balancer.ErrBadResolverState`.
- Picker start index and endpoint processing are randomized; behavior is intentionally non-deterministic unless `randIntN` is controlled in tests.
- `ChildStatesFromPicker` depends on concrete picker type assertion; returns `nil` for non-endpointsharding pickers.

**Study notes**
- This file defines parent orchestration and state aggregation; concrete child policy behavior is delegated to injected `childBuilder`.
- Good focal points for deeper reading: how `resolver.EndpointMap` defines endpoint identity semantics, and how callers consume `ChildStatesFromPicker` for explicit idle-exit control when auto-reconnect is disabled.

