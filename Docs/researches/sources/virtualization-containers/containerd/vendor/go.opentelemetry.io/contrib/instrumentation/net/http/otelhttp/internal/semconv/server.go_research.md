# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/semconv/server.go

Source group: `group-029047-8d10a038a22c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../internal/semconv/client.go`
**Purpose**
- Implements client-side HTTP semantic-convention mapping for traces, span status, and metrics in `otelhttp`.
- Wraps OpenTelemetry `httpconv` client instruments and exposes helpers to build standardized attribute sets.

**Important symbols / configuration**
- `type HTTPClient`: holds `requestBodySize` and `requestDuration` instruments.
- `NewHTTPClient(meter)`: creates instruments; request duration uses explicit buckets: `0.005 ... 10` seconds.
- `Status(code int)`: marks `>=400` as `codes.Error`; invalid status (`<100 || >=600`) returns error with message.
- `RequestTraceAttrs(req)`: builds attrs including method/original method, `url.full` (with credentials stripped), server address/port, protocol name/version.
- `ResponseTraceAttrs(resp)`: adds `http.response.status_code`; adds `error.type=<status>` when status is error-like.
- `MetricAttributes(...)` / `MetricOptions(...)` / `RecordMetrics(...)`: builds metric dimensions and records body size + duration.
- `scheme(req)`: URL scheme fallback order: request URL -> TLS -> `http`.
- `isErrorStatusCode`: treats `<100` or `>=400` as error.

**Dependencies**
- Stdlib: `context`, `fmt`, `net/http`, `slices`, `strconv`, `strings`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers from same package: `SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`, pooled record options.

**Integration role**
- Used by `otelhttp` client instrumentation to convert `http.Request`/`http.Response` into OTel-compliant trace/metric fields.
- Keeps semconv behavior aligned with OTel HTTP conventions while centralizing method/protocol/port normalization.

**Risks / caveats**
- Temporarily mutates `req.URL.User` to redact credentials before `URL.String()`; unsafe if the same `*http.Request` is concurrently shared.
- Unknown/invalid HTTP methods can collapse to `GET` in trace attrs (with `http.request.method.original`), which may affect aggregation semantics.
- `MetricAttributes` appends into caller-provided `additionalAttributes` backing array (via `slices.Grow`), so callers reusing that slice must treat it as mutable.

**Study notes**
- Compare client status policy (`4xx` as error) with server policy (`5xx` as error) to understand span-status asymmetry.
- Check how caller populates `MetricAttributes.AdditionalAttributes` to avoid accidental cross-request attribute reuse.

---

## FILE: `.../internal/semconv/gen.go`
**Purpose**
- Declares `go:generate` directives for regenerating this semconv package from shared templates.

**Important symbols / configuration**
- Multiple `//go:generate gotmpl ...` lines generate:
  - runtime files: `server.go`, `client.go`, `util.go`
  - tests: `*_test.go`, benchmark file.
- Template source path: `internal/shared/semconv/*.tmpl`.
- Data passed to templates includes package path:
  - `"pkg": "go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp"`.

**Dependencies**
- Build-time dependency on `gotmpl` tool and shared template tree.

**Integration role**
- Ensures vendored semconv code stays synchronized with upstream shared template logic across instrumentation packages.

**Risks / caveats**
- Manual edits to generated files are overwritten.
- Reproducibility depends on exact `gotmpl` behavior/version and template compatibility.

**Study notes**
- When behavior differs from expectations, inspect templates in `internal/shared/semconv` first, not generated outputs.

---

## FILE: `.../internal/semconv/server.go`
**Purpose**
- Implements server-side HTTP semantic-convention mapping for request/response traces and metrics.

**Important symbols / configuration**
- `type HTTPServer`: owns request size, response size, and request duration histograms.
- `NewHTTPServer(meter)`: creates instruments; request duration uses explicit buckets `0.005 ... 10` seconds.
- `Status(code int)`: only `>=500` (and invalid codes) marked as span error.
- `RequestTraceAttrs(server, req, opts)`: emits server address/port, method/original, scheme, peer addr/port, client addr, path, protocol, route.
- `RequestTraceAttrsOpts.HTTPClientIP`: explicit client IP override.
- `ResponseTelemetry` + `ResponseTraceAttrs`: maps read/write bytes and status code attrs.
- `MetricAttributes(...)`: builds dimensions including method, scheme, server, protocol, status, route.
- `RecordMetrics(...)`: records request size, response size, and duration; uses pooled `[]metric.RecordOption`.
- `NetworkTransportAttr(network)`: maps Go network names to semconv transport enum.

**Dependencies**
- Stdlib: `context`, `fmt`, `net/http`, `slices`, `strings`, `sync`, `time`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers from `util.go`: host/port parsing, protocol normalization, route extraction, method mapping, duration conversion.

**Integration role**
- Core attribute/metric adapter used by `otelhttp` server middleware/handlers.
- Bridges Go request fields (`Host`, `RemoteAddr`, `Pattern`, `TLS`) into OTel semantic conventions.

**Risks / caveats**
- Client IP precedence trusts `X-Forwarded-For` without proxy-trust validation; spoofing risk if middleware does not sanitize.
- Route extraction depends on `req.Pattern`; if unset, route label may be missing or inconsistent by mux/framework.
- Similar to client side, additional metric attrs slice may be mutated by append reuse.

**Study notes**
- Verify upstream middleware order for trusted client IP handling.
- Confirm runtime Go/mux behavior for `req.Pattern` in this vendored containerd context.

---

## FILE: `.../internal/semconv/util.go`
**Purpose**
- Shared helper utilities for HTTP semconv generation used by both client and server code.

**Important symbols / configuration**
- `SplitHostPort(hostport)`: tolerant parser returning `(host, port)` with `port=-1` when absent/invalid.
- `requiredHTTPPort(https, port)`: suppresses default ports (`80`/`443`), returns non-default only.
- `serverClientIP(xff)`: selects first `X-Forwarded-For` token.
- `httpRoute(pattern)`: returns substring from first `/`.
- `netProtocol(proto)`: normalizes protocol names (`HTTP`→`http`, etc.).
- `methodLookup`: maps standard HTTP verbs to semconv method attributes.
- `standardizeHTTPMethod`: uppercases known verbs else returns `"_OTHER"`.
- `durationToSeconds`: precise float conversion using division by `time.Second`.
- `handleErr`: forwards instrument creation errors to `otel.Handle`.

**Dependencies**
- Stdlib: `net`, `net/http`, `strconv`, `strings`, `time`.
- OTel: `otel`, `attribute`, `semconv/v1.40.0`.

**Integration role**
- Provides the canonical normalization/parsing behavior used across `client.go` and `server.go`, keeping trace and metric dimensions consistent.

**Risks / caveats**
- `serverClientIP` does not trim spaces or validate IP format.
- `SplitHostPort` intentionally returns empty/`-1` on parse failures, which can silently drop host/port attrs.
- `standardizeHTTPMethod` buckets custom methods to `"_OTHER"` for metrics, reducing per-method visibility.

**Study notes**
- If investigating missing attrs, start with `SplitHostPort` and `requiredHTTPPort` behavior.
- If cardinality/label concerns arise, examine `_OTHER` bucketing and route extraction interplay.

