# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go

Source group: `group-035933-7d6dbc2b2467`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go`

**Purpose**
- Implements gRPC’s `pick_first` leaf balancer (`Name = "pick_first"`), responsible for selecting one working `SubConn` from resolver-provided addresses/endpoints and routing all picks to it.
- Adds Happy Eyeballs-style connection progression (staggered parallelism) and sticky `TransientFailure` behavior per referenced gRFCs.

**Important symbols / configuration**
- `pickfirstBuilder`: registered in `init()`, creates balancer instance and parses `pfConfig`.
- `pfConfig.ShuffleAddressList`: optional endpoint/address shuffling before connect attempts.
- `EnableHealthListener(state resolver.State)`: opt-in via resolver attributes for `SubConn.RegisterHealthListener`.
- `pickfirstBalancer` core fields:
  - `subConns` (`AddressMapV2[*scData]`) active addr->subchannel state
  - `addressList` iteration cursor
  - `firstPass`, `numTF`, `cancelConnectionTimer`, `healthCheckingEnabled`
- Connection pacing: `connectionDelayInterval = 250ms`, used by `scheduleNextConnectionLocked()`.
- Address preprocessing:
  - `deDupAddresses()` removes duplicates.
  - `interleaveAddresses()` alternates IPv4/IPv6/unknown families (`addressFamily`) per RFC 8305.
- Weighted shuffling path: `envconfig.PickFirstWeightedShuffling` + `weightAttribute()`.

**Dependencies**
- gRPC balancer/resolver/connectivity/serviceconfig APIs.
- Internal gRPC helpers: randomization (`internal.RandShuffle`, `RandFloat64`), weighted endpoint attribute (`internal/balancer/weight`), env flag (`internal/envconfig`), prefixed logging.
- Experimental stats (`expstats`) metrics:
  - disconnections
  - connection attempts succeeded/failed

**Integration role**
- Acts as a universal leaf LB policy used by gRPC channels once selected by service config / defaults.
- Converts resolver updates into `SubConn` lifecycle operations, emits channel state via `cc.UpdateState(...)`, and supplies pickers (`picker`, `idlePicker`) to the channel.

**Risks / edge cases**
- Concurrency correctness depends on `mu` and active-subconn checks; stale callbacks are explicitly filtered (`isActiveSCData`), but logic is intricate.
- Known upstream race workaround is present (`grpc-go#7862`), indicating behavioral sensitivity around `CONNECTING -> IDLE` without observed `READY`.
- Resolver updates with empty addresses force `ErrBadResolverState` and `TransientFailure`.
- Dedup/interleave/shuffle can change effective connection preference order; this may affect locality/priority expectations.
- Health-listener mode changes READY handling semantics (transport READY vs health READY).

**Study notes**
- Read flow in order: `UpdateClientConnState` -> `startFirstPassLocked` -> `requestConnectionLocked` -> `updateSubConnState`.
- First-pass vs post-first-pass behavior is central: first pass seeks first success quickly; later phase continuously reconnects failed subconns.
- Spec references embedded in comments are useful anchors: gRFC A61/A62/A113 and RFC 8305.

