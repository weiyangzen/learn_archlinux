# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/base/balancer.go

Source group: `group-034400-f8664334da2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/base/balancer.go`

**Purpose**
Implements the concrete “base balancer” runtime: tracks resolver addresses, creates/shuts down `SubConn`s, aggregates connectivity state, and regenerates pickers.

**Important symbols / behavior**
- `baseBuilder.Build(...)`: constructs `baseBalancer` with:
  - `subConns` as `resolver.AddressMapV2[balancer.SubConn]`
  - `scStates` map for per-SubConn connectivity
  - initial picker = `NewErrPicker(balancer.ErrNoSubConnAvailable)`
- `baseBalancer.UpdateClientConnState(...)`:
  - Clears previous resolver error on successful update.
  - Diffs resolved addresses vs existing map.
  - Creates new `SubConn` with `NewSubConnOptions`:
    - `HealthCheckEnabled` from `Config.HealthCheck`
    - `StateListener` wired to `updateSubConnState(...)`
  - Shuts down removed `SubConn`s.
  - If zero addresses: records resolver error and returns `balancer.ErrBadResolverState`.
- `updateSubConnState(...)`:
  - Maintains state machine and calls `ConnectivityStateEvaluator.RecordTransition`.
  - Forces reconnect from `Idle`.
  - Captures `TransientFailure` connection error in `connErr`.
  - Regenerates picker when ready-set changes or in aggregate `TransientFailure`.
- `regeneratePicker()`:
  - `TransientFailure` => error picker with merged resolver/connection error.
  - Otherwise builds picker from READY subconns only.
- `ResolverError(...)`: only immediately impacts picker/state when aggregate state is `TransientFailure`.
- `errPicker`: always fails `Pick()` with fixed error.

**Dependencies**
- gRPC balancer APIs: `balancer.ClientConn`, `SubConn`, `Picker`, `ConnectivityStateEvaluator`
- gRPC resolver APIs: `resolver.Address`, `AddressMapV2`
- gRPC connectivity states and grpclog

**Integration role**
This is the reusable core used by higher-level policies (e.g., round_robin-like balancers). Policy authors mainly provide `PickerBuilder`; this file handles connection lifecycle/state plumbing.

**Risks / edge cases**
- Concurrency safety relies on gRPC callback serialization assumptions (no explicit locking in this type).
- Subtle listener capture/order dependency: `StateListener` closure references `sc` assigned after `NewSubConn`; correctness depends on callback not firing before assignment.
- `TransientFailure` handling intentionally ignores some later `Idle/Connecting` transitions from failed subconns, which can mask intermediate churn (by design).

**Study notes**
- Key mental model: address diffing + per-SubConn FSM + aggregate FSM => picker snapshots.
- Error picker behavior is central to surfacing both resolver and transport failures.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/base/base.go`

**Purpose**
Defines the public extension surface for base balancers: picker-construction interfaces, shared config, and builder factory.

**Important symbols / configuration**
- `PickerBuilder` interface: `Build(PickerBuildInfo) balancer.Picker`
- `PickerBuildInfo.ReadySCs`: map of currently READY subconns
- `SubConnInfo.Address`: resolver address that created each subconn
- `Config.HealthCheck`: toggles health checking when creating subconns
- `NewBalancerBuilder(name, pb, config)`: returns `balancer.Builder` backed by `baseBuilder`

**Dependencies**
- `google.golang.org/grpc/balancer`
- `google.golang.org/grpc/resolver`

**Integration role**
Policy implementations depend on this file to plug custom pick algorithms into shared lifecycle logic (`balancer.go`), avoiding reimplementation of SubConn/state management.

**Risks / caveats**
- API marked experimental in comments; vendored consumers may face behavior/API drift when upstream grpc changes.
- `ReadySCs` only includes READY subconns; picker logic must tolerate empty set and return meaningful errors/behavior.

**Study notes**
- Treat this file as the contract layer; all operational behavior lives in `balancer.go`.
- `Config` is intentionally small here; policy-specific tuning belongs outside base or in higher-level balancer config parsing.

