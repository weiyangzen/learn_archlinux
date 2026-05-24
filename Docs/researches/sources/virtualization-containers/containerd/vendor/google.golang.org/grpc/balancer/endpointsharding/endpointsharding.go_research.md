# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go

Source group: `group-029196-a34cfff812f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go`

### Purpose
Implements gRPC’s experimental `endpointsharding` balancer: one homogeneous child balancer per unique `resolver.Endpoint`, then aggregates all child states into a single parent balancer state and picker.

### Important Symbols / Configuration
- `NewBalancer(...)`: constructor wiring parent `ClientConn`, child builder, and options.
- `Options.DisableAutoReconnect`: if `false`, IDLE children are auto-`ExitIdle()`; if `true`, caller can trigger reconnect via exposed child `ExitIdler`.
- `ChildState`: exported snapshot of endpoint + child balancer state + limited balancer control (`ExitIdle` only).
- `endpointSharding.UpdateClientConnState(...)`:
  - rotates endpoint iteration (`rotateEndpoints`) for randomized fairness,
  - creates/reuses/removes children,
  - forwards per-endpoint resolver state to each child,
  - batches updates via `inhibitChildUpdates`.
- `updateState()`:
  - aggregates children by connectivity priority: `Ready > Connecting > Idle > TransientFailure`,
  - builds `pickerWithChildStates` using round-robin over pickers in the chosen aggregate state.
- `ChildStatesFromPicker(...)`: extracts all child snapshots from the current picker (type-assert based).
- `balancerWrapper`: child balancer wrapper that intercepts `UpdateState`, stores last child state, and mediates locking/close behavior.

### Dependencies
- gRPC core balancer APIs:
  - `google.golang.org/grpc/balancer`
  - `google.golang.org/grpc/balancer/base` (error picker)
  - `google.golang.org/grpc/connectivity`
  - `google.golang.org/grpc/resolver` (`EndpointMap`, endpoint-scoped routing)
- stdlib:
  - `sync`, `sync/atomic` for lock + atomic coordination
  - `math/rand/v2` for endpoint/picker start randomization
  - `errors` for fallback picker error

### Integration Role
Acts as a meta-balancer layer for endpoint-aware policies in containerd’s vendored gRPC stack. It allows higher-level policies to shard traffic/state per endpoint while preserving a single balancer interface to gRPC `ClientConn`.

### Risks / Edge Cases
- Concurrency complexity:
  - strict lock-order rule (`childMu` vs `mu`) is critical; regressions could deadlock.
- Async `ExitIdle()` goroutine in wrapper can race with close; guarded by `isClosed` + `childMu`, but still timing-sensitive.
- `UpdateClientConnState` returns only first child error while continuing all updates; may hide multi-endpoint failures.
- Duplicate endpoints are collapsed using `EndpointMap`; behavior depends on endpoint equality semantics (including attributes).
- If no valid children, returns `balancer.ErrBadResolverState`; resolver updates with empty/invalid endpoints can force failure state.
- `ChildStatesFromPicker` depends on picker type; returns `nil` if another picker implementation is used.

### Study Notes
- This file is a good reference for “fan-out child balancers + fan-in aggregated picker” design.
- `inhibitChildUpdates` is the batching mechanism to avoid N child callbacks causing N parent `UpdateState` calls per resolver update.
- Aggregation uses state-priority rather than mixed-state selection; only pickers from the dominant connectivity bucket participate at a time.

