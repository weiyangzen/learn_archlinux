# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb_remote_balancer.go

Source group: `group-034402-eb5c413d45a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb.go`

**Purpose**
Implements the core `grpclb` balancer builder and balancer lifecycle: registration, resolver updates, fallback behavior, SubConn state aggregation, picker regeneration, and shutdown.

**Important symbols / configuration**
- `init()`: registers balancer and enables DNS SRV lookups (`dns.EnableSRVLookups = true`).
- `newLBBuilderWithFallbackTimeout()`: injectable fallback timeout (default `10s`).
- `lbBalancer` fields:
  - connection wiring: `cc`, `manualResolver`, `ccRemoteLB`.
  - mode control: `usePickFirst`, `inFallback`, `remoteBalancerConnected`, `serverListReceived`.
  - state/picker data: `subConns`, `scStates`, `backendAddrs`, `backendAddrsWithoutMetadata`, `fullServerList`, `picker`, `state`.
  - reporting/error: `clientStats`, `connErr`.
- `UpdateClientConnState()`: splits resolver output into backend vs remote LB addresses (with `grpclbstate` override), creates/tears down remote-LB channel, pushes updates to manual resolver, enters fallback when needed.
- `handleServiceConfig()`: supports `target_name` override via service config and child policy switching (`pick_first` vs RR backend behavior).

**Dependencies**
- gRPC balancer APIs (`balancer`, `base`, `connectivity`, `resolver`, `manual`).
- creds/internal APIs (`credentials.Bundle`, `internal.CredsBundleMode*`).
- grpclb proto types (`grpc_lb_v1`) and config state package.

**Integration role**
Acts as orchestrator across the package: config parsing decisions, remote balancer stream lifecycle, picker strategy selection, and fallback triggers all converge here.

**Risks**
- Concurrency-sensitive state transitions (`mu`, goroutines, callbacks) can cause subtle race/ordering bugs.
- Fallback gating (`serverListReceived`, timeout, remote connectivity) is complex; regressions can silently skew traffic behavior.
- Credentials mode split (LB vs backend) is easy to misconfigure upstream.

**Study notes**
Trace `UpdateClientConnState()` → `newRemoteBalancerCCWrapper()`/`manualResolver.UpdateState()` → `refreshSubConns()` → `updateStateAndPicker()` as the main control path.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb_config.go`

**Purpose**
Parses grpclb policy JSON and decides whether backend child policy should behave as `pick_first` or `round_robin`.

**Important symbols / configuration**
- `grpclbServiceConfig`:
  - `ChildPolicy *[]map[string]json.RawMessage`
  - `ServiceName string` (used as target override in main balancer).
- `ParseConfig()`: JSON unmarshal into `grpclbServiceConfig`.
- `childIsPickFirst()`: walks ordered child policies; first recognized of `round_robin`/`pick_first` wins.

**Dependencies**
- `serviceconfig`, `pickfirst`, `roundrobin`, `encoding/json`.

**Integration role**
Feeds `handleServiceConfig()` in `grpclb.go`; directly influences backend SubConn strategy and remote LB initial request target name.

**Risks**
- Policy selection depends on order and exact names; malformed or unexpected child policy arrays silently fall back to RR behavior.
- Pointer-based `ChildPolicy` nil handling is defensive but easy to misread during maintenance.

**Study notes**
Validate how incoming service config is generated upstream; behavior is intentionally order-sensitive.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb_picker.go`

**Purpose**
Implements runtime picking and client load stats accounting for grpclb and fallback modes.

**Important symbols / configuration**
- `rpcStats`: atomic counters + mutex-protected dropped-calls map keyed by LB token.
- `toClientStats()`: snapshot-and-reset semantics for load reporting.
- `rrPicker`: simple RR over ready subconns (fallback mode).
- `lbPicker`: two-layer RR:
  - layer 1 over full server list (including drop entries),
  - layer 2 over ready backend subconns.
- `Done` callback updates `failedToSend` / `knownReceived` stats.

