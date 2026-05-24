# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go

Source group: `group-028153-4fdd7adfc743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go`

### Purpose
Implements an experimental gRPC balancer policy (`endpointsharding`) that creates one homogeneous child balancer per unique `resolver.Endpoint`, forwards config/resolver updates to each child, and publishes one aggregated parent state/picker.

### Important symbols and configuration
- `Options.DisableAutoReconnect`: controls whether IDLE children are auto-poked via `ExitIdle()`.
- `NewBalancer(...)`: constructs the parent balancer with child builder + options.
- `endpointSharding`:
  - Core fields: `children` (`atomic.Pointer` to `EndpointMap`), `childMu`, `mu`, `inhibitChildUpdates`.
  - Lifecycle: `UpdateClientConnState`, `ResolverError`, `Close`, `ExitIdle`, `updateState`.
- `ChildState`: exposes endpoint + child `balancer.State` + limited child control (`ExitIdler`).
- `pickerWithChildStates`: round-robins across selected child pickers and carries snapshot of all `ChildState`s.
- `ChildStatesFromPicker(...)`: typed extraction helper for observability/control by callers.
- `balancerWrapper`: per-child adapter intercepting `UpdateState`, storing latest child state, gating sync and close behavior.

### Dependencies
- gRPC balancer stack:
  - `google.golang.org/grpc/balancer`, `balancer/base`
  - `google.golang.org/grpc/connectivity`
  - `google.golang.org/grpc/resolver`
- Concurrency/runtime:
  - `sync`, `sync/atomic`
  - `math/rand/v2` (`randIntN` injectable var for testability)
- `errors` for fallback error picker.

### Integration role
- Sits between resolver updates and child LB policies.
- Fan-out: parent resolver/config state -> per-endpoint child balancers.
- Fan-in: child connectivity/pickers -> parent aggregated connectivity + composite picker.
- Exposes child snapshots through picker so higher-level logic can inspect/trigger child reconnect behavior.

### Risks and edge cases
- Lock-order sensitivity is explicit (`childMu` vs `mu`); violating it can deadlock.
- `ExitIdle` on child wrapper is async goroutine; can race with close unless guarded (`isClosed` + `childMu`).
- If no valid children remain, returns `balancer.ErrBadResolverState`; aggregator can also emit transient-failure err picker.
- Duplicate endpoints in resolver update are de-duplicated; endpoint attribute changes update stored endpoint.
- Rotation/randomized start (`rotateEndpoints`, random picker start) improves spread but can affect deterministic behavior/tests.
- `UpdateClientConnState` returns only first child error while still processing all children (possible partial failure masking).

### Study notes
- Aggregation precedence is strict: `READY > CONNECTING > IDLE > TRANSIENT_FAILURE`; picker pool matches chosen state only.
- `inhibitChildUpdates` batches synchronous child callbacks to avoid repeated parent `UpdateState` churn during fan-out operations.
- `ChildState.Balancer` intentionally narrows external control surface to `ExitIdle()` only.
- Deprecated `UpdateSubConnState` is intentionally no-op (modern child balancer APIs handle subconn state internally).

