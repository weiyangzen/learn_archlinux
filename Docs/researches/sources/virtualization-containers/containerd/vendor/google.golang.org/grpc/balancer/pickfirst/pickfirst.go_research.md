# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go

Source group: `group-029198-61eabce5c5e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go`

### Purpose
Implements gRPC’s `pick_first` leaf load balancer: maintain a candidate address list, connect in order (with Happy Eyeballs pacing), pick the first usable `SubConn`, and keep channel state/picker synchronized with resolver and subchannel events.

### Important Symbols and Configuration
- `const Name = "pick_first"`: balancer policy name registered in `init()`.
- `pickfirstBuilder`: implements `Build`, `Name`, `ParseConfig`.
- `pfConfig`:
  - `ShuffleAddressList bool`: optional endpoint/address randomization before connection attempts.
- `EnableHealthListener(state resolver.State)`: experimental flag via resolver attributes to enable `RegisterHealthListener` path.
- `pickfirstBalancer` core fields:
  - `subConns` (`AddressMapV2[*scData]`), `addressList`, `state`, `firstPass`, `numTF`, timer cancel func, mutex.
- `scData`: per-subconn raw/effective connectivity, last error, first-pass failure marker.
- Metrics (experimental):
  - `grpc.lb.pick_first.disconnections`
  - `grpc.lb.pick_first.connection_attempts_succeeded`
  - `grpc.lb.pick_first.connection_attempts_failed`
- Connection pacing:
  - `connectionDelayInterval = 250ms` for Happy Eyeballs-style stagger.
- Address handling helpers:
  - `deDupAddresses`, `interleaveAddresses` (RFC 8305 family interleave), `addressFamily`, `equalAddressIgnoringBalAttributes`.
- Weighted shuffle helper:
  - `weightAttribute(endpoint)` defaulting to `1` when unset.
  - Uses `envconfig.PickFirstWeightedShuffling` to choose weighted-vs-uniform shuffle mode.

### Dependencies
- gRPC public APIs: `balancer`, `connectivity`, `resolver`, `serviceconfig`, `grpclog`.
- gRPC internal/experimental: `pickfirst/internal` RNG/timer helpers, `internal/balancer/weight`, `envconfig`, `experimental/stats`.
- Go stdlib: `sync`, `time`, `net`, `netip`, `slices`, `cmp`, `math`, `encoding/json`, `errors`, `fmt`.

### Integration Role
- This file is the policy engine between resolver outputs and transport subchannels.
- Consumes resolver `Addresses`/`Endpoints`, optionally shuffles, dedups, interleaves, reconciles existing `SubConn`s.
- Emits channel states/pickers via `ClientConn.UpdateState()`:
  - `Connecting` with `ErrNoSubConnAvailable`
  - `Ready` with selected `SubConn`
  - `TransientFailure` with latest connection or resolver error
  - `Idle` with `idlePicker` that triggers `ExitIdle`.
- Implements sticky `TransientFailure` behavior and first-pass semantics aligned with referenced gRFCs (A61/A62, weighted keying path referencing A113).

### Risks and Edge Cases
- Concurrency complexity: resolver updates, subconn listeners, timers, and idle picker all funnel through one mutex; correctness relies on strict lock discipline.
- Stale callbacks: handled by `isActiveSCData`, but obsolete `SubConn` events remain a subtle race surface.
- Resolver compatibility fallback (`Addresses` path) indicates mixed ecosystem behavior until endpoint forwarding is universal.
- Known workaround path for grpc-go issue `#7862` may mask/compensate transport notification races.
- Address equality ignores balancer attributes intentionally; if attributes carry semantically important data elsewhere, dedup/reuse behavior could surprise integrators.
- Sticky TF and first-pass transitions are nuanced; regressions here can affect failover latency and readiness behavior.

### Study Notes
- Read this with gRFC A61 (pick_first endpoint/address behavior), A62 (sticky TF), and RFC 8305 (Happy Eyeballs interleaving) side-by-side.
- Trace these critical flows:
  - `UpdateClientConnState` -> address transform/reconcile -> `startFirstPassLocked`.
  - `requestConnectionLocked` + `scheduleNextConnectionLocked` timer sequencing.
  - `updateSubConnState` READY path (with/without health listener), TF path, and READY->IDLE/disconnection handling.
  - `endFirstPassIfPossibleLocked` transition into steady-state reconnect cycle.
- If auditing behavior, verify metric emission points against state transitions to avoid double-counting around CONNECTING/READY race workarounds.

