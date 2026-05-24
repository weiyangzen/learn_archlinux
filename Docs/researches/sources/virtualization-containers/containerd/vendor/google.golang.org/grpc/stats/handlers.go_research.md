# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stats/handlers.go

Source group: `group-029258-08203f9b15f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stats/handlers.go`

- **Purpose**: Defines the stats handler contract used by gRPC to tag contexts and consume connection/RPC lifecycle events.
- **Important symbols/configuration**:
  - `ConnTagInfo`: carries `RemoteAddr`/`LocalAddr` for connection tagging.
  - `RPCTagInfo`: carries `FullMethodName`, `FailFast` (client-only), `NameResolutionDelay` (client-only).
  - `Handler` interface:
    - `TagRPC(ctx, *RPCTagInfo) context.Context`
    - `HandleRPC(ctx, RPCStats)`
    - `TagConn(ctx, *ConnTagInfo) context.Context`
    - `HandleConn(ctx, ConnStats)`
  - Context-derivation behavior is explicitly asymmetric for client vs server in `TagConn` comments.
- **Dependencies**: `context`, `net`, and package-local `RPCStats`/`ConnStats` types (from `stats.go`).
- **Integration role**: This is the extension boundary for observability/telemetry plugins; gRPC internals call these hooks during transport and RPC processing.
- **Risks**:
  - Misunderstanding context propagation rules (especially `TagConn` client/server differences) can break correlation logic.
  - Client-only fields in `RPCTagInfo` may be incorrectly assumed valid on server side.
- **Study notes**:
  - Read this together with event structs in `stats.go` to map handler callbacks to concrete event payloads.
  - Treat comments as normative behavior documentation for hook timing and context lineage.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stats/metrics.go`

- **Purpose**: Provides an immutable-style metric-name set abstraction for configuring which metrics should be recorded.
- **Important symbols/configuration**:
  - `MetricSet{metrics map[string]bool}` backing store.
  - `NewMetricSet(metricNames...)` constructor.
  - `Metrics()` exposes internal map as read-only by convention.
  - `Add(...)`, `Remove(...)`, `Join(...)` return new `MetricSet` copies (non-mutating API style).
  - `Join` uses `maps.Copy` (Go stdlib `maps` package).
- **Dependencies**: `maps` package; no external runtime dependencies.
- **Integration role**: Configuration helper likely consumed by higher-level stats/metrics plumbing to build inclusion sets.
- **Risks**:
  - `Metrics()` returns the actual map, so “read-only” is contract-based, not enforced; callers can mutate and violate immutability assumptions.
  - Nil receiver usage is not guarded; calling methods on `nil *MetricSet` would panic.
- **Study notes**:
  - Immutability is implemented via copy-on-write in `Add/Remove/Join`, useful for safe sharing when callers respect the `Metrics()` contract.
  - Check downstream usage to see whether map mutation is avoided in practice.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/stats/stats.go`

- **Purpose**: Core event model for gRPC stats: defines RPC/connection event interfaces, concrete event payload structs, and legacy metadata helper APIs.
- **Important symbols/configuration**:
  - Interfaces:
    - `RPCStats` (`isRPCStats()`, `IsClient()`)
    - `ConnStats` (`isConnStats()`, `IsClient()`)
  - RPC event structs: `Begin`, `DelayedPickComplete` (`PickerUpdated` deprecated alias), `InPayload`, `InHeader`, `InTrailer`, `OutPayload`, `OutHeader`, `OutTrailer`, `End`.
  - Connection event structs: `ConnBegin`, `ConnEnd`.
  - Deprecated helpers:
    - `SetTags` / `Tags` for `grpc-tags-bin`
    - `SetTrace` / `Trace` for `grpc-trace-bin`
    - Guidance now prefers direct metadata headers.
  - Package-level note: APIs are marked **experimental**.
- **Dependencies**: `context`, `net`, `time`, and `google.golang.org/grpc/metadata`.
- **Integration role**:
  - Supplies concrete payload types delivered to `Handler.HandleRPC/HandleConn`.
  - Defines client/server semantics per event via `Client` flags and field-validity comments.
  - Bridges older tag/trace APIs to metadata transport headers.
- **Risks**:
  - Multiple deprecated elements (`PickerUpdated`, `OutTrailer.WireLength`, `End.Trailer`, tag/trace helpers) indicate migration surface and potential future removals.
  - Payload objects may be mutated after callback (`InPayload`/`OutPayload` comments), so retaining references without copying is unsafe.
  - Field validity depends on side (`Client` true/false); incorrect assumptions can produce wrong telemetry.
- **Study notes**:
  - Event ordering hints are embedded in comments (`InHeader` vs `Begin`, client `OutHeader` after `Begin`), useful for reconstructing lifecycle timelines.
  - For modern code, prefer metadata APIs directly over deprecated trace/tag wrappers.