**Dependencies**
- `balancer`, grpclb proto `ClientStats`, gRPC `status/codes`, `math/rand/v2`.

**Integration role**
Receives ready SubConn snapshots from `grpclb.go`; supplies picker behavior used by channel state updates and remote LB load report generation.

**Risks**
- `updateReadySCs()` assumes non-empty input (`% len(readySCs)`); callers must uphold invariant.
- Stats semantics count per pick outcome, not full RPC lifecycle; interpretation must match LB protocol expectations.

**Study notes**
Compare when `grpclb.go` chooses `newRRPicker()` vs `newLBPicker()` to understand traffic/drop behavior shifts.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb_remote_balancer.go`

**Purpose**
Manages remote grpclb control-plane channel/stream: dial, handshake, server list consumption, load report publishing, retries/backoff, and fallback transitions on failures.

**Important symbols / configuration**
- `remoteBalancerCCWrapper`: owns remote `ClientConn`, stream cancelation, watcher goroutine, backoff, and shutdown coordination.
- `newRemoteBalancerCCWrapper()`:
  - picks creds (`DialCreds` > balancer creds bundle > insecure),
  - forces `pick_first` on remote LB channel,
  - enables keepalive (`20s/10s`, permit without stream),
  - uses manual resolver target.
- `callRemoteBalancer()`:
  - `BalanceLoad` stream + init request/response handshake,
  - starts `sendLoadReport()` if interval provided,
  - then blocks on `readServerList()`.
- `processServerList()` + `refreshSubConns()` interaction drives dataplane updates.
- `watchRemoteBalancer()` handles reconnect loop, re-resolve trigger, fallback entry, and backoff reset logic.

**Dependencies**
- gRPC transport/core (`grpc`, `keepalive`, resolver, connectivity),
- protobuf (`proto`, `timestamppb`),
- metadata utilities (`internal/metadata`, `metadata`),
- backoff strategy.

**Integration role**
This is the control-plane engine for grpclb: it turns LB stream responses into backend address sets and feeds them into core balancer state.

**Risks**
- Long-lived goroutine coordination (`done`, `streamCancel`, `wg`) is subtle; shutdown/restart leaks are a maintenance hotspot.
- On stream errors, fallback and re-resolve are immediate; misbehavior here can cause flapping.
- Uses insecure creds if none configured, which may be surprising in some deployments.

**Study notes**
Read with `grpclb.go` lock discipline in mind; many callbacks re-enter `lb.mu` and call `refreshSubConns()`.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/balancer/grpclb/grpclb_util.go`

**Purpose**
Provides a `balancer.ClientConn` wrapper that caches shutting-down SubConns for 10 seconds to reduce churn during address/mode transitions.

**Important symbols / configuration**
- `subConnCacheTime = 10s`.
- `lbCacheClientConn`:
  - `subConnCache map[address]*subConnCacheEntry`,
  - `subConnToAddr map[subconn]address`.
- `NewSubConn()`:
  - requires exactly one address,
  - reuses cached SubConn if pending deletion (cancels timer),
  - otherwise creates wrapped `lbCacheSubConn`.
- `lbCacheSubConn.Shutdown()`:
  - defers real shutdown via timer,
  - supports cancellation race handling via `abortDeleting`.
- `UpdateState()`: wraps picker so returned SubConn is unwrapped before handing to gRPC internals.

**Dependencies**
- `balancer`, `resolver`, `time`, `sync`.

**Integration role**
Inserted in `lbBuilder.Build()` as `newLBCacheClientConn(cc)`; mainly affects RR mode SubConn churn and picker interop.

**Risks**
- Address key strips attributes; correctness depends on attribute-insensitive identity in this context.
- Timer/cancel race logic is correct-by-construction but easy to break if modified.
- Picker wrapping/unwrapping must stay consistent with all picker implementations.

**Study notes**
Focus on how caching interacts with `refreshSubConns()` and state regeneration; cache can suppress expected state-change events.

