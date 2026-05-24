# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/stats/handlers.go

Source group: `group-034473-ec13bed8fb25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/stats/handlers.go`

- **Purpose**
  - Defines the stats handler contract for gRPC connection-level and RPC-level instrumentation hooks.
  - Establishes how contextual tagging and event handling are wired (`Tag*` then `Handle*` lifecycle).

- **Important symbols / configuration**
  - `ConnTagInfo`: carries `RemoteAddr`, `LocalAddr` for connection tagging.
  - `RPCTagInfo`: carries `FullMethodName`, `FailFast` (client-only), `NameResolutionDelay` (client-only).
  - `Handler` interface:
    - `TagRPC(ctx, *RPCTagInfo) context.Context`
    - `HandleRPC(ctx, RPCStats)`
    - `TagConn(ctx, *ConnTagInfo) context.Context`
    - `HandleConn(ctx, ConnStats)`
  - Key behavior nuance: `TagConn` context propagation differs by side:
    - Server: returned conn context influences future `HandleRPC` calls on that conn.
    - Client: returned conn context does **not** become RPC context.

- **Dependencies**
  - Standard: `context`, `net`.
  - Internal type coupling: relies on `RPCStats` and `ConnStats` interfaces from `stats.go`.

- **Integration role**
  - Serves as extension boundary for observability plugins (metrics/tracing/logging) in vendored gRPC.
  - Downstream code implements `Handler` and receives typed events emitted from transport/RPC lifecycle.

- **Risks / gotchas**
  - Misunderstanding client/server context propagation can silently drop correlation data.
  - `FailFast`/`NameResolutionDelay` invalid on server side; handlers must branch on side.
  - Context mutation assumptions can cause data races if handler stores mutable values unsafely.

- **Study notes**
  - Read alongside event structs in `stats.go` to map which `RPCStats` arrive and in what order.
  - For handler implementations, document side-specific assumptions explicitly.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/stats/metrics.go`

- **Purpose**
  - Provides immutable-style set operations for metric-name selection in stats/metrics plumbing.

- **Important symbols / configuration**
  - `MetricSet` with internal `map[string]bool`.
  - Constructors/operations:
    - `NewMetricSet(metricNames ...string)`
    - `Metrics()` (returns underlying map; documented read-only contract)
    - `Add(...)`, `Join(...)`, `Remove(...)` (all return new copies).
  - `Join` uses `maps.Copy` (Go stdlib package `maps`).

- **Dependencies**
  - Standard package: `maps` (requires modern Go toolchain support where `maps` exists).
  - No direct external dependencies in this file.

- **Integration role**
  - Acts as reusable metric-selection primitive for gRPC components that need configurable metric enablement.
  - Supports composition (`Join`) for merging default and caller-specified metric groups.

- **Risks / gotchas**
  - `Metrics()` exposes internal map directly; immutability is by convention, not enforced.
  - `Join(metrics *MetricSet)` will panic if `metrics` is `nil` (dereference of `metrics.metrics`).
  - Boolean map values are effectively set-membership flags; code should ignore value semantics.

- **Study notes**
  - Treat returned maps as read-only in all consumers.
  - Consider nil-guard wrappers at call sites if dynamic metric sets are possible.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/stats/stats.go`

- **Purpose**
  - Defines the core stats event model for gRPC RPC/connection lifecycle and deprecated tag/trace helpers.
  - Declares experimental monitoring API surface (`RPCStats`, `ConnStats`, concrete event structs).

- **Important symbols / configuration**
  - Marker interfaces:
    - `RPCStats` (`isRPCStats()`, `IsClient()`)
    - `ConnStats` (`isConnStats()`, `IsClient()`)
  - RPC events:
    - `Begin`, `DelayedPickComplete` (`PickerUpdated` deprecated alias),
    - `InPayload`, `InHeader`, `InTrailer`,
    - `OutPayload`, `OutHeader`, `OutTrailer` (`WireLength` deprecated/unused),
    - `End` (`Trailer` deprecated in favor of `InTrailer`).
  - Connection events: `ConnBegin`, `ConnEnd`.
  - Deprecated metadata helpers:
    - `SetTags`/`Tags` for `grpc-tags-bin`
    - `SetTrace`/`Trace` for `grpc-trace-bin`
  - Side-specific field validity is explicitly documented across structs.

- **Dependencies**
  - Standard: `context`, `net`, `time`.
  - gRPC dependency: `google.golang.org/grpc/metadata`.

- **Integration role**
  - Central typed payloads consumed by `Handler.HandleRPC` and `Handler.HandleConn`.
  - Provides enough transport/RPC metadata for observability sinks (latency, payload sizes, headers/trailers, errors).

- **Risks / gotchas**
  - Many fields are side-conditional; consumers must validate `IsClient()` before reading side-specific fields.
  - Payload objects may be mutated after callback; handlers needing retention must copy.
  - Deprecated APIs/events remain present; mixing old/new fields can create double-counting or stale logic.
  - `SetTags`/`SetTrace` append stringified bytes into metadata; binary handling assumptions may be fragile if callers expect strict typed transport semantics.

- **Study notes**
  - Build event-order expectations per side (comments highlight key ordering points like `InHeader` vs `Begin`).
  - Audit handler code for deprecated field usage (`PickerUpdated`, `End.Trailer`, `OutTrailer.WireLength`, tags/trace helpers).
  - For latency calculations, prefer `Begin.BeginTime` + `End.EndTime`; ensure clock source consistency.

