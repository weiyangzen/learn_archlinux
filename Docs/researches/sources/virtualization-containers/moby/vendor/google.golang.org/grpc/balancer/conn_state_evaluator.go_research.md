# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go

Source group: `group-034399-9064410a76ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/balancer.go`

**Purpose**
Defines the core public/experimental gRPC balancer API surface: registration, builder lifecycle, balancer/client-conn contracts, picker contracts, and shared error/state types.

**Important symbols / configuration**
- Registry globals:
  - `m map[string]Builder`: process-global balancer builder registry.
  - `Register(b Builder)`, `Get(name string)`, `unregisterForTesting(name)`.
- Case-sensitivity behavior:
  - Controlled by `envconfig.CaseSensitiveBalancerRegistries`.
  - Current compatibility path lowercases names when disabled and logs warnings about future case-sensitive default.
- Primary interfaces:
  - `Builder`, `Balancer`, `Picker`, `ClientConn`, `SubConn` (referenced), `ConfigParser`, `ExitIdler`.
- Key state/types:
  - `State` (aggregated balancer state + picker), `ClientConnState`, `PickInfo`, `PickResult`, `DoneInfo`, `BuildOptions`, `NewSubConnOptions`.
- Canonical errors:
  - `ErrNoSubConnAvailable`, `ErrTransientFailure` (deprecated guidance), `ErrBadResolverState`.
- Compatibility/deprecation markers:
  - Multi-address `NewSubConn`/`UpdateAddresses` paths are deprecated in favor of one-address-per-SubConn model.
  - `UpdateSubConnState` deprecates toward `NewSubConnOptions.StateListener`.

**Dependencies**
- gRPC internals and API packages: `connectivity`, `resolver`, `serviceconfig`, `credentials`, `metadata`, `channelz`, experimental stats recorder, logging, internal env config hooks.
- Uses `internal.BalancerUnregister` test hook wiring in `init()`.

**Integration role**
- Acts as the contract boundary between:
  - gRPC core client connection machinery and
  - load-balancing policy implementations (e.g., round_robin/pick_first/xDS policies in other packages).
- Provides the mechanism by which resolver outputs + LB config become picker behavior exposed to RPC path.

**Risks / sharp edges**
- Registry (`m`) is explicitly not thread-safe for registration/unregistration; intended for init-time only.
- Global mutable registry means name collisions are last-write-wins.
- Heavy deprecation surface; custom balancers relying on old methods may break in future grpc-go upgrades.
- Interface embedding requirements (`Enforce*Embedding`) must be respected to avoid runtime panics and forward-compat breaks.
- Picker contract forbids blocking; violations can stall RPC dispatch.

**Study notes**
- This file is mostly API semantics and migration signals, not algorithmic logic.
- For behavior tracing, pair with concrete balancer implementations and `ClientConn.UpdateState` call sites.
- Treat deprecation comments as roadmap clues for future-compatible custom policy design.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go`

**Purpose**
Provides a small utility (`ConnectivityStateEvaluator`) to aggregate many SubConn states into one balancer-level connectivity state.

**Important symbols / configuration**
- `ConnectivityStateEvaluator` counters:
  - `numReady`, `numConnecting`, `numTransientFailure`, `numIdle`.
- `RecordTransition(oldState, newState)`:
  - Updates counters using delta logic (`-1` old, `+1` new), then returns aggregate.
- `CurrentState()` aggregation priority:
  1. `Ready`
  2. `Connecting`
  3. `Idle`
  4. else `TransientFailure` (also covers zero SubConns per comment).
- Explicitly excludes `Shutdown` from aggregation semantics.

**Dependencies**
- Only `google.golang.org/grpc/connectivity`.

**Integration role**
- Utility for balancer implementations that track multiple SubConns and need deterministic client-facing state derivation aligned with gRPC expectations.

**Risks / sharp edges**
- Not thread-safe; callers must serialize transitions.
- Counter-based approach assumes valid state transition bookkeeping; missed/duplicate transitions can corrupt aggregate state.
- `Shutdown` omission means caller must manage lifecycle accounting carefully when subconns are removed.

**Study notes**
- Good candidate for unit-test verification in balancer implementations: transition sequences, zero-subconn behavior, and shutdown/removal bookkeeping.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/subconn.go`

**Purpose**
Defines the `SubConn` abstraction and related producer/health-listener contracts used by balancers to manage individual backend connections.

**Important symbols / configuration**
- `SubConn` interface methods:
  - `Connect()`, `Shutdown()`
  - `UpdateAddresses([]resolver.Address)` (deprecated)
  - `GetOrBuildProducer(ProducerBuilder) (Producer, close func())`
  - `RegisterHealthListener(func(SubConnState))`
  - `internal.EnforceSubConnEmbedding`
- Lifecycle semantics documented:
  - Starts `IDLE`; balancer must call `Connect`.
  - Failed connect: `TRANSIENT_FAILURE` then back to `IDLE`.
  - Success: `READY`.
  - Disconnect from `READY` returns to `IDLE` and requires reconnect trigger.
- `ProducerBuilder`/`Producer`:
  - Lazy per-SubConn producer creation with ref-count-like close callback behavior.
- `SubConnState`:
  - `ConnectivityState` + optional `ConnectionError` (set on transient failure).

**Dependencies**
- `connectivity`, `resolver`, and `internal` embedding guards.

**Integration role**
- Core unit controlled by balancers for endpoint connectivity.
- Bridges LB policy logic with underlying transport connections and optional per-connection auxiliary producers/health monitoring.

**Risks / sharp edges**
- Health listener usage constraints are strict:
  - only when `READY`,
  - one listener at a time,
  - must not synchronously re-register from callback path.
- Deprecated multi-address model still present; future grpc-go changes may remove compatibility paths.
- Producer close function is expected to block until cleanup completes; poor implementations can introduce latency or deadlocks.
- Like `ClientConn`, custom wrappers must embed non-nil concrete implementation to avoid runtime panics.

**Study notes**
- Read alongside concrete balancer code to see when `Connect`, `RegisterHealthListener`, and producer lifecycles are invoked.
- Pay attention to READY/IDLE transition handling; this is central to reconnect behavior correctness.

