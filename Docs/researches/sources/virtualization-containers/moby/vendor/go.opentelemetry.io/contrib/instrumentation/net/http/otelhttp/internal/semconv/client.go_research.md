# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/semconv/client.go

Source group: `group-034131-fb1a5dac46eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `client.go`
**Purpose**
- Implements client-side HTTP semantic-convention mapping for OpenTelemetry traces and metrics.
- Builds trace attrs from `http.Request`/`http.Response`, determines span status, and records client histograms.

**Important symbols / configuration**
- `HTTPClient` holds metric instruments: `requestBodySize`, `requestDuration`.
- `NewHTTPClient(meter)` creates instruments; request duration uses explicit buckets: `0.005 ... 10` seconds.
- `Status(code)` marks `4xx/5xx` as `codes.Error`; invalid status (`<100 || >=600`) returns error + message.
- `RequestTraceAttrs(req)` emits method, URL (with credentials stripped), server address/port, protocol attrs.
- `ResponseTraceAttrs(resp)` emits `http.response.status_code`; also `error.type=<status>` for error statuses.
- `MetricAttributes(...)` composes stable metric labels (method normalized via `standardizeHTTPMethod`, server/scheme/protocol/status).
- `MetricOptions` + `RecordMetrics` use pooled `[]metric.RecordOption` to reduce allocations.

**Dependencies**
- OTel APIs: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Local helpers from `util.go`: `SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `durationToSeconds`, `methodLookup`.

**Integration role**
- Core adapter between raw outbound HTTP request/response data and OTel semantic conventions used by `otelhttp` client instrumentation.

**Risks / edge cases**
- `RequestTraceAttrs` temporarily mutates `req.URL.User`; safe in single-threaded request handling, but mutation is still observable if shared.
- Invalid/unknown methods collapse to `GET` for trace method attr (while preserving original when possible), which can skew analytics.
- `isErrorStatusCode` treats `<100` as error; if caller passes uninitialized status, error typing may appear unexpectedly.

**Study notes**
- Compare trace method handling (`method()`) vs metric method handling (`standardizeHTTPMethod` -> `_OTHER`) for semantic differences.
- Check how `additionalAttributes` slices are passed; `slices.Grow` may reuse backing array and append in place.

---

### `gen.go`
**Purpose**
- Defines `go:generate` pipeline for producing semconv code/tests from shared templates.

**Important symbols / configuration**
- Multiple `//go:generate gotmpl ...` lines generate: `bench_test.go`, `common_test.go`, `server*.go`, `client*.go`, `httpconvtest_test.go`, `util*.go`.
- Template data pins package path to `go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp`.

**Dependencies**
- External generator: `gotmpl`.
- Shared template source tree: `internal/shared/semconv/*.tmpl`.

**Integration role**
- Keeps client/server/util semantic-convention logic synchronized with shared upstream template definitions.

**Risks / edge cases**
- Manual edits to generated files are overwritten.
- Build/release reproducibility depends on `gotmpl` availability/version.
- Drift risk if template source updates but vendored generated outputs are not regenerated.

**Study notes**
- For behavior changes, inspect template files first; generated files are downstream artifacts.

---

### `server.go`
**Purpose**
- Implements server-side HTTP semantic-convention mapping for traces/metrics and records request/response histograms.

**Important symbols / configuration**
- `HTTPServer` holds three instruments: request body size, response body size, request duration.
- `NewHTTPServer(meter)` configures duration histogram with explicit buckets `0.005 ... 10` seconds.
- `Status(code)` marks only `5xx` (and invalid codes) as `codes.Error`; `4xx` are not server-span errors.
- `RequestTraceAttrs(server, req, opts)` derives server/peer/client/protocol/path/route/method attrs.
- `RequestTraceAttrsOpts.HTTPClientIP` overrides client IP derivation (`opts` > `X-Forwarded-For` > peer addr).
- `ResponseTelemetry` + `ResponseTraceAttrs` emit status and body-size attrs when values are set.
- `MetricAttributes(...)` composes metric label set including route and protocol; `RecordMetrics(...)` records all server histograms.

**Dependencies**
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Local util helpers: host/port split, protocol normalization, route extraction, duration conversion.
- `sync.Pool` for `[]metric.RecordOption` reuse.

**Integration role**
- Main semantic-convention bridge for inbound `net/http` server instrumentation in `otelhttp`.

**Risks / edge cases**
- `serverClientIP` does not trim spaces in `X-Forwarded-For`; emitted client IP may include leading whitespace.
- Route extraction relies on `req.Pattern` (Go mux-dependent); empty pattern means no `http.route`.
- `RecordMetrics` uses pooled slice and appends without `defer` reset (unlike client); still resets explicitly, but panic-safety differs.
- `ResponseTraceAttrs` converts `int64` byte counts to `int`; extreme values could overflow on 32-bit platforms.

**Study notes**
- Observe semantic split: trace method may preserve original method casing/value; metric method is standardized.
- Check transport enrichment path via `NetworkTransportAttr(network)` if integrating with lower-level connection metadata.

---

### `util.go`
**Purpose**
- Shared helper utilities for HTTP semconv client/server code generation outputs.

**Important symbols / configuration**
- `SplitHostPort(hostport)` supports IPv4/IPv6/bracketed/zone forms; returns `(host, -1)` on missing/unparseable port.
- `requiredHTTPPort(https, port)` suppresses default ports (`80`/`443`) from attrs.
- `serverClientIP(xff)` returns first `X-Forwarded-For` entry.
- `httpRoute(pattern)` extracts route suffix starting at first `/`.
- `netProtocol(proto)` normalizes protocol name (`HTTP`/`QUIC`/`SPDY` special-cased; otherwise lowercased).
- `methodLookup` maps standard HTTP verbs to semconv constants (`v1.40.0`).
- `standardizeHTTPMethod(method)` uppercases known methods; unknown => `_OTHER`.
- `durationToSeconds(d)` uses precise float division.
- `handleErr(err)` forwards instrument creation errors to global `otel.Handle`.

**Dependencies**
- Stdlib: `net`, `net/http`, `strconv`, `strings`, `time`.
- OTel: `otel`, `attribute`, `semconv/v1.40.0`.

**Integration role**
- Central normalization/parsing layer used by both `client.go` and `server.go`; ensures consistent attribute semantics.

**Risks / edge cases**
- `serverClientIP` does not trim whitespace; may produce non-canonical IP values.
- `SplitHostPort` returns empty host on parse failures, so caller behavior depends on fallback logic.
- Unknown HTTP methods intentionally collapse to `_OTHER` for metrics, reducing cardinality but losing method detail.

**Study notes**
- This file controls most data-shaping behavior; changes here affect both client and server telemetry consistency.

