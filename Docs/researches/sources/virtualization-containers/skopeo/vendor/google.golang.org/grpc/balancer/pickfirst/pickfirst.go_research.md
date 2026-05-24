# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go

Source group: `group-037689-d6f4a2c95bf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go`

### Purpose
Implements gRPC Go’s `pick_first` leaf load balancer policy: maintain a candidate address list, race connection attempts with Happy Eyeballs behavior, pick one ready `SubConn`, and expose channel connectivity/picker state transitions.

### Important symbols and configuration
- `const Name = "pick_first"`: registered LB policy name.
- `pickfirstBuilder`: registers via `balancer.Register`, builds `pickfirstBalancer`, parses JSON config.
- `pfConfig`:
  - `ShuffleAddressList bool`: optional resolver endpoint/address order randomization.
- `EnableHealthListener(resolver.State)`: opt-in flag via resolver attributes to use `SubConn.RegisterHealthListener`.
- `pickfirstBalancer` core state:
  - `subConns` (`AddressMapV2[*scData]`), `addressList`, `state`, `firstPass`, `numTF`, timer cancel func, health-check toggle.
- `scData`: per-subconn raw/effective connectivity, last error, first-pass failure marker.
- Metrics (experimental):
  - `grpc.lb.pick_first.disconnections`
  - `grpc.lb.pick_first.connection_attempts_succeeded`
  - `grpc.lb.pick_first.connection_attempts_failed`
- Connection pacing:
  - `connectionDelayInterval = 250ms` for staggered Happy Eyeballs attempts.
- Address preprocessing:
  - `deDupAddresses()`
  - `interleaveAddresses()` (RFC 8305 style IPv4/IPv6/unknown family alternation)
  - `weightAttribute()` + weighted shuffling path when `envconfig.PickFirstWeightedShuffling` is enabled.

### Dependencies
- gRPC balancer stack: `balancer`, `connectivity`, `resolver`, `serviceconfig`.
- Internal gRPC helpers: random/time (`pickfirst/internal`), endpoint weight (`internal/balancer/weight`), env flags (`internal/envconfig`), logging/pretty-print.
- Go stdlib: `sync`, `time`, `slices`, `cmp`, `math`, `net`, `netip`, `encoding/json`, `errors`, `fmt`.
- Experimental stats API: `google.golang.org/grpc/experimental/stats`.

### Integration role
- Acts as the default/simple endpoint selection policy in the gRPC channel pipeline.
- Consumes resolver updates (`Addresses`/`Endpoints`), normalizes ordering, manages `SubConn` lifecycle, and emits `ClientConn.UpdateState`.
- Integrates optional health status gating so transport `READY` does not immediately imply picker `READY` unless health listener reports readiness.
- Preserves sticky `TRANSIENT_FAILURE` semantics per referenced gRFC behavior (A62 comments), while still restarting connection flow on certain resolver updates.

### Risks and edge cases
- Concurrency complexity: state updates from resolver, subconn listeners, idle picker, and timers are serialized by mutex; subtle ordering bugs remain possible.
- Timer cancellation pattern uses closure state (`cancelled`) and `sync.OnceFunc`; correctness depends on lock discipline.
- Equality semantics intentionally ignore some resolver address fields (`equalAddressIgnoringBalAttributes`), which may collapse addresses that differ only in balancer-irrelevant metadata.
- Deduplication by `AddressMapV2` can reduce intended multiplicity if resolvers intentionally repeat addresses.
- Sticky TF logic and “first pass” bookkeeping are nuanced; regressions here can cause prolonged unavailability or delayed failover.
- Known workaround path references grpc-go issue `#7862` (CONNECTING→IDLE race); behavior may change when upstream fixes land.
- Weighted shuffling depends on endpoint weight attributes; non-xDS contexts default weight to `1`.

### Study notes
- Trace these call paths first:
  - `UpdateClientConnState()` → address normalization/reconcile/start pass.
  - `requestConnectionLocked()` + `scheduleNextConnectionLocked()` for Happy Eyeballs sequencing.
  - `updateSubConnState()` for readiness selection, failure handling, sticky TF, and idle transition.
- Keep separate mental models for:
  - `rawConnectivityState` (transport) vs `effectiveState` (transport + health + sticky behavior).
  - “first pass” (initial race through address list) vs steady-state reconnect loop.
- Resolver migration detail: code still supports both `ResolverState.Endpoints` and legacy `Addresses`; endpoint flattening order matters for final connection preference.

