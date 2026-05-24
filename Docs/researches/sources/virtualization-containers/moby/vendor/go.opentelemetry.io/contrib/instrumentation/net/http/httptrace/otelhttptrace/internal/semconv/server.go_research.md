# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/internal/semconv/server.go

Source group: `group-034128-2b573a89f8f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/internal/semconv/client.go`
- **Purpose**: Generated OpenTelemetry HTTP client semantic-convention adapter. Builds trace attrs, metric attrs/options, span status mapping, and records request-size/duration metrics.
- **Important symbols/config**:
  - `type HTTPClient` holds `httpconv` instruments: `ClientRequestBodySize`, `ClientRequestDuration`.
  - `NewHTTPClient(meter)` initializes instruments; duration histogram uses explicit buckets `0.005..10` seconds.
  - `Status(code)` marks `<100 || >=600` and `>=400` as `codes.Error`; otherwise `codes.Unset`.
  - `RequestTraceAttrs(req)` emits method/original method, `url.full` (userinfo stripped), `server.address`/optional `server.port`, protocol attrs.
  - `ResponseTraceAttrs(resp)` emits `http.response.status_code`; adds `error.type=<status>` for error status.
  - `MetricAttributes(...)` and `MetricOptions(...)` build shared metric attribute sets.
  - `RecordMetrics(...)` records request size + duration using pooled record options.
- **Dependencies**:
  - Go stdlib: `net/http`, `strconv`, `strings`, `slices`, `context`, `fmt`.
  - OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
  - Local helpers from `util.go`: `SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`, `metricRecordOptionPool`.
- **Integration role**: Internal semconv layer consumed by `otelhttptrace` instrumentation so emitted client telemetry matches OTel semantic conventions and metric schema.
- **Risks/edge cases**:
  - Mutates `req.URL.User` temporarily to redact credentials; safe in single-threaded request use but still in-place mutation.
  - `MetricAttributes` uses `slices.Grow(additionalAttributes, ...)` then `append`; caller may observe appended attrs if backing array reused.
  - `Status` treats all 4xx as span error (client semantics), which may differ from some app expectations.
  - `isErrorStatusCode` treats `<100` as error; defensive but may surface malformed status propagation.
- **Study notes**:
  - Compare `method()` vs `standardizeHTTPMethod()` behavior: trace keeps original via `http.request.method_original`; metrics collapse unknowns to `_OTHER`.
  - Client metric schema includes `url.scheme` via `scheme(req)`, unlike some older semconv variants.

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/internal/semconv/gen.go`
- **Purpose**: Codegen manifest (`go:generate`) for semconv package files/tests from shared templates.
- **Important symbols/config**:
  - Multiple `gotmpl` directives generate `bench_test.go`, `common_test.go`, `server.go`, `client.go`, `util.go`, and related tests.
  - Template roots are under `internal/shared/semconv/*.tmpl` via deep relative paths.
  - `--data` injects package paths; notably client/server templates use `pkg=.../net/http/otelhttp` while this package path is `.../httptrace/otelhttptrace`.
- **Dependencies**:
  - Requires `gotmpl` tool and template files in contrib tree.
- **Integration role**: Ensures vendored semconv code stays synchronized with upstream template-driven semantics and tests.
- **Risks/edge cases**:
  - Mixed `pkg` values are intentional upstream pattern but can confuse maintainers during regeneration.
  - Manual edits to generated files will be overwritten.
  - Relative template paths are brittle if directory layout changes.
- **Study notes**:
  - Treat this as provenance metadata; behavior analysis should focus on generated outputs (`client.go`, `server.go`, `util.go`).

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/internal/semconv/server.go`
- **Purpose**: Generated HTTP server semantic-convention adapter for tracing and metrics.
- **Important symbols/config**:
  - `type HTTPServer` wraps `httpconv` server instruments: request size, response size, duration histogram.
  - `NewHTTPServer(meter)` creates instruments; duration buckets match client (`0.005..10` sec).
  - `Status(code)` marks only invalid and `>=500` as error (4xx are unset for server spans).
  - `RequestTraceAttrs(server, req, opts)` emits server/method/scheme plus optional port, peer addr/port, user-agent, client addr, URL path, protocol attrs, route.
  - `RequestTraceAttrsOpts.HTTPClientIP` overrides derived client IP.
  - `ResponseTelemetry` + `ResponseTraceAttrs(...)` map response sizes/status to attrs.
  - `RecordMetrics(...)` uses pooled record options and `MetricAttributes(...)`.
  - `NetworkTransportAttr(network)` maps Go network names to semconv transport enum attrs.
- **Dependencies**:
  - Stdlib: `net/http`, `strings`, `sync`, `time`, `context`, `fmt`, `slices`.
  - OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
  - Local helpers from `util.go`: host/port parsing, protocol parsing, route extraction, method normalization, duration conversion.
- **Integration role**: Central server-side translator from Go `http.Request`/response telemetry into OTel-conformant span attrs and HTTP server metrics for `otelhttptrace`.
- **Risks/edge cases**:
  - Client IP trust chain: `HTTPClientIP`/`X-Forwarded-For`/peer order is useful but can be spoofed if proxy boundaries are not enforced.
  - Like client path, `MetricAttributes` appends into `additionalAttributes` backing array if capacity allows.
  - `req.Pattern`-derived route depends on newer Go mux behavior; missing/empty pattern yields no route attr.
  - `httpRoute()` strips everything before first `/`; nonstandard patterns may lose information.
- **Study notes**:
  - Server/client error policy differs by design (4xx non-error on server spans, error on client spans).
  - `RecordMetrics` uses pooled options to reduce allocations; worth checking for race safety assumptions in concurrent instrumentation use (pool object is per call, then reset).

---

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/httptrace/otelhttptrace/internal/semconv/util.go`
- **Purpose**: Shared generated utility primitives for semconv client/server code paths.
- **Important symbols/config**:
  - `SplitHostPort(hostport)` tolerant parser returning `(host, port)` with sentinel `port=-1` on absent/unparseable.
  - `requiredHTTPPort(https, port)` suppresses default ports 80/443.
  - `serverClientIP(xForwardedFor)` extracts first entry before comma.
  - `httpRoute(pattern)` returns substring from first `/`.
  - `netProtocol(proto)` canonicalizes names (`HTTP`, `QUIC`, `SPDY`) and returns `(name, version)`.
  - `methodLookup` maps standard HTTP methods to semconv attrs.
  - `standardizeHTTPMethod` uppercases and maps unknown methods to `_OTHER`.
  - `handleErr` forwards instrument creation errors to global `otel.Handle`.
  - `durationToSeconds` uses float division for precision.
- **Dependencies**:
  - Stdlib: `net`, `net/http`, `strconv`, `strings`, `time`.
  - OTel: `otel`, `attribute`, `semconv/v1.40.0`.
- **Integration role**: Shared normalization/parsing foundation used by both `client.go` and `server.go` for consistent attribute and metric labeling.
- **Risks/edge cases**:
  - `SplitHostPort` returns empty host/-1 on many parse failures; callers must tolerate missing attrs.
  - `serverClientIP` does not trim whitespace around comma-separated values.
  - Unknown methods collapse to `_OTHER` in metrics, reducing cardinality but losing exact method detail.
  - Global `otel.Handle` error path may hide initialization failures unless handler is configured/observed.
- **Study notes**:
  - Sentinel conventions (`port=-1`) are important to avoid accidentally emitting invalid port attrs.
  - Utility behavior is semconv-focused, not full RFC parser correctness; tradeoff favors telemetry stability over strict input validation.

