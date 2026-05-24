# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go

Source group: `group-034401-80573b8fb963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go`

### Purpose
Implements an **experimental gRPC balancer policy** that shards traffic by endpoint: one homogeneous child balancer per unique `resolver.Endpoint`, then aggregates child connectivity/pickers into one parent state exposed to gRPC.

### Important symbols and configuration
- `NewBalancer(...)`: constructs `endpointSharding` with injected `childBuilder` and `Options`.
- `Options.DisableAutoReconnect`: controls whether IDLE children are auto-exited (`false` = auto `ExitIdle`, `true` = caller-triggered via exposed child states).
- `ChildState`: per-child snapshot containing:
  - `Endpoint`
  - child `balancer.State`
  - restricted `Balancer ExitIdler` handle
- `rotateEndpoints(...)`: random rotation of resolver endpoints before update to avoid deterministic child-update ordering bias.
- `UpdateClientConnState(...)`:
  - creates/reuses/removes child balancers by endpoint
  - forwards parent `BalancerConfig` + one-endpoint `ResolverState` to each child
  - returns first child error but still processes all children
  - returns `balancer.ErrBadResolverState` if no valid children remain
- `updateState()`:
  - aggregates child states with precedence: `READY > CONNECTING > IDLE > TRANSIENT_FAILURE`
  - builds round-robin picker over pickers in the chosen aggregate state
  - falls back to `ErrPicker("no children to pick from")` if none
- `pickerWithChildStates` + `ChildStatesFromPicker(...)`: picker delegates in RR and carries full child snapshots for introspection/control.
- `balancerWrapper`:
  - intercepts child `UpdateState`
  - stores latest child state
  - auto-calls `ExitIdle` unless disabled
  - async `ExitIdle()` to avoid lock/deadlock issues

### Dependencies
- Go stdlib: `errors`, `math/rand/v2`, `sync`, `sync/atomic`.
- gRPC packages:
  - `balancer`, `balancer/base`
  - `connectivity`
  - `resolver` (notably `EndpointMap`)

### Integration role
Acts as a parent orchestration layer in vendored gRPC LB stack: upstream resolver provides endpoints, endpointsharding fans out updates to child policies, then exposes one unified gRPC balancer state/picker to `ClientConn`.

### Risks / edge cases
- Concurrency complexity: dual-lock discipline (`childMu` vs `mu`) is critical; misuse could deadlock in future edits.
- `ExitIdle()` is async goroutine-per-call; can amplify goroutine churn under frequent IDLE transitions.
- Error reporting is lossy: only first child update error returned.
- Endpoint dedup/identity depends on `resolver.EndpointMap` key semantics; subtle endpoint-attribute changes may affect child reuse behavior.
- `Close()` sets `isClosed` under `childMu` but `isClosed` is guarded by `mu` per comments, indicating a potential guard inconsistency to review.

### Study notes
- Track how callers consume `ChildStatesFromPicker()`; this is the intended control/introspection seam.
- Verify child policy expectations for receiving single-endpoint `ResolverState`.
- Check adjacent files for builder registration and which concrete child policy is injected, since behavior heavily depends on `childBuilder`.

