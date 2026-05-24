# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go

Source group: `group-035929-9192a0a90094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/balancer.go`

- **Purpose**: Core public/experimental gRPC load-balancing API surface. Defines how balancer plugins are registered, built, fed resolver updates, manage `SubConn`s, and provide request pickers.
- **Important symbols/config**:
  - Registry: `Register`, `Get`, internal map `m`, `unregisterForTesting`.
  - Case-sensitivity switch: `envconfig.CaseSensitiveBalancerRegistries` affects key normalization and warning behavior.
  - Core contracts: `Builder`, `Balancer`, `Picker`, `ClientConn`, `ConfigParser`.
  - State and flow types: `State`, `ClientConnState`, `PickInfo`, `PickResult`, `DoneInfo`, `BuildOptions`, `NewSubConnOptions`.
  - Sentinel errors: `ErrNoSubConnAvailable`, `ErrTransientFailure` (deprecated), `ErrBadResolverState`.
  - Compatibility guards: `internal.EnforceClientConnEmbedding`.
- **Dependencies**: Heavy coupling to gRPC internals and APIs (`connectivity`, `resolver`, `serviceconfig`, `metadata`, `credentials`, `channelz`, experimental stats, `internal`).
- **Integration role**: This is the contract layer balancer implementations (e.g., round_robin/pick_first/xDS-style policies) must satisfy; `ClientConn` implementations in grpc-go call into these interfaces and consume picker updates for every RPC.
- **Risks / gotchas**:
  - Registry functions are explicitly **not thread-safe** and intended for init-time use only.
  - Ongoing migration to case-sensitive balancer names can break lookups if mixed-case assumptions remain.
  - Multiple deprecations (`UpdateAddresses`, `RemoveSubConn`, `Target`, `ErrTransientFailure`) signal churn and future break risk.
  - `Picker.Pick` must not block; misuse can stall RPC paths.
  - Embedding requirements warn of runtime panics if custom wrappers embed nil delegates.
- **Study notes**:
  - Follow call path: resolver update -> `UpdateClientConnState` -> balancer recompute -> `UpdateState` -> new `Picker` -> per-RPC `Pick`.
  - Track deprecated APIs against grpc-go version in this vendored snapshot before extending custom policies.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go`

- **Purpose**: Utility to aggregate many `SubConn` states into one balancer connectivity state.
- **Important symbols/config**:
  - `ConnectivityStateEvaluator` counters: `numReady`, `numConnecting`, `numTransientFailure`, `numIdle`.
  - `RecordTransition(oldState, newState)` updates counters and returns aggregate.
  - `CurrentState()` precedence: `Ready` > `Connecting` > `Idle` > `TransientFailure` (also default when no subconns).
- **Dependencies**: Only `google.golang.org/grpc/connectivity`.
- **Integration role**: Small shared primitive for balancers that track many subconnections and need deterministic `ClientConn` state output.
- **Risks / gotchas**:
  - Not thread-safe.
  - `Shutdown` intentionally excluded from aggregation.
  - Counter math uses `uint64` add/subtract via `updateVal`; inconsistent transition bookkeeping by callers could underflow/wrap.
- **Study notes**:
  - Verify caller invariants: every state entry/exit should be balanced.
  - Useful when auditing why overall channel state appears “stuck” in `Connecting`/`TransientFailure`.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/subconn.go`

- **Purpose**: Defines `SubConn` abstraction and lifecycle rules for backend connections used by balancers.
- **Important symbols/config**:
  - `SubConn` methods: `Connect`, `Shutdown`, `UpdateAddresses` (deprecated), `GetOrBuildProducer`, `RegisterHealthListener`.
  - Producer extension points: `ProducerBuilder`, `Producer`.
  - State carrier: `SubConnState{ConnectivityState, ConnectionError}`.
  - Compatibility guard: `internal.EnforceSubConnEmbedding`.
- **Dependencies**: `connectivity`, `resolver`, `internal`.
- **Integration role**: Operational handle balancers use to establish/retry backend transport connectivity and attach per-connection producer resources.
- **Risks / gotchas**:
  - Explicit lifecycle nuance: on returning to `IDLE`, balancer must call `Connect` again.
  - Multi-address behavior exists but is deprecated; future expects one address per `SubConn`.
  - `RegisterHealthListener` has strict timing/ordering constraints; misuse is documented as undefined behavior.
  - `GetOrBuildProducer` intended only in `READY`; otherwise producer may be unusable.
- **Study notes**:
  - Model `SubConn` as state machine plus resource container (producer + health stream).
  - When reviewing balancer code, check explicit handling of `IDLE` re-entry and final `Shutdown` transition notifications.

