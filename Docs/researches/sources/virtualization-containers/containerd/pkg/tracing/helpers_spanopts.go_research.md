# Research: sources/virtualization-containers/containerd/pkg/tracing/helpers_spanopts.go

Source group: `group-028554-4acceb368148`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `helpers.go`

**Purpose**
Normalizes arbitrary Go values (`any`) into OpenTelemetry `attribute.KeyValue` for tracing fields.

**Important symbols / behavior**
- `keyValue(k string, v any) attribute.KeyValue`
- Handles typed fast paths for:
  - Scalars: `bool`, `int`, `int8/16/32/64`, `float64`, `string`
  - Slices: `[]bool`, `[]int`, `[]int8/16/32/64`, `[]float64`, `[]string`
- `nil` becomes string `"<nil>"`.
- For unknown types:
  1. `fmt.Stringer` -> `String()`
  2. `json.Marshal(v)` -> JSON string attribute
  3. fallback `fmt.Sprintf("%v", v)`

**Dependencies**
- Stdlib: `encoding/json`, `fmt`
- OTel: `go.opentelemetry.io/otel/attribute`

**Integration role**
Core conversion utility used by higher-level tracing/log helpers to avoid repetitive type handling.

**Risks / caveats**
- Numeric mappings are asymmetric (`int32` mapped to `Int64`, `int16` to `Int`), which may surprise consumers.
- Unsupported numeric families (`uint*`, `float32`) fall back to string/JSON, reducing queryability.
- JSON marshal path can allocate and potentially expose large/sensitive payloads.

**Study notes**
- This function effectively defines attribute typing policy for the package; downstream telemetry semantics depend on it.

---

## `helpers_spanopts.go`

**Purpose**
Provides a span option to attach containerd namespace from context to newly started spans.

**Important symbols / behavior**
- `WithNamespace(ctx context.Context) SpanOpt`
- Reads namespace via `namespaces.NamespaceRequired(ctx)`.
- Best-effort behavior: if lookup fails, no attribute is added.
- Adds attribute via `trace.WithAttributes(Attribute("namespace", ns))`.

**Dependencies**
- `context`
- containerd namespaces pkg: `github.com/containerd/containerd/v2/pkg/namespaces`
- OTel trace options

**Integration role**
Composable `SpanOpt` used with `StartSpan(...)` to enrich span metadata with tenancy/scope info.

**Risks / caveats**
- Silent no-op on missing namespace may hide instrumentation gaps.
- Uses fixed key `"namespace"` (not semconv key), so conventions are package-defined.

**Study notes**
- Pattern matches `WithAttribute`: option mutates `StartConfig.spanOpts`.

---

## `log.go`

**Purpose**
Bridges containerd logging events into active OpenTelemetry spans via a hook.

**Important symbols / behavior**
- `allLevels`: includes panic through trace; hook receives all log levels.
- `HookOpt`, `WithTraceIDField(enabled bool)`: configurable injection of `trace_id` into log entry fields.
- `LogrusHook`:
  - `Levels()` returns `allLevels`.
  - `Fire(entry *log.Entry)`:
    - Gets span from `entry.Context`.
    - No-op if span missing or span context invalid.
    - Optionally injects `entry.Data["trace_id"]`.
    - Only adds span event if `span.IsRecording()`.
    - Event includes message, converted log fields, `level`, and original log timestamp.
- `logrusDataToAttrs`: converts log field map with `keyValue`.

**Dependencies**
- containerd log wrapper: `github.com/containerd/log`
- OTel: `attribute`, `trace`
- Internal helper: `keyValue`

**Integration role**
Enables trace-log correlation and timeline enrichment without changing call sites that already emit logs with context.

**Risks / caveats**
- Mutates log entry data (`trace_id`), which could conflict with existing field conventions.
- Field map iteration order is nondeterministic; attribute order is unstable (usually fine semantically).
- Capturing all fields into tracing events may increase telemetry volume or leak sensitive values.

**Study notes**
- Trace ID can be injected even when span is valid-but-not-recording; event creation is gated later by `IsRecording()`.

---

## `log_test.go`

**Purpose**
Validates `LogrusHook` trace ID field injection behavior across key conditions.

**Important symbols / behavior**
- Constants/fixtures:
  - `expectedTraceIDStr = "0102030405060708090a0b0c0d0e0f10"`
  - deterministic `testTraceID`, `testSpanID`
- `TestLogrusHookTraceID` table cases:
  - option enabled + span present -> field injected
  - option disabled + span present -> not injected
  - option enabled + no span -> not injected
- Uses `trace.ContextWithSpanContext` and `trace.NewSpanContext` to build context.

**Dependencies**
- `testing`, `context`
- `github.com/containerd/log`
- `github.com/stretchr/testify/assert`
- OTel trace types

**Integration role**
Regression guard for optional log enrichment path in `Fire`.

**Risks / caveats**
- Does not assert event emission (`AddEvent`) or non-recording span behavior.
- Does not cover invalid span context edge case explicitly.

**Study notes**
- Test scope is intentionally narrow: verifies data mutation, not full tracing side effects.

---

## `tracing.go`

**Purpose**
Primary tracing facade for containerd package: span start/wrapping, attribute helpers, name formatting, HTTP client instrumentation.

**Important symbols / configuration**
- `StartConfig` with `spanOpts []trace.SpanStartOption`
- `SpanOpt` functional option pattern.
- `WithAttribute(k, v)` -> appends attribute option.
- `UpdateHTTPClient(client, name)`:
  - wraps client transport with `otelhttp.NewTransport`
  - forces span name formatter to constant `name`
- `StartSpan(ctx, opName, opts...)`:
  - builds config from opts
  - default tracer: `otel.Tracer("")`
  - if parent span in ctx is valid, reuse its tracer provider
  - starts span and returns wrapped `*Span`
- `Span` wrapper methods: `End`, `AddEvent`, `RecordError`, `SetStatus`, `SetAttributes`
- Utilities:
  - `Name(names...)` joins with `"."`
  - `Attribute(k,v)` delegates to `keyValue`
  - `HTTPStatusCodeAttributes(code)` returns both new and deprecated HTTP status keys

**Dependencies**
- Stdlib: `context`, `net/http`, `strings`
- OTel core: `otel`, `attribute`, `codes`, `trace`
- OTel HTTP instrumentation: `otelhttp`

**Integration role**
Central API surface used by containerd components to:
- start and annotate spans consistently,
- instrument outbound HTTP,
- preserve compatibility with evolving semconv keys.

**Risks / caveats**
- `UpdateHTTPClient` overwrites `client.Transport`; must ensure existing transport settings are preserved through wrapping.
- Constant span naming in HTTP transport may reduce per-request cardinality/detail if overused.
- Wrapper `Span` assumes non-nil underlying span from OTel context; behavior depends on OTel no-op span semantics.
- Dual status code attributes are useful for compatibility but duplicate data.

**Study notes**
- Tracer-provider inheritance from parent context is an important multi-provider correctness detail.
- `HTTPStatusCodeAttributes` indicates active migration window across semantic convention versions.

