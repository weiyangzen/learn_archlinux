# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/semconv/client.go

Source group: `group-027868-e73a2960e005`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `client.go` (`.../internal/semconv/client.go`)

**Purpose**
- Generated OpenTelemetry HTTP client semantic-convention adapter.
- Builds trace/metric attributes, maps HTTP status to span status, and records client-side HTTP metrics.

**Important symbols / configuration**
- `type HTTPClient`: holds `requestBodySize` and `requestDuration` instruments (`httpconv` wrappers).
- `NewHTTPClient(meter)`: creates instruments; duration histogram uses explicit buckets: `0.005 ... 10` seconds.
- `Status(code)`: client rule: `>=400` is `codes.Error`; invalid (`<100` or `>=600`) returns error with message.
- `RequestTraceAttrs(req)`: emits method, URL (with credentials stripped/restored), server address/port, protocol attrs.
- `ResponseTraceAttrs(resp)`: emits `http.response.status_code`; sets `error.type` to status code string for error codes.
- `MetricAttributes(...)` / `MetricOptions(...)` / `RecordMetrics(...)`: assemble metric label set and record body size + duration.
- `isErrorStatusCode(code)`: treats `<100` and `>=400` as error.

**Dependencies**
- Stdlib: `net/http`, `strings`, `strconv`, `slices`, `context`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers from same package: `SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`, pooled `metricRecordOptionPool`.

**Integration role**
- Used by `otelhttp` client instrumentation path to keep emitted attributes/metrics aligned with semconv v1.40.0 and shared template behavior.

**Risks / edge cases**
- Mutates `req.URL.User` temporarily; restores afterward, but still assumes request object is safe to touch in this path.
- Uses `req.Header.Get("Host")` fallback (non-standard; host is normally `req.Host`), so host extraction depends on caller/request shape.
- Unknown/empty method defaults to GET semantic attr, with original method optionally captured.
- Error semantics differ from server side (4xx marked error for client spans by design).

**Study notes**
- Compare with server-side `Status` and attribute sets to understand client/server semantic differences.
- Follow helper functions in `util.go` for host/port/protocol normalization behavior.

---

### `gen.go` (`.../internal/semconv/gen.go`)

**Purpose**
- Source-generation directive file for this package.

**Important symbols / configuration**
- `//go:generate gotmpl ...` commands generate:
  - `bench_test.go`, `common_test.go`
  - `server.go`, `server_test.go`
  - `client.go`, `client_test.go`
  - `httpconvtest_test.go`
  - `util.go`, `util_test.go`
- Template source root: `internal/shared/semconv/*.tmpl`.
- Injected template data includes package import path for `otelhttp`.

**Dependencies**
- Build tool dependency on `gotmpl`.
- Relies on shared template files in upstream contrib tree layout.

**Integration role**
- Ensures vendored semconv logic stays synchronized with shared template definitions across instrumentations.

**Risks / edge cases**
- Manual edits to generated files will be lost.
- Generation requires exact relative paths; repo layout drift can break regeneration.

**Study notes**
- Any behavioral change should usually happen in template sources, not generated outputs.

---

### `server.go` (`.../internal/semconv/server.go`)

**Purpose**
- Generated OpenTelemetry HTTP server semantic-convention adapter.
- Computes server-side trace attributes/status and records request/response metrics.

**Important symbols / configuration**
- `type HTTPServer`: wraps three histograms (`request body size`, `response body size`, `request duration`).
- `NewHTTPServer(meter)`: creates instruments; request duration uses explicit buckets `0.005 ... 10` seconds.
- `Status(code)`: server rule: only `>=500` (or invalid code) is `codes.Error`; 4xx not error.
- `RequestTraceAttrs(server, req, opts)`: emits server/method/scheme plus optional port, peer address/port, user-agent, client address, URL path, protocol attrs, route.
- `RequestTraceAttrsOpts.HTTPClientIP`: explicit override for client IP.
- `ResponseTelemetry` + `ResponseTraceAttrs(...)`: optional response/request byte and status attrs.
- `NetworkTransportAttr(network)`: maps Go network names to semconv transport enum.
- `MetricAttributes(...)` and `RecordMetrics(...)`: build attribute set and record histograms; uses pooled `[]metric.RecordOption`.

**Dependencies**
- Stdlib: `net/http`, `strings`, `slices`, `sync`, `time`, `context`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers in `util.go`: host/port parsing, route/protocol parsing, method normalization, duration conversion.

**Integration role**
- Core semantic mapping layer for `otelhttp` server instrumentation, bridging incoming `http.Request` and telemetry pipelines (traces + metrics).

**Risks / edge cases**
- `X-Forwarded-For` trust model is simplistic (first token only, no trimming/validation).
- Route extraction depends on `req.Pattern`; availability varies by Go mux/router behavior.
- `RecordMetrics` appends to pooled slice and resets manually; correctness depends on strict reuse discipline.
- Host/port behavior depends on `SplitHostPort` parsing and `requiredHTTPPort` default-port suppression.

**Study notes**
- Critical difference vs client: span error policy (`5xx` only).
- Read together with `util.go` for normalization decisions that affect cardinality.

---

### `util.go` (`.../internal/semconv/util.go`)

**Purpose**
- Shared generated utility functions/constants for semconv client/server code.

**Important symbols / configuration**
- `SplitHostPort(hostport)`: tolerant parser returning `(host, port)` with sentinel `port=-1` when absent/invalid.
- `requiredHTTPPort(https, port)`: only returns non-default ports (`!=80/443`).
- `serverClientIP(xForwardedFor)`: returns substring before first comma.
- `httpRoute(pattern)`: returns path segment beginning at first `/`.
- `netProtocol(proto)`: splits `"NAME/version"` and normalizes protocol names (`HTTP`, `QUIC`, `SPDY` special-cased).
- `methodLookup`: canonical mapping of stdlib HTTP methods to semconv attrs.
- `standardizeHTTPMethod(method)`: uppercase known methods; unknown -> `"_OTHER"` (controls metric cardinality).
- `durationToSeconds(d)`: high-precision float conversion.
- `handleErr(err)`: forwards instrument-creation errors to `otel.Handle`.

**Dependencies**
- Stdlib: `net`, `net/http`, `strconv`, `strings`, `time`.
- OTel: `otel`, `attribute`, `semconv/v1.40.0`.

**Integration role**
- Normalization layer reused by both `client.go` and `server.go`; central for attribute consistency and low-cardinality metrics.

**Risks / edge cases**
- No whitespace trimming in `serverClientIP`; forwarded header values may include leading spaces.
- `SplitHostPort` returns empty host on parse failure, which can propagate as empty `server.address`.
- `httpRoute` assumes pattern contains `/`; non-standard patterns become empty route.

**Study notes**
- This file explains most semantic normalization choices; treat it as the reference when validating emitted attribute values/cardinality.

