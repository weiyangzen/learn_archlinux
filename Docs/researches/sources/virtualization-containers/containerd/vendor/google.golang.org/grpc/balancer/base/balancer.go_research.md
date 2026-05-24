# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/base/balancer.go

Source group: `group-029195-5ad3876c3aaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/base/balancer.go`

**Purpose**
- Implements the concrete `balancer.Balancer` used by grpc `base` package.
- Manages `SubConn` lifecycle per resolved address, tracks connectivity, and regenerates request pickers as backend readiness/error state changes.

**Important symbols / configuration**
- `baseBuilder.Build(...)`: constructs `baseBalancer` with initial state `Connecting` and default `ErrNoSubConnAvailable` picker.
- `baseBalancer` fields:
  - `subConns` (`AddressMapV2[SubConn]`): address -> subconnection mapping.
  - `scStates`: per-`SubConn` connectivity state.
  - `csEvltr`: `ConnectivityStateEvaluator` for aggregated balancer state.
  - `resolverErr` / `connErr`: last resolver/connection errors used for transient-failure picker errors.
  - `config.HealthCheck`: wired into `NewSubConnOptions.HealthCheckEnabled`.
- `UpdateClientConnState(...)`:
  - Adds new `SubConn`s for new addresses.
  - Shuts down removed addresses.
  - Returns `ErrBadResolverState` on zero addresses and records resolver error.
- `updateSubConnState(...)`:
  - Drives reconnection from `Idle`.
  - Preserves removed `SubConn` state until `Shutdown`.
  - Captures connection errors on `TransientFailure`.
  - Rebuilds picker when readiness set changes or overall state is `TransientFailure`.
- `regeneratePicker()`:
  - Uses `NewErrPicker(mergeErrors())` in transient failure.
  - Otherwise builds picker from READY subconns only.
- `NewErrPicker` / `errPicker`: picker that always fails with a fixed error.

**Dependencies**
- gRPC internals: `balancer`, `connectivity`, `resolver`, `grpclog`.
- Uses `resolver.AddressMapV2` to key by address semantics, not raw slices.

**Integration role**
- Core reusable engine behind balancers like round_robin-style implementations.
- Delegates only selection policy to injected `PickerBuilder`; connection/state orchestration stays centralized here.

**Risks / edge cases**
- Error reporting only keeps “last” resolver/connection error; earlier failures are overwritten.
- Transition suppression (`TF -> Connecting/Idle`) is intentional but non-obvious; changing it can skew aggregate state under mass outages.
- `UpdateSubConnState` public method is intentionally no-op/error-log; state must arrive through `StateListener`.
- Concurrency correctness relies on gRPC balancer callback serialization assumptions.

**Study notes**
- Read this with `ConnectivityStateEvaluator` semantics in mind; much behavior depends on correct transition accounting.
- Track when picker rebuilds happen; that is the key coupling between connectivity and RPC routing behavior.

---

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/base/base.go`

**Purpose**
- Defines the public experimental API surface for building “base-derived” balancers with custom pick algorithms.

**Important symbols / configuration**
- `PickerBuilder` interface: `Build(PickerBuildInfo) balancer.Picker`.
- `PickerBuildInfo.ReadySCs`: only READY subconns are exposed to picker construction.
- `SubConnInfo.Address`: resolver address that created the subconn.
- `Config.HealthCheck`: enables per-subconn health checking.
- `NewBalancerBuilder(name, pb, config)`: factory returning the internal `baseBuilder`.

**Dependencies**
- `google.golang.org/grpc/balancer`
- `google.golang.org/grpc/resolver`

**Integration role**
- Thin API contract layer consumed by concrete policies (for example round-robin-like balancers).
- Separates policy (`PickerBuilder`) from transport/subconn management (`balancer.go` implementation).

**Risks / edge cases**
- Package explicitly marked experimental; API/behavior may change across grpc versions.
- Picker builders must handle empty `ReadySCs` safely (base layer can surface no-ready-backend periods).

**Study notes**
- Treat this file as the extension contract; behavior details live in `balancer.go`.
- When auditing custom balancers, focus first on picker determinism/fairness since lifecycle logic is mostly inherited.

