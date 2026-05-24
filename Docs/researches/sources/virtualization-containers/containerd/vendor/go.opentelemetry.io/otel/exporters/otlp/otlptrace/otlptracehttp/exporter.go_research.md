# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/exporter.go

Source group: `group-029064-3b063e1e043e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/LICENSE`

- **Purpose**: Third-party licensing terms for vendored `otlptracehttp` exporter code.
- **Important symbols/configuration**: Not code; legal terms include Apache-2.0 grant/conditions, patent clause, NOTICE handling, warranty/liability disclaimers; appended Go Authors BSD-style license text.
- **Dependencies**: None at runtime; compliance dependency for redistribution.
- **Integration role**: Governs how containerd can vendor, modify, and redistribute this package.
- **Risks**: Compliance risk if NOTICE/attribution or license text is omitted in redistribution.
- **Study notes**: Track this file when updating vendored OpenTelemetry code; verify downstream packaging keeps required notices.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/README.md`

- **Purpose**: Minimal package identifier for OTLP Trace HTTP exporter with pkg.go.dev link.
- **Important symbols/configuration**: No functional config documented here.
- **Dependencies**: Badge/link only.
- **Integration role**: Human-facing pointer; not used by build/runtime.
- **Risks**: Documentation is sparse; real behavior is in `doc.go`, `options.go`, `client.go`.
- **Study notes**: Treat as metadata only.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/client.go`

- **Purpose**: Core HTTP OTLP trace export client implementing `otlptrace.Client`.
- **Important symbols/configuration**:
  - `NewClient(opts ...Option)`: builds config, HTTP client, retry function, instrumentation ID.
  - `ourTransport`: internal clone of Go default transport settings.
  - `maxResponseBodySize` (4 MiB): limits response reads for safety.
  - `UploadTraces(...)`: marshals protobuf request, executes retry loop, handles success/partial success/error responses.
  - Compression path: `NoCompression` vs `GzipCompression` using pooled `gzip.Writer` (`gzPool`).
  - Retry model: `retryableError`, `newResponseError`, `evaluate` (includes `Retry-After` throttle parsing).
  - Lifecycle: `Start`, `Stop`, `contextWithStop`.
- **Dependencies**:
  - OTLP protobufs (`coltracepb`, `tracepb`) + protobuf marshal/unmarshal.
  - Internal packages: `otlpconfig`, `retry`, `internal` (partial-success error), `observ` (instrumentation), `counter`.
  - Go stdlib HTTP, context, gzip, sync, url.
- **Integration role**: Transport engine used by exporter wrapper; sends spans to OTLP collector endpoint over HTTP/protobuf with retries and optional gzip.
- **Risks**:
  - `contextWithStop` starts a goroutine per upload call; relies on cancellation/stop to clean up.
  - Custom `WithHTTPClient` can bypass expected timeout/TLS/proxy behavior.
  - Header-based retry throttle parses only integer `Retry-After` values.
  - Partial success is surfaced as joined error while request may still be HTTP-successful; callers must handle this carefully.
- **Study notes**:
  - Error semantics are nuanced: retryable vs non-retryable split by status code + wrapped type.
  - Response body size cap is a key defensive control.
  - `Start` enforces insecure+TLS misconfiguration check.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/doc.go`

- **Purpose**: Package-level behavior/config documentation.
- **Important symbols/configuration**:
  - Default target: `https://localhost:4318/v1/traces`.
  - Env var matrix and precedence:
    - Endpoint: `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT`
    - Security: `..._INSECURE`
    - Headers: `..._HEADERS`
    - Timeout: `..._TIMEOUT` (ms)
    - Compression: `..._COMPRESSION` (`gzip`)
    - TLS files: certificate/client cert/client key variants
  - Option overrides referenced: `WithEndpoint`, `WithEndpointURL`, `WithInsecure`, etc.
- **Dependencies**: OpenTelemetry env var conventions; W3C baggage format for header syntax.
- **Integration role**: Canonical contract for runtime configuration behavior.
- **Risks**: Misread precedence can cause unexpected endpoint/security settings.
- **Study notes**: Use this as first source when diagnosing config mismatches between env and code options.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/exporter.go`

- **Purpose**: Thin constructor wrappers for started/unstarted exporters.
- **Important symbols/configuration**:
  - `New(ctx, opts...)` -> `otlptrace.New(ctx, NewClient(opts...))`
  - `NewUnstarted(opts...)` -> `otlptrace.NewUnstarted(NewClient(opts...))`
- **Dependencies**: `go.opentelemetry.io/otel/exporters/otlp/otlptrace`.
- **Integration role**: Public entry points used by application/containerd code to instantiate exporter.
- **Risks**: Minimal locally; behavior mostly delegated to shared `otlptrace` and this package’s client/options.
- **Study notes**: Useful for tracing initialization flow and startup timing differences.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/options.go`

- **Purpose**: User-facing option API for configuring HTTP trace exporter.
- **Important symbols/configuration**:
  - `Option` interface + adapter `wrappedOption`.
  - Connection targeting: `WithEndpoint`, `WithEndpointURL`, `WithURLPath`.
  - Transport/security: `WithInsecure`, `WithTLSClientConfig`, `WithProxy`, `WithHTTPClient`.
  - Delivery behavior: `WithCompression`, `WithTimeout`, `WithRetry`, `WithHeaders`.
  - Types/constants: `Compression`, `NoCompression`, `GzipCompression`, `RetryConfig`, `HTTPTransportProxyFunc`.
- **Dependencies**: Internal `otlpconfig` and `retry` packages; Go `tls`, `http`, `url`, `time`.
- **Integration role**: Main configuration surface consumed by `NewClient`; bridges external API to internal config.
- **Risks**:
  - `WithHTTPClient` overrides several other knobs and env-driven behavior.
  - Header overrides can break protocol (`Content-Type`, `Content-Encoding`, etc.) if misused.
  - Endpoint vs endpointURL precedence depends on call order (“last wins”).
- **Study notes**:
  - For debugging config, inspect final option order and whether `WithHTTPClient` is present.
  - `WithGRPCConn` references in comments are cross-exporter docs artifacts; this package is HTTP-only in implementation shown.

