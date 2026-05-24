# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go

Source group: `group-037685-4601f85bf75c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/balancer.go`

**Purpose**
- Defines the core public/experimental gRPC load-balancing API surface: balancer registration, builder lifecycle, `ClientConn`/`Balancer`/`Picker` contracts, and config/state/error types used by LB implementations.

**Important symbols / configuration**
- Registry: `var m map[string]Builder`, with `Register()` and `Get()`.
- Case-sensitivity toggle: `envconfig.CaseSensitiveBalancerRegistries` affects name normalization and warnings.
- Key interfaces: `Builder`, `Balancer`, `Picker`, `ClientConn`, `ConfigParser`, `ExitIdler`.
- State/data structs: `BuildOptions`, `ClientConnState`, `State`, `PickInfo`, `PickResult`, `DoneInfo`, `NewSubConnOptions`.
- Sentinel errors: `ErrNoSubConnAvailable`, `ErrTransientFailure` (deprecated), `ErrBadResolverState`.
- Deprecation direction is explicit in many APIs (`RemoveSubConn`, `UpdateAddresses`, multi-address `NewSubConn`, legacy `ExitIdler` optionality).

**Dependencies**
- Internal gRPC packages: `connectivity`, `resolver`, `serviceconfig`, `metadata`, `credentials`, `channelz`, `internal`, `envconfig`, experimental stats recorder.
- Standard lib: `context`, `encoding/json`, `errors`, `net`, `strings`.

**Integration role**
- This is the contract layer between grpc-go core and all LB policies (built-in or custom).
- Resolver outputs (`resolver.State` + parsed LB config) flow into `Balancer.UpdateClientConnState`.
- Balancers drive RPC routing by creating `SubConn`s and publishing new `Picker`s through `ClientConn.UpdateState`.

**Risks / sharp edges**
- Registry map is not thread-safe; intended only for init-time registration.
- Name case behavior is in transition; mixed-case policy names can break when case-sensitive mode is enabled.
- Multiple deprecations indicate upcoming compatibility churn for external/custom balancers.
- `Picker.Pick()` must never block; violations can stall RPC paths.
- Embedded-interface enforcement (`internal.Enforce*Embedding`) means custom wrappers must embed properly or risk panics/future breakage.

**Study notes**
- Read this as the canonical API contract and lifecycle spec for grpc-go balancing.
- Focus on the synchronous-callback guarantee for `Balancer` methods vs unconstrained concurrent `Pick()` calls.
- Track deprecation comments; they signal the migration path for policy authors.


### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go`

**Purpose**
- Provides a small utility (`ConnectivityStateEvaluator`) to aggregate many SubConn states into one balancer-level connectivity state.

**Important symbols / configuration**
- `ConnectivityStateEvaluator` keeps counters for `Ready`, `Connecting`, `TransientFailure`, `Idle`.
- `RecordTransition(oldState, newState)` updates counters and returns aggregate state.
- `CurrentState()` priority order:
  1. `Ready`
  2. `Connecting`
  3. `Idle`
  4. else `TransientFailure` (including zero SubConns)
- `Shutdown` states are intentionally ignored.

**Dependencies**
- Only `google.golang.org/grpc/connectivity`.

**Integration role**
- Helper for balancer implementations to compute `State.ConnectivityState` for `ClientConn.UpdateState`.
- Encodes gRPC-preferred aggregate semantics consistently across policies.

**Risks / sharp edges**
- Not thread-safe; concurrent transition recording would corrupt counters.
- Correctness depends on balanced/accurate old→new transition calls; missed or duplicate transitions skew aggregate state.
- Ignoring `Shutdown` is intentional but can surprise if a policy expects explicit shutdown accounting.

**Study notes**
- The counter-delta trick (`2*idx-1`) is compact but easy to misread; verify when modifying.
- Useful reference for implementing custom policy state machines without recomputing from full SubConn sets each time.


### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/subconn.go`

**Purpose**
- Defines `SubConn` abstraction and related producer/state types used by balancers to manage individual backend connections.

**Important symbols / configuration**
- `SubConn` methods: `Connect`, `Shutdown`, `GetOrBuildProducer`, `RegisterHealthListener`, deprecated `UpdateAddresses`.
- Lifecycle expectations documented:
  - starts `IDLE`
  - balancer must call `Connect()`
  - failures go through `TRANSIENT_FAILURE` then back to `IDLE`
  - reconnect requires explicit `Connect()` again.
- `ProducerBuilder.Build(any)` returns `(Producer, close func())`; close must block until cleanup completes.
- `SubConnState` carries `ConnectivityState` plus `ConnectionError` for `TransientFailure`.
- `internal.EnforceSubConnEmbedding` maintains forward-compatible interface extension.

**Dependencies**
- `connectivity`, `resolver`, `internal`.

**Integration role**
- Concrete per-backend control surface used by `Balancer` implementations from `balancer.go`.
- Producer API supports attaching reusable, SubConn-scoped helper objects (e.g., stream-capable components) to ready connections.
- Health-listener hook enables per-ready-connection health signal integration.

**Risks / sharp edges**
- Many methods have strict state assumptions (`GetOrBuildProducer` and health listener registration on `READY` only); misuse can yield undefined behavior.
- Reconnect semantics are explicit and manual; balancers that forget to call `Connect()` after `IDLE` can deadlock traffic.
- Deprecated multi-address behavior is still present; future single-address enforcement may require policy changes.

**Study notes**
- Pair this file with `balancer.go` to understand full control plane: `ClientConn.NewSubConn()` creation + `SubConn` runtime management.
- The health-listener re-registration rule on each transition to `READY` is easy to miss and likely important for robust policy behavior.

