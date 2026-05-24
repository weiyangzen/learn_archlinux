# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/base/balancer.go

Source group: `group-037686-56e0cd5843a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/base/balancer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/base/balancer.go)

**Purpose**
Implements the core runtime of gRPC’s `base` balancer: lifecycle of `SubConn`s per resolved address, aggregated connectivity state tracking, and picker regeneration.

**Important symbols / configuration**
- `baseBuilder.Build(...)`: creates `baseBalancer` with:
  - `subConns` as `resolver.AddressMapV2[balancer.SubConn]`
  - `scStates` map for per-SubConn connectivity
  - `csEvltr` (`ConnectivityStateEvaluator`) for aggregate state
  - initial picker = `NewErrPicker(ErrNoSubConnAvailable)`
- `baseBalancer.UpdateClientConnState(...)`:
  - Diffs resolver addresses, creates/shuts down `SubConn`s
  - Uses `NewSubConnOptions{HealthCheckEnabled: b.config.HealthCheck, StateListener: ...}`
  - Handles empty address list as resolver failure (`ErrBadResolverState`)
- `ResolverError(...)`: stores resolver error; if no subconns or aggregate TF, updates picker/state.
- `updateSubConnState(...)`: central state machine for transitions, connect-on-idle, TF error capture, shutdown cleanup, aggregate state update.
- `regeneratePicker(...)`:
  - TF => error picker from `mergeErrors()`
  - otherwise builds picker from only READY subconns.
- `NewErrPicker` / `errPicker`: picker that always fails picks.

**Dependencies**
- gRPC balancer interfaces/types: `balancer`, `connectivity`
- resolver address map utilities: `resolver.AddressMapV2`
- logging via `grpclog`.

**Integration role**
This is the reusable engine used by concrete policy implementations (e.g., round-robin-like balancers) that only need to provide a `PickerBuilder`. It bridges resolver updates + connection events into gRPC `ClientConn.UpdateState(...)` callbacks.

**Risks / edge behavior**
- Resolver returns zero addresses => forced TF + re-resolve path; callers must tolerate immediate pick failures.
- TF handling intentionally ignores TF→(Idle/Connecting) for aggregate-state stability; subtle behavior under large backend outages.
- `connErr`/`resolverErr` are “last error only”; older failures are overwritten.
- `UpdateSubConnState` method is intentionally nop/error-log; assumes `StateListener` path only.

**Study notes**
Focus on transition logic in `updateSubConnState` and picker regeneration trigger condition:
`ready membership change || aggregate state == TransientFailure`. That condition controls most externally visible load-balancing behavior.

---

### [sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/base/base.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/base/base.go)

**Purpose**
Defines the public API surface for building balancers on top of the base engine: picker contract, ready-subconn metadata, config, and builder constructor.

**Important symbols / configuration**
- `PickerBuilder` interface: `Build(PickerBuildInfo) balancer.Picker`
- `PickerBuildInfo.ReadySCs`: map of READY subconns to `SubConnInfo`
- `SubConnInfo.Address`: resolver address used to create the subconn
- `Config.HealthCheck`: toggles health checking in subconn creation
- `NewBalancerBuilder(name, pb, config)`: returns `balancer.Builder` backed by `baseBuilder`.

**Dependencies**
- `google.golang.org/grpc/balancer`
- `google.golang.org/grpc/resolver`

**Integration role**
Serves as the extension seam: policy authors implement `PickerBuilder`, then register/use the returned `balancer.Builder`. Runtime behavior is provided by `balancer.go`; this file is the minimal contract layer.

**Risks / edge behavior**
- API marked experimental in package docs; downstream vendored behavior may change across gRPC upgrades.
- Picker authors only see READY subconns; any algorithm needing non-READY signals must use a different architecture.

**Study notes**
Treat this file as the policy/plugin API and `balancer.go` as execution engine. Understanding this split clarifies where custom logic belongs (picker only) vs where connection orchestration is fixed (base balancer internals).

