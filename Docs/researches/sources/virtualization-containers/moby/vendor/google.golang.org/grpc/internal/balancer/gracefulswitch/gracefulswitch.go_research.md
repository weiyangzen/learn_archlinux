# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go

Source group: `group-034434-517c5e332bdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/config.go`

- **Purpose**: Parses gRPC `loadBalancingConfig` JSON arrays and selects the first registered/supported child policy for graceful-switch operation.
- **Important symbols/configuration**:
  - `type lbConfig`: wrapper carrying `childBuilder` and parsed `childConfig`.
  - `ChildName(...)`: exposes selected child policy name.
  - `ParseConfig(cfg json.RawMessage)`: core parser; expects array of one-key objects (policy name -> config), matching service config format.
- **Dependencies**:
  - `google.golang.org/grpc/balancer`: policy registry (`balancer.Get`) and optional `ConfigParser`.
  - `google.golang.org/grpc/serviceconfig`: config typing.
  - `encoding/json`, `fmt`.
- **Integration role**:
  - Produces config objects consumed by `Balancer.UpdateClientConnState` in `gracefulswitch.go`.
  - Enables policy fallback behavior by skipping unknown/unregistered policies until one can be built.
- **Risks/edge cases**:
  - Hard type assertion in `ChildName` (`l.(*lbConfig)`) will panic if wrong type is passed.
  - Returns first supported policy only; later entries are ignored once a match succeeds.
  - If a policy is registered but misconfigured, parse fails immediately instead of trying later candidates.
- **Study notes**:
  - This mirrors gRPC service-config policy selection semantics: ordered preference list with local support filtering.
  - Distinguish “unsupported policy” (skipped) from “supported but bad config” (error).

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/balancer/gracefulswitch/gracefulswitch.go`

- **Purpose**: Implements a balancer wrapper that can transition from one child LB policy to another without abrupt disruption.
- **Important symbols/configuration**:
  - `type Balancer`: owns lifecycle/state for `balancerCurrent` and `balancerPending`.
  - `switchTo(...)` / `SwitchTo(...)`: create new child balancer and set pending/current slots.
  - `UpdateClientConnState(...)`: auto-switches when given `*lbConfig`, then forwards unwrapped child config.
  - `swap()`: promotes pending to current, pushes cached pending state to `ClientConn`, asynchronously closes old current.
  - `type balancerWrapper`: intercepts child `ClientConn` calls; tracks child-created `SubConn`s and state.
  - Concurrency guards: `mu`, `currentMu`, and `activeGoroutines` for close/wait behavior.
- **Dependencies**:
  - gRPC balancer APIs: `balancer`, `base`, `connectivity`, `resolver`.
  - `sync`, `errors`, `fmt`.
- **Integration role**:
  - Acts as an internal orchestration layer between resolver updates and concrete LB policies.
  - Keeps old policy active while new one connects, then swaps based on connectivity/state rules.
  - Ensures `SubConn` events are routed to the owning current/pending child.
- **Risks/edge cases**:
  - Concurrency complexity is high; lock ordering (`currentMu` before `mu`) is critical to avoid races/deadlocks.
  - Stale balancer callbacks are guarded, but wrong assumptions about synchronous call ordering could break safety.
  - `builder.Build` returning `nil` is treated as illegal; fallback path resets slots and returns resolver-state error.
  - During close/switch churn, stale `SubConn` updates are intentionally dropped.
- **Study notes**:
  - Swap policy is state-driven, not purely config-driven: pending may be promoted early if current is not `READY`.
  - `balancerWrapper.UpdateState` is the key decision point; trace this first when debugging switch behavior.
  - `ResolveNow` is intentionally restricted to the latest balancer to prevent outdated policy influence.

