# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go

Source group: `group-028155-8b0c5b618035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/balancer/pickfirst/pickfirst.go`

### Purpose
Implements gRPC’s `pick_first` leaf load-balancing policy: maintain candidate backend addresses, connect in ordered sequence (with Happy Eyeballs pacing), and route all RPCs to one selected `SubConn` once it reaches `READY`.

### Important Symbols and Configuration
- `Name = "pick_first"` and `init()` registration via `balancer.Register(pickfirstBuilder{})`.
- `pfConfig`:
  - `shuffleAddressList` enables endpoint/address randomization before connect attempts.
- `EnableHealthListener(resolver.State)`:
  - adds resolver attribute key (`enableHealthListenerKeyType`) to opt into SubConn health listener behavior.
- Metrics (experimental):
  - `grpc.lb.pick_first.disconnections`
  - `grpc.lb.pick_first.connection_attempts_succeeded`
  - `grpc.lb.pick_first.connection_attempts_failed`
- Connection pacing:
  - `connectionDelayInterval = 250ms` used for Happy Eyeballs-style staggered attempts.
- Address preprocessing:
  - `deDupAddresses()` removes duplicates.
  - `interleaveAddresses()` alternates IPv4/IPv6/unknown families per RFC 8305 idea.
- Weighted shuffling path:
  - gated by `envconfig.PickFirstWeightedShuffling`, uses endpoint weight attribute (`weightAttribute`) and randomized key sort.

### Core State Model
- `pickfirstBalancer` stores:
  - global LB state (`state`, `firstPass`, `numTF`)
  - active subchannels map (`subConns` keyed by resolver address)
  - `addressList` iterator
  - timer cancellation hook (`cancelConnectionTimer`)
  - health-check mode flag.
- `scData` tracks per-SubConn:
  - raw and effective connectivity state
  - last connection error
  - whether first-pass attempt has failed.
- Locking:
  - `mu` guards resolver updates, state callbacks, and timer-triggered progression.

### Behavior and Integration Role
- Resolver updates (`UpdateClientConnState`):
  - validate non-empty addresses/endpoints;
  - optionally shuffle and flatten endpoints;
  - dedupe + interleave;
  - reconcile/create/shutdown SubConns;
  - preserve existing ready SubConn if still present;
  - otherwise start (or restart) first-pass connection attempts.
- Connection strategy:
  - `requestConnectionLocked()` walks addresses; connect current IDLE SubConn or waits on CONNECTING; skip/record TF entries.
  - `scheduleNextConnectionLocked()` triggers next attempt after 250ms if current attempt not resolved.
- Transition handling:
  - on first `READY`: shut down all other SubConns, install ready picker.
  - when health listener enabled: `READY` from transport first moves to `CONNECTING`, then health callbacks drive effective `READY/TF/CONNECTING`.
  - sticky TF behavior (A62-like): remain in `TRANSIENT_FAILURE` until a `READY` is observed after first pass completion.
- Picker implementations:
  - `picker` returns fixed result/error.
  - `idlePicker` triggers `ExitIdle()` on pick.

### Dependencies
- gRPC internals and APIs: `balancer`, `resolver`, `connectivity`, `serviceconfig`, internal logging/envconfig/rand, endpoint weight extraction.
- Go stdlib: `sync`, `time`, `net`, `netip`, `slices`, `cmp`, `math`, `encoding/json`.
- Experimental stats package for metrics.

### Risks / Edge Cases
- Concurrency complexity around timer cancellation + mutex; correctness relies on guarded `cancelled` flag and `sync.OnceFunc`.
- Stale SubConn callbacks can arrive after reconciliation; mitigated by `isActiveSCData`, but subtle races remain a maintenance hotspot.
- Address equality intentionally ignores balancer attributes; may collapse distinctions if callers expect those attributes to differentiate connections.
- Sticky TF and first-pass logic is nuanced; behavior regressions are likely if state transitions are modified without exhaustive tests.
- Contains workaround for known race (`grpc-go#7862`) in CONNECTING→IDLE path, indicating fragile transition assumptions.

### Study Notes
- Read this file alongside gRFC references mentioned in comments (A61/A62/A113, RFC 8305) to map policy intent to code paths.
- Follow lifecycle in order: `Build` → `UpdateClientConnState` → `requestConnectionLocked` → `updateSubConnState`/`updateSubConnHealthState`.
- Focus on how `rawConnectivityState` vs `effectiveState` diverge when health listener is enabled.

