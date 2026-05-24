# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stats/handlers.go

Source group: `group-037741-f6322de641a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stats/handlers.go`

**Purpose**
Defines the `stats.Handler` contract and tag-info structs used by gRPC to let instrumentation code attach context and consume RPC/connection lifecycle stats.

**Important symbols / configuration**
- `type ConnTagInfo`:
  - `RemoteAddr net.Addr`
  - `LocalAddr net.Addr`
- `type RPCTagInfo`:
  - `FullMethodName string`
  - `FailFast bool` (client-only meaningful)
  - `NameResolutionDelay bool` (client-only meaningful)
- `type Handler interface`:
  - `TagRPC(ctx, *RPCTagInfo) context.Context`
  - `HandleRPC(ctx, RPCStats)`
  - `TagConn(ctx, *ConnTagInfo) context.Context`
  - `HandleConn(ctx, ConnStats)`

**Dependencies**
- Standard library only here: `context`, `net`.
- Type coupling to this package’s `RPCStats` / `ConnStats` interfaces (defined in `stats.go`).

**Integration role**
- This is the extension point for observability plugins (metrics/tracing/logging).
- Context propagation semantics are explicit:
  - `TagRPC` output context drives that RPC’s subsequent stats handling.
  - `TagConn` output context affects conn stats and server-side RPC stats on that conn, but not client-side RPC contexts.

**Risks / caveats**
- Side-specific fields (`FailFast`, `NameResolutionDelay`) can be misread if handler doesn’t check client/server side.
- Incorrect assumptions about context derivation (especially client-side `TagConn`) can cause missing correlation data.
- Handlers must treat `RPCStats`/`ConnStats` variants defensively (type switches).

**Study notes**
- This file defines API boundaries, not behavior.
- To understand runtime event ordering, pair with `stats.go` event types and where gRPC invokes handler hooks.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stats/metrics.go`

**Purpose**
Introduces `MetricSet`, an effectively immutable set abstraction for named metrics with copy-on-write operations.

**Important symbols / configuration**
- `type MetricSet struct { metrics map[string]bool }`
- Constructors/ops:
  - `NewMetricSet(metricNames ...string) *MetricSet`
  - `Metrics() map[string]bool` (documented read-only view)
  - `Add(metricNames ...string) *MetricSet`
  - `Join(metrics *MetricSet) *MetricSet`
  - `Remove(metricNames ...string) *MetricSet`

**Dependencies**
- Uses Go stdlib `maps` package (`maps.Copy`) for map merge.

**Integration role**
- Likely used by gRPC instrumentation config paths to select/compose enabled metrics without mutating shared baseline sets.
- Supports layering defaults + overrides (`Join`, `Add`, `Remove`).

**Risks / caveats**
- `Metrics()` returns internal map directly; immutability is by convention, not enforced. External mutation can violate assumptions.
- Methods don’t nil-guard receiver/argument (`m *MetricSet`, `metrics *MetricSet`), so nil misuse can panic.
- `map[string]bool` is used as a set; values are not semantically meaningful beyond existence.

**Study notes**
- This is a small utility type with API-level immutability semantics.
- Track call sites to confirm whether consumers honor read-only contract from `Metrics()`.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/stats/stats.go`

**Purpose**
Defines the core gRPC stats event model (RPC + connection lifecycle structs/interfaces) and legacy tag/trace helper APIs.

**Important symbols / configuration**
- Package contract:
  - “monitoring purpose only,” fields read-only, APIs experimental.
- RPC event interface:
  - `type RPCStats interface { isRPCStats(); IsClient() bool }`
- RPC event structs:
  - `Begin`, `DelayedPickComplete` (`PickerUpdated` deprecated alias),
  - `InPayload`, `InHeader`, `InTrailer`,
  - `OutPayload`, `OutHeader`, `OutTrailer` (with deprecated `WireLength` note),
  - `End` (contains `Error`, deprecated `Trailer` field).
- Conn event interface/types:
  - `ConnStats`, `ConnBegin`, `ConnEnd`.
- Deprecated context helpers:
  - `SetTags` / `Tags` via `grpc-tags-bin`
  - `SetTrace` / `Trace` via `grpc-trace-bin`
  - Guidance says use metadata headers directly instead.

**Dependencies**
- Stdlib: `context`, `net`, `time`.
- gRPC package: `google.golang.org/grpc/metadata`.

**Integration role**
- Provides the concrete payload passed into `Handler.HandleRPC` / `HandleConn`.
- Encodes client/server split in each event (`Client bool`, `IsClient()` methods).
- Carries metadata and payload size/timing signals used by telemetry backends.
- Deprecated helpers still bridge older tag/trace propagation mechanisms.

**Risks / caveats**
- Event ordering differs by side and event type (comments hint ordering; consumers must not assume uniform sequence).
- Some fields are side-conditional (`FullMethod`, `Trailer`, addr fields); reading them unconditionally is incorrect.
- Payload object (`Payload any`) may be mutated after callback returns; handlers must copy if retaining data.
- Deprecated fields/types/helpers remain present and may lead to mixed old/new instrumentation usage.
- Converting binary tag/trace bytes through `string` in metadata helpers is legacy behavior; modern metadata handling is preferred.

**Study notes**
- This file is schema + compatibility surface, not dispatch logic.
- For accurate instrumentation semantics, correlate with gRPC internals that emit these structs and with `handlers.go` context/tag behavior.

