# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go

Source group: `group-028151-8be302d6f9fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/balancer.go`

- **Purpose:** Defines the core (experimental) gRPC load-balancing API surface: balancer registration/lookup, lifecycle interfaces (`Builder`, `Balancer`, `Picker`, `ClientConn`, `SubConn` interaction contracts), state/error types, and build/config plumbing.
- **Important symbols/configuration:** `Register`/`Get` global registry `m`; `envconfig.CaseSensitiveBalancerRegistries` gate for case-folding and warnings; `NewSubConnOptions`, `BuildOptions`, `ClientConnState`, `State`, `PickInfo`, `PickResult`, `DoneInfo`; sentinel errors `ErrNoSubConnAvailable`, `ErrTransientFailure` (deprecated), `ErrBadResolverState`; deprecation-heavy methods (`RemoveSubConn`, `UpdateAddresses`, `Target`, `UpdateSubConnState`, `ExitIdler`).
- **Dependencies:** `connectivity`, `resolver`, `serviceconfig`, `metadata`, `credentials`, `channelz`, experimental stats recorder, plus internal hooks (`internal.BalancerUnregister`) and logging (`grpclog`).
- **Integration role:** This is the contract boundary between grpc-go core and LB policy implementations. Balancers consume resolver updates, manage `SubConn`s, publish aggregate state/pickers via `ClientConn.UpdateState`, and influence RPC routing/error semantics through `Picker.Pick`.
- **Risks/edge cases:** Registry map is explicitly not thread-safe and intended for init-time only; name case-sensitivity migration can break lookups if assumptions differ; many APIs are deprecated and indicate forward compatibility pressure (single-address `SubConn`, removal of legacy callbacks); incorrect picker error usage changes RPC blocking/failure behavior.
- **Study notes:** Track call-order guarantees: balancer callbacks are serialized on one goroutine, but `Pick` can happen concurrently anytime. Understand `ErrBadResolverState` special retry behavior and how status vs non-status picker errors map to RPC outcomes.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/conn_state_evaluator.go`

- **Purpose:** Provides a small helper (`ConnectivityStateEvaluator`) to aggregate multiple `SubConn` connectivity states into one balancer-level state.
- **Important symbols/configuration:** Counter fields `numReady`, `numConnecting`, `numTransientFailure`, `numIdle`; `RecordTransition(old,new)` updates counters then returns current aggregate; `CurrentState()` priority order is `Ready` > `Connecting` > `Idle` > `TransientFailure`.
- **Dependencies:** Only `google.golang.org/grpc/connectivity`.
- **Integration role:** Used by LB implementations to maintain aggregate channel state incrementally when individual `SubConn` states change.
- **Risks/edge cases:** Not thread-safe; assumes balanced transition accounting (bad transition sequencing can under/overflow counters since `uint64` arithmetic is used); `Shutdown` intentionally excluded from evaluation; no-SubConn case resolves to `TransientFailure`.
- **Study notes:** The `updateVal := 2*idx-1` trick compactly applies `-1` for old and `+1` for new; correctness depends on every transition being recorded exactly once.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/subconn.go`

- **Purpose:** Defines `SubConn` and producer-related interfaces for per-backend connection management from balancers.
- **Important symbols/configuration:** `SubConn` methods `Connect`, `Shutdown`, `GetOrBuildProducer`, `RegisterHealthListener`, deprecated `UpdateAddresses`; `ProducerBuilder.Build(any)` contract with blocking close callback; `SubConnState` (`ConnectivityState`, `ConnectionError`); `Producer` alias (`any`).
- **Dependencies:** `connectivity`, `resolver`, internal embedding guard (`internal.EnforceSubConnEmbedding`).
- **Integration role:** Specifies lifecycle semantics balancers rely on: `SubConn` starts in `IDLE`, requires explicit `Connect`, transitions through `TRANSIENT_FAILURE`/`READY`, and requires reconnect on returning to `IDLE`; supports optional per-SubConn shared producers and health signal wiring.
- **Risks/edge cases:** Deprecated multi-address behavior still documented but slated removal; `RegisterHealthListener` has strict timing/usage constraints (only meaningful in `READY`, not re-entrant during callback handling); producer creation is only valid when `SubConn` is `READY`; embedding contract violations can panic.
- **Study notes:** This file encodes grpc-go’s direction toward simpler, single-address subchannels plus stricter explicit reconnect behavior, which materially affects custom balancer design.

