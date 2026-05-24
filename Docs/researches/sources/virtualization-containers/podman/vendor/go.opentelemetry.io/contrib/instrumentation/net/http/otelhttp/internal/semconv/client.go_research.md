# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp/internal/semconv/client.go

Source group: `group-035535-491c7eacd5d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `client.go` — HTTP client semconv mapping and metric recording

- **Purpose:** Implements client-side HTTP telemetry normalization for OpenTelemetry: span status mapping, request/response trace attributes, metric attribute sets, and metric recording (`request body size`, `request duration`).
- **Important symbols/config:**
  - `HTTPClient` holds `httpconv.ClientRequestBodySize` and `httpconv.ClientRequestDuration`.
  - `NewHTTPClient` configures explicit duration buckets (`0.005s` to `10s`).
  - `Status(code)` marks `<100 || >=600` and `>=400` as `codes.Error`.
  - `RequestTraceAttrs` emits method/url/server/protocol attrs, strips URL userinfo before emitting `url.full`.
  - `ResponseTraceAttrs` emits `http.response.status_code` and `error.type` (status code string) for error statuses.
  - `MetricAttributes`/`MetricOptions` build attribute sets for metrics; `RecordMetrics` reuses pooled `[]metric.RecordOption`.
- **Dependencies:** `net/http`, `slices`, `strconv`, `strings`; OTel `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`; local helpers (`SplitHostPort`, `requiredHTTPPort`, `netProtocol`, `standardizeHTTPMethod`, `durationToSeconds`, pooled record options from package scope).
- **Integration role:** Core adapter between raw `http.Request`/`http.Response` and OTel semantic conventions for outbound HTTP instrumentation in `otelhttp`.
- **Risks/edge cases:**
  - Mutates `req.URL.User` temporarily; likely safe in normal single-request flow but mutation during concurrent request object reuse would be risky.
  - `isErrorStatusCode` treats invalid status (`<100`) as error for attributes; status semantics differ from `Status()` only in message handling.
  - `slices.Grow(additionalAttributes, num)` may append onto caller-backed slice, so callers must not assume immutability of passed slice.
- **Study notes:** Compare with server path for intentional semantic differences (`4xx` treated as span error on client, not server). Verify generated tests for URL/userinfo stripping and method normalization behavior.

## `gen.go` — code generation manifest for semconv package

- **Purpose:** Declares `go:generate` commands that build this semconv package from shared templates.
- **Important symbols/config:**
  - Uses `gotmpl` with `--body=.../internal/shared/semconv/*.tmpl`.
  - Injects package path data: `go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp`.
  - Generates `bench_test.go`, `common_test.go`, `server.go`, `server_test.go`, `client.go`, `client_test.go`, `httpconvtest_test.go`, `util.go`, `util_test.go`.
- **Dependencies:** `gotmpl` tool and shared template tree under `internal/shared/semconv`.
- **Integration role:** Single source of truth for regeneration; explains why client/server/util files are marked generated and should not be hand-edited.
- **Risks/edge cases:**
  - Local edits to generated files will be overwritten.
  - Template/version drift can silently change semantics across all generated instrumentation packages.
- **Study notes:** For behavioral changes, edit template files (not vendored generated outputs) and regenerate; check generated tests to validate convention compatibility.

## `server.go` — HTTP server semconv mapping and metric recording

- **Purpose:** Implements inbound HTTP telemetry mapping: request/response trace attrs, span status, route/network attrs, and server metrics (`request size`, `response size`, `duration`).
- **Important symbols/config:**
  - `HTTPServer` owns three histograms via `httpconv`.
  - `NewHTTPServer` configures explicit duration buckets (`0.005s` to `10s`).
  - `Status(code)` treats only `>=500` and invalid codes as span error (`4xx` not error).
  - `RequestTraceAttrs(server, req, opts)` resolves server host/port, method(+original), scheme, peer addr/port, client IP precedence (`opts.HTTPClientIP` > `X-Forwarded-For` > peer), path, protocol, route.
  - `ResponseTelemetry` + `ResponseTraceAttrs` model status/read/write byte attrs.
  - `MetricAttributes` composes normalized attrs including route fallback from `req.Pattern`.
  - `RecordMetrics` uses pooled record options for lower allocation pressure.
  - `NetworkTransportAttr` maps listener network names to semconv transport enum.
- **Dependencies:** `net/http`, `strings`, `slices`, `sync`, `time`; OTel `attribute`, `codes`, `metric`, `semconv/v1.40.0`, `httpconv`; local helpers in `util.go`.
- **Integration role:** Primary semantic-convention boundary for `otelhttp` server middleware, feeding both tracing and metrics pipelines with standardized attributes.
- **Risks/edge cases:**
  - Trusting `X-Forwarded-For` without proxy trust policy can misattribute client IP.
  - `req.Pattern` availability depends on router/runtime behavior; route attr may be absent or inconsistent.
  - Similar slice-growth mutability caveat with `additionalAttributes`.
  - `ResponseTraceAttrs` ignores read/write errors in current attrs (fields exist but not emitted), potentially losing failure detail.
- **Study notes:** Validate framework/router integration around `req.Pattern`; review whether deployment requires hardened client IP extraction (trusted proxy chain logic).

## `util.go` — shared parsing/normalization helpers for semconv

- **Purpose:** Provides shared low-level helpers for host/port parsing, protocol/method normalization, route extraction, duration conversion, and error handling.
- **Important symbols/config:**
  - `SplitHostPort(hostport)` supports IPv4/IPv6/bracketed/zone forms, returns `port=-1` when absent/unparsable.
  - `requiredHTTPPort(https, port)` suppresses default ports (`80`/`443`) from attrs.
  - `serverClientIP` extracts first `X-Forwarded-For` entry.
  - `httpRoute` returns substring from first `/` in pattern.
  - `netProtocol` normalizes protocol names (`HTTP`→`http`, `QUIC`→`quic`, `SPDY`→`spdy`).
  - `methodLookup` maps standard HTTP methods to semconv attrs.
  - `standardizeHTTPMethod` uppercases and maps unknowns to `"_OTHER"` (metric-safe cardinality control).
  - `handleErr` delegates to `otel.Handle`.
  - `durationToSeconds` uses precise float division by `time.Second`.
- **Dependencies:** `net`, `net/http`, `strconv`, `strings`, `time`; OTel core + semconv attribute types.
- **Integration role:** Shared utility backbone for both `client.go` and `server.go`, ensuring consistent parsing and semantic normalization.
- **Risks/edge cases:**
  - `serverClientIP` does not trim spaces after commas; possible leading-space client IP values.
  - Invalid host/port input degrades quietly to empty host/`-1` port.
  - `httpRoute` assumes pattern contains `/`; nonstandard patterns yield empty route.
- **Study notes:** If debugging missing/odd attrs, inspect helper outputs first (`SplitHostPort`, `requiredHTTPPort`, `standardizeHTTPMethod`) since they gate most emitted dimensions.

