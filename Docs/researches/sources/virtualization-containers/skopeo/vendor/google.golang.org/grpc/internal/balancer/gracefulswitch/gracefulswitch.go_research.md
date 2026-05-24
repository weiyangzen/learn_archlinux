# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go

Source group: `group-037706-b4a48c2415fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go)
- **Purpose:** Parses gRPC `loadBalancingConfig` JSON into an internal `lbConfig` that tells gracefulswitch which child balancer to run and what child config to pass through.
- **Important symbols/configuration:**  
`lbConfig` embeds `serviceconfig.LoadBalancingConfig` and stores `childBuilder` + `childConfig`.  
`ParseConfig(cfg json.RawMessage)` expects a JSON array of single-key objects (`[{ "policyName": {...} }, ...]`).  
`ChildName(...)` assumes input is `*lbConfig` and returns `childBuilder.Name()`.
- **Dependencies:** `encoding/json`, `fmt`, gRPC `balancer`, `serviceconfig`.
- **Integration role:** Called by parent policy when resolver supplies LB config. It selects the first registered/supported policy and returns config suitable for `UpdateClientConnState`.
- **Risks:**  
`ChildName` will panic on wrong config type (`l.(*lbConfig)`).  
Unknown policies are silently skipped; behavior depends on registry contents at runtime.  
Only first supported entry is used, so policy ordering in service config is significant.
- **Study notes:** Mirrors gRPC’s policy fallback semantics: iterate candidates, skip unsupported, parse supported child config only if builder implements `ConfigParser`, else treat as config-less child.

### [sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go)
- **Purpose:** Implements a wrapper balancer that can transition from current LB policy to a pending LB policy without abrupt disruption, based on connectivity state.
- **Important symbols/configuration:**  
`Balancer` tracks `balancerCurrent`, `balancerPending`, `closed`, mutexes (`mu`, `currentMu`), and `activeGoroutines`.  
`switchTo(...)` builds a new child wrapper and sets as current/pending.  
`swap()` promotes pending to current, updates parent `ClientConn` with pending’s `lastState`, and closes old current asynchronously.  
`UpdateClientConnState(...)` optionally unwraps `*lbConfig` (from `ParseConfig`) and auto-switches by child name.  
`balancerWrapper` intercepts child `ClientConn` calls, tracks owned `SubConn`s, and mediates `UpdateState`.
- **Dependencies:** `errors`, `fmt`, `sync`, gRPC `balancer`, `balancer/base`, `connectivity`, `resolver`.
- **Integration role:** Sits between gRPC channel and concrete child policies; allows dynamic policy updates from resolver/service config while preserving SubConn/state continuity and picker correctness.
- **Risks:**  
Concurrency is subtle; correctness relies on strict lock ordering (`currentMu` before `mu`) and synchronous gRPC callbacks assumptions.  
State-based swap rules are nuanced; unexpected child state behavior could cause early/late swaps.  
Asynchronous close path plus SubConn ownership map can be fragile if third-party balancers violate interface expectations.
- **Study notes:** Key transition rules:  
When current reports non-`READY` and pending exists, swap immediately.  
When pending reports state other than `CONNECTING`, or current is not `READY`, swap to pending.  
Current continues receiving SubConn updates during pending warm-up to keep active picker/state coherent.

