# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/base/balancer.go

Source group: `group-028152-0ea2a4db5f5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/base/balancer.go`

**Purpose**
- Implements the concrete “base balancer” runtime used by gRPC balancer builders in this package.
- Manages `SubConn` lifecycle per resolved address, tracks connectivity aggregation, and regenerates pickers as backend readiness changes.

**Important symbols / configuration**
- `baseBuilder`:
  - `Build(...)` constructs `baseBalancer` with initial `ErrNoSubConnAvailable` picker.
  - `Name()` returns balancer name registered with gRPC.
- `baseBalancer` core fields:
  - `subConns` (`AddressMapV2[SubConn]`), `scStates` (`map[SubConn]connectivity.State`).
  - `csEvltr` (`ConnectivityStateEvaluator`) computes aggregate channel state.
  - `pickerBuilder`, `picker`, `config`.
  - Error state memory: `resolverErr`, `connErr`.
- `UpdateClientConnState(...)`:
  - Reconciles resolver addresses: add new `SubConn`s, shutdown removed ones.
  - Configures `NewSubConnOptions` including `HealthCheckEnabled: b.config.HealthCheck`.
  - Installs `StateListener` callback to `updateSubConnState`.
  - Treats zero addresses as bad resolver state (`ErrBadResolverState`) and sets resolver error.
- `updateSubConnState(...)`:
  - Handles state transitions, connects on `Idle`, removes state on `Shutdown`, stores `ConnectionError` on `TransientFailure`.
  - Special-case suppression: ignores `TransientFailure -> {Connecting, Idle}` to avoid misleading aggregate “always connecting” behavior when many backends are down.
- Picker path:
  - `regeneratePicker()` returns error picker in `TransientFailure`; otherwise builds picker from READY-only subconns.
  - `mergeErrors()` composes resolver/connection error messages.
- `NewErrPicker` / `errPicker` always returns configured error from `Pick`.

**Dependencies**
- gRPC internals: `balancer`, `connectivity`, `resolver`, `grpclog`.
- Uses resolver address maps and balancer connectivity evaluator heavily.

**Integration role**
- Shared implementation foundation for balancers that use one-subconn-per-address and custom pick logic.
- Exposes READY subconns to custom picker implementations while centralizing connection/state orchestration.

**Risks / edge cases**
- State callbacks capture `sc` via closure; code relies on `var sc` assignment before listener execution (safe in intended async flow, but subtle).
- Zero-address resolver updates force transient failure/re-resolve loop; behavior depends on resolver quality.
- Ignoring some TF->Connecting/Idle transitions improves aggregate signal but may hide short recovery churn from picker regeneration timing.
- `Close()` is no-op by design; assumes gRPC channel/subconn ownership handles shutdown correctly.

**Study notes**
- Key behavior to understand first: address reconciliation in `UpdateClientConnState` and transition gating in `updateSubConnState`.
- Error propagation is picker-driven in transient failure (`NewErrPicker(mergeErrors())`), not just connectivity-state driven.

---

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/base/base.go`

**Purpose**
- Defines the public API surface for building balancers on top of this base package.
- Supplies interfaces/data contracts; implementation is in `balancer.go`.

**Important symbols / configuration**
- `PickerBuilder` interface: single `Build(PickerBuildInfo) balancer.Picker`.
- `PickerBuildInfo`:
  - `ReadySCs map[balancer.SubConn]SubConnInfo` (only READY subconns are exposed).
- `SubConnInfo`:
  - Holds `resolver.Address` used to create the subconn.
- `Config`:
  - `HealthCheck bool` toggles subconn health checking behavior.
- `NewBalancerBuilder(name, pb, config)`:
  - Returns gRPC `balancer.Builder` backed by internal `baseBuilder`.

**Dependencies**
- `google.golang.org/grpc/balancer`
- `google.golang.org/grpc/resolver`

**Integration role**
- Acts as the extension point for round-robin-like/custom pick algorithms without rewriting subconn/state plumbing.
- Vendor placement indicates Buildah consumes this as third-party gRPC behavior, not project-specific load-balancing logic.

**Risks / edge cases**
- API is marked experimental in comments; vendored version upgrades may alter semantics.
- Custom picker quality depends entirely on caller’s `PickerBuilder` implementation (thread-safety/fairness/retry semantics are external concerns).

**Study notes**
- For consumers, the main contract is: implement `PickerBuilder.Build` expecting only READY subconns.
- `Config.HealthCheck` is the only exposed behavior toggle at this layer.

