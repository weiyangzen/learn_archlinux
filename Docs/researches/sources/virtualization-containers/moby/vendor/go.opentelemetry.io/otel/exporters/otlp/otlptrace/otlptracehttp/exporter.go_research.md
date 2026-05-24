# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/exporter.go

Source group: `group-034166-9ccd0b90cbfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/LICENSE`

- **Purpose**: Declares redistribution/licensing terms for vendored `otlptracehttp` code.
- **Important symbols/configuration**: Not code symbols; key legal clauses are Apache-2.0 grants/conditions, patent termination, NOTICE propagation, warranty/liability disclaimers. File also includes a separate Go Authors BSD-style notice block.
- **Dependencies**: Legal dependency for downstream redistribution/compliance in Moby vendor tree.
- **Integration role**: Ensures this vendored module can be shipped in source/binary forms with required notices.
- **Risks**: Compliance risk if NOTICE/license text is omitted in redistributions or if modified files are not marked.
- **Study notes**: Treat as authoritative license metadata; no runtime behavior impact.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/README.md`

- **Purpose**: Minimal package identifier/landing doc for OTLP trace HTTP exporter.
- **Important symbols/configuration**: Only package title and pkg.go.dev badge link.
- **Dependencies**: Documentation link-out to Go package docs.
- **Integration role**: Helps discovery; no operational content.
- **Risks**: Sparse README means implementers must rely on `doc.go` and code for behavior details.
- **Study notes**: Low-value for internals; use as pointer only.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/client.go`

- **Purpose**: Core OTLP/HTTP trace export client implementation (`otlptrace.Client`).
- **Important symbols/configuration**:
  - `client` struct: signal config, retry function, `http.Client`, stop channel, instrumentation handle.
  - `NewClient(opts...)`: builds config (`otlpconfig.NewHTTPConfig`), creates/clones transport, wires retry evaluator.
  - `Start`: validates insecure+TLS conflict (`errInsecureEndpointWithTLS`), initializes internal observability.
  - `Stop`: closes `stopCh` once; interrupts in-flight uploads via context cancellation.
  - `UploadTraces`: marshals protobuf request, sends with retries, parses partial success protobuf, classifies retryable HTTP statuses.
  - `newRequest`: builds POST request, headers, user-agent, compression (`NoCompression`/`GzipCompression`).
  - Retry plumbing: `retryableError`, `newResponseError` (parses `Retry-After`), `evaluate`.
  - Safety control: `maxResponseBodySize` default 4 MiB for response body reads.
- **Dependencies**:
  - OTLP protobuf packages (`collector/trace/v1`, `trace/v1`) and `google.golang.org/protobuf/proto`.
  - Internal packages: `otlpconfig`, `retry`, `internal` (partial success error), `observ`, `counter`.
  - Standard HTTP/network/compression/context primitives.
- **Integration role**: Transport layer used by exporter façade (`New`/`NewUnstarted`) to push spans from SDK pipelines to OTLP collector over HTTP.
- **Risks**:
  - Goroutine-per-upload from `contextWithStop`; relies on cancellation to avoid leaks (expected but worth monitoring under heavy churn).
  - `Retry-After` parsed only as integer seconds; HTTP-date format is ignored.
  - Exact `Content-Type` match (`application/x-protobuf`) for partial-success parse may miss valid variants with parameters.
  - Custom `WithHTTPClient` can bypass expected timeout/TLS/proxy defaults and may introduce recursive instrumentation if misconfigured (also warned in options docs).
- **Study notes**:
  - Retryability is intentionally narrow: only wrapped `retryableError` counts.
  - Successful `2xx` can still produce non-fatal upload error via OTLP partial success (`uploadErr` joined).
  - Default transport is copied from Go defaults to avoid global `http.DefaultTransport` mutation side effects.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/doc.go`

- **Purpose**: Package-level behavior/config contract and env-var matrix.
- **Important symbols/configuration**:
  - Default target: `https://localhost:4318/v1/traces`.
  - Env vars for endpoint, per-signal endpoint override, insecure mode, headers, timeout, compression (`gzip`), TLS cert/client cert/key.
  - Precedence rules: `...TRACES_...` overrides generic `OTLP` vars; explicit options can override env configuration.
- **Dependencies**: References W3C baggage header format for header encoding expectations.
- **Integration role**: Primary user-facing spec for configuring exporter in deployments.
- **Risks**:
  - Misconfigured endpoint format (scheme/path expectations differ across vars) can silently cause fallback/default behavior.
  - Confusion between `WithEndpoint` (host:port) vs full URL env vars is a common misconfiguration vector.
- **Study notes**:
  - Treat this file as configuration truth source; verify runtime behavior against `otlpconfig` parsing when debugging precedence issues.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/exporter.go`

- **Purpose**: Thin constructors bridging package options/client into generic `otlptrace.Exporter`.
- **Important symbols/configuration**:
  - `New(ctx, opts...)`: constructs and starts exporter.
  - `NewUnstarted(opts...)`: constructs without startup side effects.
- **Dependencies**: `go.opentelemetry.io/otel/exporters/otlp/otlptrace` core exporter APIs; local `NewClient`.
- **Integration role**: Public entrypoints most users call; delegates all transport semantics to `client.go`.
- **Risks**: Very low; main risk is user choosing `NewUnstarted` and forgetting to start via SDK lifecycle.
- **Study notes**: No business logic here; debugging export behavior should jump to `client.go` and `otlpconfig`.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp/options.go`

- **Purpose**: Defines public option surface for configuring OTLP trace HTTP exporter.
- **Important symbols/configuration**:
  - `Compression` enum: `NoCompression`, `GzipCompression`.
  - `Option` interface + `wrappedOption` adapter to internal `otlpconfig.HTTPOption`.
  - Endpoint options: `WithEndpoint` (host:port), `WithEndpointURL` (full URL), `WithURLPath`.
  - Transport/security options: `WithTLSClientConfig`, `WithInsecure`, `WithProxy`, `WithHTTPClient`.
  - Behavior options: `WithHeaders`, `WithTimeout`, `WithRetry`.
  - `RetryConfig` type alias to internal retry config.
- **Dependencies**: `otlpconfig` internal config builder, `retry` config, stdlib `tls`, `http`, `url`, `time`.
- **Integration role**: Stable API boundary translating user intent into internal config consumed by `NewClient`.
- **Risks**:
  - Option precedence/order matters (`WithEndpoint` vs `WithEndpointURL`, “last wins”).
  - `WithHTTPClient` overrides several other controls; easy to accidentally disable desired timeout/TLS/proxy behavior.
  - User-supplied headers can break protocol semantics if reserved headers are overwritten.
- **Study notes**:
  - This file documents many edge cases in comments; it is effectively part of the contract.
  - For production hardening, prefer explicit `WithTimeout`, `WithRetry`, and validated endpoint/path settings even when env vars exist.

