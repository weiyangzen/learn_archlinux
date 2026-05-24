# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/tracing/helpers.go

Source group: `group-033199-41b620225ebc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/tracing/helpers.go`

**Purpose**
- Converts arbitrary Go values into OpenTelemetry `attribute.KeyValue` with best-effort type preservation for trace/log attributes.

**Important symbols/configuration**
- `keyValue(k string, v any) attribute.KeyValue`: central conversion helper.
- Handles explicit scalar/slice cases: `bool`, `[]bool`, `int`/`[]int`, `int8/16/32/64` and slices, `float64` and slice, `string` and slice.
- `nil` is encoded as string `"<nil>"`.
- Fallback order: `fmt.Stringer` -> `json.Marshal(v)` -> `fmt.Sprintf("%v", v)`.

**Dependencies**
- `go.opentelemetry.io/otel/attribute` for typed attribute constructors.
- `encoding/json` and `fmt` for fallback serialization.

**Integration role**
- Shared low-level utility used by higher-level tracing/log bridges (`Attribute(...)` wrapper in `tracing.go`, log field conversion in `log.go`).

**Risks**
- Non-deterministic map iteration and JSON field ordering may reduce attribute stability for some values.
- Large/complex objects can produce oversized string attributes (cost/noise in telemetry backends).
- Precision/typing asymmetry: only `float64` explicitly supported (not `float32` as numeric type unless marshaled/stringified).
- `[]int8`/`[]int16` are promoted to `[]int`; `[]int32` to `[]int64`, which is intentional but loses original bit-width semantics.

**Study notes**
- This helper is effectively the package’s type normalization boundary before data enters OTel APIs.
- Good place to inspect if attribute cardinality/size issues appear in traces.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/tracing/log.go`

**Purpose**
- Implements a log hook that forwards log entries into the currently active OpenTelemetry span as span events.

**Important symbols/configuration**
- `allLevels`: includes panic/fatal/error/warn/info/debug/trace.
- `LogrusHook`:
  - `Levels()`: subscribes to all levels in `allLevels`.
  - `Fire(entry *log.Entry)`: adds span event only when span exists, is recording, and has valid span context.
- `logrusDataToAttrs(data map[string]any)`: converts structured log fields with `keyValue`.

**Dependencies**
- `github.com/containerd/log` (`Entry`, `Level`) as log API.
- `go.opentelemetry.io/otel/trace` and `attribute` for event emission.

**Integration role**
- Correlates logs with traces by attaching log message, level, timestamp, and structured fields as span events.
- Relies on `entry.Context` containing propagated span context.

**Risks**
- If log context is missing or detached, hook is a no-op and correlation is lost.
- Adds one event per log entry; high-volume logging can inflate span/event volume and backend costs.
- Attribute key collisions (e.g., user field named `level`) can coexist with explicitly added `"level"` attribute, potentially causing ambiguity in downstream consumers.

**Study notes**
- Behavior is intentionally fail-safe: always returns `nil`, never blocks logging pipeline due to tracing.
- Event name is `entry.Message`; structured fields are attributes, not separate events.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/tracing/tracing.go`

**Purpose**
- Provides a thin containerd-facing wrapper over OpenTelemetry span operations, startup options, naming helpers, and HTTP client instrumentation.

**Important symbols/configuration**
- `StartConfig` + `SpanOpt`: extensible span-start option pattern.
- `WithAttribute(k, v)`: appends `trace.WithAttributes(Attribute(k, v))` to span-start options.
- `UpdateHTTPClient(client, name)`: wraps transport with `otelhttp.NewTransport` and forces a fixed span name via formatter.
- `StartSpan(ctx, opName, opts...)`:
  - Uses global tracer by default.
  - If parent span in context is valid, uses parent’s tracer provider for continuity.
  - Returns wrapped `*Span`.
- `Span` wrapper methods: `End`, `AddEvent`, `RecordError`, `SetStatus`, `SetAttributes`.
- Naming and attribute helpers:
  - `Name(names ...string)` joins with `"."`.
  - `Attribute(k, v)` delegates to `keyValue`.
- `HTTPStatusCodeAttributes(code int)` returns both:
  - `http.response.status_code` (current semantic convention),
  - `http.status_code` (deprecated legacy compatibility).

**Dependencies**
- OTel core packages: `otel`, `trace`, `attribute`, `codes`.
- OTel HTTP instrumentation: `go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp`.
- Standard `context`, `net/http`, `strings`.

**Integration role**
- Central package API used by containerd/moby code to create spans consistently and reduce direct OTel coupling.
- Bridges semantic convention migration by emitting both old/new HTTP status attributes.

**Risks**
- `UpdateHTTPClient` overwrites `client.Transport` (intended) and may hide custom wrapping order concerns if callers also instrument transports.
- `SpanFromContext` always returns a wrapper; underlying span may be non-recording/no-op, so callers must not assume active recording.
- `Name(...)` does no sanitization; empty segments can create awkward span names.
- Dual HTTP status attributes can increase duplication until legacy key is retired.

**Study notes**
- Tracer-provider inheritance in `StartSpan` is key for multi-provider setups; avoids accidental use of wrong/global provider.
- Wrapper keeps call sites stable while OTel conventions evolve.

