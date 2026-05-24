# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go

Source group: `group-029218-65e609ae448a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go`

- **Purpose**: Parses gRPC `loadBalancingConfig` JSON and selects the first supported child LB policy for graceful switching.
- **Important symbols/config**:
  - `type lbConfig`: wrapper carrying `childBuilder` and parsed `childConfig`.
  - `ChildName(...)`: exposes selected child policy name.
  - `ParseConfig(cfg json.RawMessage)`: expects JSON array of `{policyName: policyConfig}` entries; enforces one key per entry; picks first registered policy.
- **Behavior details**:
  - Unknown/unregistered policies are skipped (fallback behavior).
  - If child builder does not implement `balancer.ConfigParser`, config is treated as optional and omitted.
  - Returns error when format is invalid or no supported policy is found.
- **Dependencies**:
  - `google.golang.org/grpc/balancer` for builder lookup/config parser.
  - `google.golang.org/grpc/serviceconfig` for typed LB config.
  - `encoding/json`, `fmt`.
- **Integration role**:
  - Produces `*lbConfig` consumed by `Balancer.UpdateClientConnState` in `gracefulswitch.go`.
  - Enables config-driven policy switching instead of direct imperative `SwitchTo`.
- **Risks/edge cases**:
  - Hard type assertion in `ChildName` (`l.(*lbConfig)`) will panic if caller passes wrong config type.
  - Only first supported policy is used; later entries are ignored once one is selected.
  - Error text includes raw config string; potentially noisy for large configs.
- **Study notes**:
  - Mirrors gRPC service config LB fallback semantics.
  - Key compatibility point: support for builders without `ConfigParser` preserves older balancers.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go`

- **Purpose**: Implements a wrapper balancer that transitions from current LB policy to a new one without abrupt traffic disruption.
- **Important symbols/config**:
  - `type Balancer`: owns `balancerCurrent`, `balancerPending`, locks (`mu`, `currentMu`), lifecycle (`closed`, `activeGoroutines`).
  - `NewBalancer(...)`: constructor.
  - `switchTo(...)` / `SwitchTo(...)`: create child balancer wrappers and stage pending/current roles.
  - `UpdateClientConnState(...)`: auto-switches when config is `*lbConfig`; forwards unwrapped child config.
  - `swap()`: promotes pending to current, publishes pending state, closes old current async.
  - `updateSubConnState(...)`: routes SubConn state updates to owning child.
  - `Close()`: shuts down current/pending children and waits for async closures.
  - `type balancerWrapper`: child-facing `ClientConn` shim; tracks created SubConns and mediates updates.
- **Concurrency/lifecycle mechanics**:
  - `mu` protects role/state maps and wrapper membership.
  - `currentMu` prevents race between closing current and SubConn state callbacks.
  - Child callbacks can occur inline during `builder.Build`; code is structured for synchronous re-entry safety.
  - Async close path uses `WaitGroup` so `Close()` waits for in-flight close goroutines.
- **Dependencies**:
  - gRPC balancer stack: `balancer`, `base`, `connectivity`, `resolver`.
  - Standard `sync`, `errors`, `fmt`.
- **Integration role**:
  - Internal orchestration layer for gRPC LB policy migration.
  - Bridges resolver/channel updates to the most recent policy while preserving old-policy SubConn updates until safe swap.
  - Works with `config.go` via `*lbConfig` to perform declarative policy switches.
- **Swap policy semantics**:
  - Pending becomes active when:
    - Pending reports non-`Connecting`, or
    - Current is no longer `Ready`.
  - If current exits `Ready` while pending exists, switch can happen immediately.
- **Risks/edge cases**:
  - Correctness heavily depends on synchronous call assumptions from gRPC internals; behavior could regress if upstream calling contracts change.
  - `switchTo` closes previous pending immediately; repeated rapid policy changes may churn resources.
  - `Close()`/membership checks prevent use-after-close, but subtle race complexity is high and hard to modify safely.
  - Error path when `builder.Build` returns `nil` is guarded, but indicates invalid child implementation.
- **Study notes**:
  - This file is primarily about race avoidance and state handoff guarantees, not policy logic itself.
  - `balancerWrapper` ownership tracking (`subconns` map) is central: it enables targeted SubConn routing and cleanup during policy transitions.

