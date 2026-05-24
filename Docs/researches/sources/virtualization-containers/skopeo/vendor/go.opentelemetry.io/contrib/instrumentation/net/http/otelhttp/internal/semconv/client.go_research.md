# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/semconv/client.go

Source group: `group-037439-e1ed92164b64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `client.go` (`.../internal/semconv/client.go`)

**Purpose**
Implements client-side HTTP semantic-convention mapping for OpenTelemetry traces and metrics: span status derivation, request/response attributes, and metric recording.

**Important symbols / configuration**
- `type HTTPClient`: holds metric instruments (`requestBodySize`, `requestDuration`).
- `NewHTTPClient(meter)`: creates instruments; request duration uses explicit buckets: `0.005 ... 10` seconds.
- `Status(code)`: marks `<100 || >=600` and `>=400` as `codes.Error`.
- `RequestTraceAttrs(req)`: emits method, `url.full` (with userinfo stripped), server address/port, protocol attrs.
- `ResponseTraceAttrs(resp)`: emits `http.response.status_code`; adds `error.type` for error status.
- `MetricAttributes(...)` and `MetricOptions(...)`: compose attribute set for metric points.
- `RecordMetrics(...)`: records body size + duration; reuses pooled `[]metric.RecordOption`.
- `isErrorStatusCode`: treats `<100` and `>=400` as error.

**Dependencies**
- Stdlib: `net/http`, `fmt`, `strconv`, `strings`, `slices`, `context`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers from same package: `SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`, shared `MetricAttributes/MetricData`, pool.

**Integration role**
This is the client-side semconv adapter used by `otelhttp` internals to keep emitted telemetry aligned with OTel HTTP semantic conventions and consistent metric label sets.

**Risks**
- Temporarily mutates `req.URL.User` to sanitize `url.full`; could be unsafe if request is concurrently shared.
- `MetricAttributes` appends into caller-provided `additionalAttributes` (capacity growth path), which can surprise callers expecting immutability.
- `Status` policy (`4xx => error`) may differ from some app-level expectations.

**Study notes**
Compare client/server status handling and attribute symmetry (method/protocol/server fields) to understand instrumentation consistency.

---

## `gen.go` (`.../internal/semconv/gen.go`)

**Purpose**
Generation manifest for this package; declares `go:generate` commands that produce semconv source and tests from shared templates.

**Important symbols / configuration**
- Multiple `//go:generate gotmpl ...` lines for:
  - `bench_test.go`, `common_test.go`
  - `server.go`, `server_test.go`
  - `client.go`, `client_test.go`
  - `httpconvtest_test.go`, `util.go`, `util_test.go`
- Template root: `internal/shared/semconv/*.tmpl`.
- Template data pins package path to `go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp`.

**Dependencies**
- External generator tool: `gotmpl`.
- Shared template files in upstream contrib tree.

**Integration role**
Single source of truth for reproducible generated semconv code; explains why core files are marked “DO NOT MODIFY”.

**Risks**
- Local edits to generated files are overwritten on regeneration.
- Build/release reproducibility depends on generator/tooling and template version alignment.

**Study notes**
When behavior seems odd, inspect template source rather than patching generated files directly.

---

## `server.go` (`.../internal/semconv/server.go`)

**Purpose**
Implements server-side HTTP semantic-convention mapping for traces/metrics, including request/response attrs, route/network attrs, and histogram recording.

**Important symbols / configuration**
- `type HTTPServer`: three histogram instruments:
  - request body size
  - response body size
  - request duration
- `NewHTTPServer(meter)`: initializes instruments; duration buckets match client (`0.005 ... 10` seconds).
- `Status(code)`: `<100 || >=600` and `>=500` are errors; `4xx` not marked span error.
- `RequestTraceAttrs(server, req, opts)`:
  - server host/port resolution precedence (`server` override then `req.Host`)
  - method + optional original method
  - scheme, peer addr/port, user-agent, client address, URL path, protocol, route.
- `RequestTraceAttrsOpts.HTTPClientIP`: highest-priority override for client IP.
- `ResponseTraceAttrs(ResponseTelemetry)`: optional attrs for read/write sizes and status code.
- `MetricAttributes(...)` + `RecordMetrics(...)`: derive labels and write histograms.
- `NetworkTransportAttr(network)`: maps network strings to semconv transport enum.
- Shared pool `metricRecordOptionPool` for record options.

**Dependencies**
- Stdlib: `net/http`, `strings`, `sync`, `time`, `slices`, `context`, `fmt`.
- OTel: `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`.
- Internal helpers: `SplitHostPort`, `requiredHTTPPort`, `serverClientIP`, `httpRoute`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`.

**Integration role**
Primary server telemetry adapter in `otelhttp`; centralizes semantic-convention compliance and metric dimension generation for inbound HTTP traffic.

**Risks**
- Client IP extraction trusts `X-Forwarded-For` first entry; spoofable unless upstream proxy trust boundary is enforced.
- `MetricAttributes` can append into caller-provided `additionalAttributes` slice (mutation/capacity side effects).
- `req.Pattern` usage for route depends on Go routing metadata presence.
- `RecordMetrics` uses pooled options without `defer` reset pattern (works here, but future early returns could leak stale state).

**Study notes**
Key semantic difference vs client: server `Status` treats `4xx` as non-error spans; client treats `4xx` as error.

---

## `util.go` (`.../internal/semconv/util.go`)

**Purpose**
Shared utility layer for HTTP semconv mapping: host/port parsing, port suppression rules, route/protocol normalization, method normalization, error handling, duration conversion.

**Important symbols / configuration**
- `SplitHostPort(hostport)`: tolerant parser; returns `port=-1` when absent/invalid.
- `requiredHTTPPort(https, port)`: emits only non-default ports (`!=80/443`).
- `serverClientIP(xff)`: takes first `X-Forwarded-For` token.
- `httpRoute(pattern)`: keeps substring from first `/`.
- `netProtocol(proto)`: canonicalizes protocol names (`HTTP`→`http`, `QUIC`→`quic`, `SPDY`→`spdy`).
- `methodLookup`: map of standard methods to semconv attrs.
- `standardizeHTTPMethod`: uppercase known methods else `"_OTHER"`.
- `handleErr`: forwards instrument creation errors to `otel.Handle`.
- `durationToSeconds`: float division by `time.Second` for precision.

**Dependencies**
- Stdlib: `net`, `net/http`, `strconv`, `strings`, `time`.
- OTel: `otel`, `attribute`, `semconv/v1.40.0` (aliased `semconvNew`).

**Integration role**
Foundational helper set consumed by both `client.go` and `server.go` to enforce consistent parsing/normalization and low duplication.

**Risks**
- `serverClientIP` does not trim spaces around comma-separated values.
- `SplitHostPort` intentionally permissive; malformed host strings silently degrade to empty/`-1`, affecting attribute completeness.
- Unknown HTTP methods collapse to `"_OTHER"` in metrics, reducing per-method granularity by design.

**Study notes**
Understanding this file explains most normalization behavior and “why an attribute was omitted” cases across both client/server paths.

