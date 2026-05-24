# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/endpointsharding/endpointsharding.go

Source group: `group-035931-0a81684e07ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `endpointsharding.go` (gRPC endpoint-sharding balancer)

### Purpose
Implements an **experimental composite balancer** that creates one homogeneous child LB policy per unique `resolver.Endpoint`, then exposes a single aggregated balancer state/picker upstream. It effectively shards balancing by endpoint while preserving a unified client-facing picker.

### Important Symbols and Configuration
- `NewBalancer(...)`: constructor; wires parent `ClientConn`, child builder, and `Options`.
- `Options.DisableAutoReconnect`: if `false`, IDLE children are auto-`ExitIdle()`’d; if `true`, caller can manually trigger via exposed `ChildState.Balancer`.
- `ChildState`: snapshot of `{Endpoint, balancer.State, ExitIdler}` for each child.
- `rotateEndpoints(...)`: random rotation of endpoint order to reduce deterministic bias on updates.
- `endpointSharding.UpdateClientConnState(...)`:
  - Creates/updates/removes child balancers by endpoint identity.
  - Forwards parent LB config and resolver attributes to each child, but each child gets exactly one endpoint.
  - Returns first child error while still processing all endpoints.
- `updateState()`:
  - Aggregates child connectivity with priority: `Ready > Connecting > Idle > TransientFailure`.
  - Builds `pickerWithChildStates` with round-robin across pickers in winning state bucket.
- `ChildStatesFromPicker(...)`: type-assert helper to extract all child snapshots from produced picker.
- `balancerWrapper`: child wrapper intercepting `UpdateState`, storing child state, and coordinating locking/idle behavior.

### Dependencies
- gRPC packages:
  - `balancer`, `balancer/base` (err picker), `connectivity`, `resolver`.
- Go sync primitives:
  - `sync.Mutex`, `sync/atomic`, `atomic.Pointer`.
- Randomization:
  - `math/rand/v2` via `randIntN` indirection (testability hook).

### Integration Role
- Sits between resolver updates and concrete child LB policies.
- Lets higher-level policies or observers inspect per-endpoint child states through picker metadata (`ChildStatesFromPicker`).
- Preserves standard gRPC balancer contract (`UpdateClientConnState`, `ResolverError`, `ExitIdle`, `Close`), while centralizing endpoint lifecycle management.

### Risks / Edge Cases
- Concurrency complexity:
  - Two locks (`childMu`, `mu`) with strict ordering constraints documented; misuse in future edits risks deadlocks.
- Async `ExitIdle()` in goroutine:
  - Avoids synchronous re-entrancy deadlocks but introduces timing nondeterminism.
- Error handling policy:
  - Only first child error returned; subsequent errors are suppressed.
- Endpoint validity:
  - Comment says endpoints with no addresses are ignored, but filtering is delegated to child behavior (not explicit in parent loop).
- Picker state snapshots:
  - `childStates` in picker are point-in-time and can become stale quickly under churn.

### Study Notes
- This file is primarily about **state fan-out + state fan-in**:
  - Fan-out: single parent update to N single-endpoint children.
  - Fan-in: N child states collapsed into one connectivity state and RR picker.
- Key design pattern: wrap child `ClientConn` to intercept `UpdateState` and maintain side-channel metadata (`ChildState`) without changing child implementations.
- The `inhibitChildUpdates` flag is critical: batches synchronous child callbacks into one final parent `UpdateState` call during resolver/config updates.

