# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go

Source group: `group-035950-36b0cf8fc751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [config.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go)

- **Purpose**
  - Parses gRPC `loadBalancingConfig` JSON into an internal wrapper (`lbConfig`) that tells gracefulswitch which child balancer to run and what child config to pass through.

- **Important symbols / configuration**
  - `type lbConfig`: embeds `serviceconfig.LoadBalancingConfig`, carries `childBuilder` and optional `childConfig`.
  - `ChildName(...)`: extracts selected child balancer name from `*lbConfig`.
  - `ParseConfig(cfg json.RawMessage)`:
    - Expects JSON array of single-entry objects (standard gRPC LB config list format).
    - Iterates in order; first **registered** policy wins.
    - If child builder lacks `balancer.ConfigParser`, treats it as valid/no-config.
    - Returns error if malformed entries or no supported policies found.

- **Dependencies**
  - stdlib: `encoding/json`, `fmt`.
  - gRPC: `balancer`, `serviceconfig`.

- **Integration role**
  - Acts as the config bridge between resolver-provided policy lists and `Balancer.UpdateClientConnState`, enabling automatic policy switching based on parsed child policy.

- **Risks**
  - Hard type assertion in `ChildName` (`l.(*lbConfig)`) will panic if caller passes wrong config type.
  - Strict single-entry object requirement rejects nonconforming config shapes.
  - Silent skip of unregistered policy names can hide deployment/config mismatch until fallback exhaustion.

- **Study notes**
  - Compare with gRPC service config policy-priority semantics; this file implements “first supported policy in list”.
  - Track where `ParseConfig` is wired into parent builder registration to understand end-to-end activation.

## [gracefulswitch.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go)

- **Purpose**
  - Implements a meta-balancer that transitions from an active child balancer to a new child balancer without abrupt traffic disruption, using current/pending slots and connectivity-state-driven swap rules.

- **Important symbols / behavior**
  - `type Balancer`: owns `balancerCurrent`, `balancerPending`, lifecycle flags, and locks (`mu`, `currentMu`), plus `activeGoroutines` for deferred close coordination.
  - `switchTo(builder)`: creates pending/current wrapper, builds child, closes replaced pending balancer, seeds initial state (`Connecting` + `ErrNoSubConnAvailable` picker).
  - `swap()`: promotes pending -> current, publishes pending’s cached `lastState`, asynchronously closes old current.
  - `UpdateClientConnState(...)`:
    - If config is `*lbConfig`, auto-switches child policy when name changes.
    - Unwraps child config before forwarding.
  - `updateSubConnState(...)`: routes SubConn events to owning child wrapper; removes ownership on `Shutdown`.
  - `Close()`: marks closed, detaches current/pending, closes both, waits for async close goroutines.
  - `balancerWrapper`:
    - Tracks child-owned subconns.
    - Intercepts `UpdateState` to trigger swap logic.
    - Wraps `NewSubConn` listener to preserve ownership/routing.

- **Dependencies**
  - stdlib: `errors`, `fmt`, `sync`.
  - gRPC: `balancer`, `balancer/base`, `connectivity`, `resolver`.

- **Integration role**
  - Sits between gRPC channel (`ClientConn`) and concrete LB policies, providing policy hot-swap semantics while preserving SubConn/state continuity.
  - Intended internal utility for other balancers/builders that consume service config policy lists.

- **Risks**
  - Concurrency correctness depends on gRPC synchronous-callback assumptions documented in comments; behavior could degrade if assumptions change.
  - Complex lock ordering (`currentMu` before `mu` in specific paths) is fragile and regression-prone.
  - State-machine edge cases around READY/non-READY transitions can cause unexpected early swaps if child policies emit unusual sequences.
  - `ResolveNow` only honored from latest balancer; stale child requests are ignored by design, which may surprise third-party policy behavior.

- **Study notes**
  - Read this as a two-slot state machine: `current`, `pending`, with swap conditions keyed on `connectivity.Ready/Connecting`.
  - Validate understanding with timeline traces:
    - current READY + pending CONNECTING updates.
    - current leaves READY while pending exists.
    - pending becomes non-CONNECTING.
  - Pay attention to wrapper-owned SubConn bookkeeping; it is central to safe teardown during policy transitions.

