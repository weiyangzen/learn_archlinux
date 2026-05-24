# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go

Source group: `group-029194-b1a08017e995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `balancer.go` (`.../grpc/balancer/balancer.go`)

- **Purpose**
  - Core public/experimental API surface for gRPC client-side load balancing: registry (`Register`/`Get`), balancer lifecycle contracts, picker contracts, and client-connection/subconnection interaction model.
- **Important symbols / configuration**
  - Registry: `var m map[string]Builder`, `Register`, `Get`, `unregisterForTesting`.
  - Env toggle: `envconfig.CaseSensitiveBalancerRegistries` controls case-folding behavior for balancer names.
  - Main interfaces: `Builder`, `Balancer`, `Picker`, `ClientConn`, `SubConn`-related types (`SubConnState` lives in another file).
  - Data contracts: `BuildOptions`, `ClientConnState`, `State`, `PickInfo`, `PickResult`, `DoneInfo`.
  - Error semantics: `ErrNoSubConnAvailable`, `ErrTransientFailure` (deprecated), `ErrBadResolverState`.
  - Deprecation pressure points: multi-address `NewSubConn`, `UpdateAddresses`, `RemoveSubConn`, `Target`, `UpdateSubConnState`, `ExitIdler` compatibility path.
- **Dependencies**
  - gRPC internals and APIs: `connectivity`, `credentials`, `resolver`, `serviceconfig`, `metadata`, `channelz`, experimental stats recorder, logging, internal test hook wiring.
- **Integration role**
  - Acts as the contract boundary between grpc-go core (`ClientConn` implementation) and pluggable LB policies.
  - Resolver outputs + parsed LB config flow through `UpdateClientConnState`; balancer pushes effective pick behavior back via `ClientConn.UpdateState`.
  - Picker error behavior directly controls RPC blocking/failure semantics.
- **Risks**
  - Registry is explicitly not thread-safe during registration/unregistration; misuse outside init/testing can race.
  - Case-sensitivity migration can cause policy lookup mismatches if names are inconsistently cased.
  - Deprecated APIs still present: custom balancers relying on them risk breakage on grpc-go upgrades.
  - `Picker.Pick` must not block; violations can stall RPC dispatch paths.
  - Embedding requirements on interfaces (`Enforce*Embedding`) can panic at runtime if wrappers are incorrectly built.
- **Study notes**
  - Treat this file as the canonical behavior spec for custom LB plugins.
  - When reading concrete balancers, map each callback to this lifecycle: resolver update -> subconn state updates -> aggregate -> publish picker.
  - Track deprecations early if maintaining out-of-tree balancers in vendored environments.

---

### `conn_state_evaluator.go` (`.../grpc/balancer/conn_state_evaluator.go`)

- **Purpose**
  - Small utility to aggregate many `SubConn` connectivity states into one balancer-level state.
- **Important symbols / configuration**
  - `ConnectivityStateEvaluator` with counters: `numReady`, `numConnecting`, `numTransientFailure`, `numIdle`.
  - `RecordTransition(oldState, newState)` updates counters and returns aggregate.
  - `CurrentState()` precedence rule:
    1. `Ready`
    2. `Connecting`
    3. `Idle`
    4. else `TransientFailure` (including zero subconns).
- **Dependencies**
  - Only `google.golang.org/grpc/connectivity`.
- **Integration role**
  - Used by balancer implementations to compute client-facing connectivity state cheaply/incrementally as each subconn transitions.
- **Risks**
  - Not thread-safe; must be used from serialized balancer event handling path.
  - Correctness depends on balanced transition accounting; missing/duplicate transition calls can skew counters permanently.
  - `Shutdown` intentionally excluded from precedence; callers must handle shutdown lifecycle separately.
- **Study notes**
  - The `2*idx-1` delta trick is compact but subtle; worth remembering during audits for counter underflow/logic drift.
  - This utility encodes grpc-go’s intended state-priority semantics for multi-subconn policies.

---

### `subconn.go` (`.../grpc/balancer/subconn.go`)

- **Purpose**
  - Defines `SubConn` contract (single backend connection abstraction) and producer extension model used by balancers.
- **Important symbols / configuration**
  - `SubConn` methods: `Connect`, `Shutdown`, `GetOrBuildProducer`, `RegisterHealthListener`, plus deprecated `UpdateAddresses`.
  - Lifecycle semantics documented: starts `IDLE`, explicit `Connect` required, failure/backoff path through `TRANSIENT_FAILURE` back to `IDLE`, reconnect must be re-triggered.
  - `ProducerBuilder`/`Producer` abstraction for per-subconnection shared helper objects.
  - `SubConnState` carries `ConnectivityState` and `ConnectionError` (set on `TransientFailure`).
  - Embedding enforcement: `internal.EnforceSubConnEmbedding`.
- **Dependencies**
  - `connectivity`, `resolver`, grpc internal embedding guard.
- **Integration role**
  - Concrete balancers use this as their operational handle for backend connections and readiness/health observation.
  - Bridges advanced extensions (producer lifecycle, health listeners) into LB policy logic.
- **Risks**
  - Health listener rules are strict (READY-only registration, one listener at a time, no synchronous re-registration from callback); violations can create undefined behavior.
  - Deprecated multi-address behavior still documented; future single-address enforcement may require policy refactors.
  - `GetOrBuildProducer` on non-READY subconns can fail functionally (producer cannot create streams).
- **Study notes**
  - This file clarifies that modern balancers should be proactive about reconnecting from `IDLE` and should prefer creating fresh subconns over mutating addresses.
  - Producer close semantics are blocking-by-contract; custom producer implementations must avoid async cleanup leaks.

