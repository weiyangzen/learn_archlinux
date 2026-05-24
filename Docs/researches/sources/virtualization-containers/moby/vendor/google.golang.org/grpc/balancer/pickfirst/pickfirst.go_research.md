# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go

Source group: `group-034405-a35b237e9ef9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go`

**Purpose**
- Implements gRPC’s `pick_first` leaf balancer (`Name = "pick_first"`), which selects one SubConn for RPC picks, while handling resolver updates, connection attempts, and failover behavior.
- Adds modern behavior from gRFCs (notably sticky `TRANSIENT_FAILURE`, endpoint flattening/shuffling, and happy-eyeballs style staged dialing).

**Important symbols / configuration**
- `pickfirstBuilder`: registered in `init()`, constructs `pickfirstBalancer`, parses `pfConfig`.
- `pfConfig.ShuffleAddressList`: optional LB config to randomize endpoint order before connect attempts.
- `EnableHealthListener(...)`: opt-in via resolver attributes to gate health-listener driven readiness.
- `pickfirstBalancer` core state:
  - `subConns` (`AddressMapV2[*scData]`) keyed by address.
  - `addressList` iterator abstraction over current resolver addresses.
  - `firstPass`, `numTF`, `state`, `healthCheckingEnabled`, and timer cancellation hook.
- Connection strategy:
  - `connectionDelayInterval = 250ms` for happy-eyeballs progression.
  - `startFirstPassLocked`, `requestConnectionLocked`, `scheduleNextConnectionLocked`, `endFirstPassIfPossibleLocked`.
- Address processing helpers:
  - `deDupAddresses`, `interleaveAddresses` (RFC 8305-family interleaving), `addressFamily`.
  - `equalAddressIgnoringBalAttributes` to compare SubConn-relevant fields.
- Metrics:
  - `grpc.lb.pick_first.disconnections`
  - `grpc.lb.pick_first.connection_attempts_succeeded`
  - `grpc.lb.pick_first.connection_attempts_failed`

**Dependencies**
- gRPC balancer APIs: `balancer`, `resolver`, `connectivity`, `serviceconfig`.
- Internal gRPC helpers: randomization/timers (`pickfirst/internal`), env flags (`envconfig`), endpoint weights (`internal/balancer/weight`), logging, pretty-printing.
- Go stdlib: `sync`, `time`, `net`, `netip`, `math`, `slices`, `cmp`, `encoding/json`.

**Integration role in repo**
- Vendor-supplied transport policy logic used by grpc-go clients in Moby’s dependency tree.
- Acts as the default/simple endpoint-selection policy at the channel leaf, bridging resolver output to concrete SubConn lifecycle and picker state transitions exposed to client RPCs.

**Risks / edge cases**
- Concurrency complexity: callback-driven SubConn state updates + timers guarded by mutex; correctness depends on strict lock discipline.
- Sticky failure semantics: intentionally remains in `TRANSIENT_FAILURE` in some paths until `READY`; can look “stuck” if misunderstood.
- Resolver/state churn: dedupe and address equality omit balancer-only attrs by design; could surprise custom resolver authors expecting full-address identity.
- Health listener mode changes readiness gating; without listener, `READY` is immediate on transport readiness.
- Known workaround path for grpc-go race (`CONNECTING -> IDLE` without READY notification) may affect observability of connection success accounting.
- Weighted shuffle behavior toggled by envconfig (`PickFirstWeightedShuffling`), making runtime behavior environment-sensitive.

**Study notes**
- Trace lifecycle in this order: `UpdateClientConnState` -> address normalization (`deDup`/`interleave`) -> `reconcileSubConnsLocked` -> first pass dialing -> `updateSubConnState`.
- Distinguish `rawConnectivityState` vs `effectiveState` on `scData`; health checks and sticky TF logic operate on effective state decisions.
- `addressList` is intentionally simple but central; many behaviors depend on current index validity and movement rules.
- For debugging production issues, correlate balancer logs with the three experimental metrics and resolver update timing.

