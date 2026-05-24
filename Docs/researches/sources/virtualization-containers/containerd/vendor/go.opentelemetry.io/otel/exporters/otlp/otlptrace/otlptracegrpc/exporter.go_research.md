# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/exporter.go

Source group: `group-029056-232ee40806db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/LICENSE`
- **Purpose**: Declares redistribution and usage terms for vendored exporter code.
- **Important symbols/config**: Apache License 2.0 core terms (copyright/patent grant, redistribution conditions, warranty/liability disclaimers), plus an additional Go Authors BSD-3-Clause-style notice.
- **Dependencies**: Legal dependency only; no runtime code dependency.
- **Integration role**: Governs how `containerd` can ship/modify this vendored module and what notices must be preserved.
- **Risks**: Compliance risk if NOTICE/license text is not propagated in downstream binary/source distributions.
- **Study notes**: Presence of both Apache-2.0 and Go Authors notice suggests mixed-origin vendored content; keep attribution handling intact in release tooling.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/README.md`
- **Purpose**: Minimal package landing page (“OTLP Trace gRPC Exporter”) with pkg.go.dev badge.
- **Important symbols/config**: None beyond package identity link.
- **Dependencies**: Documentation pointer to Go package index.
- **Integration role**: Lightweight discoverability entry in vendored tree.
- **Risks**: Very sparse; operational/config details are not here, so maintainers must rely on `doc.go` and code.
- **Study notes**: Treat as metadata, not authoritative behavior documentation.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/client.go`
- **Purpose**: Implements OTLP trace gRPC client lifecycle (`Start`, `Stop`, `UploadTraces`) behind `otlptrace.Client`.
- **Important symbols/config**:
  - `client` struct: endpoint, dial options, metadata headers, export timeout, retry function, connection ownership (`ourConn`), shutdown context (`stopCtx/stopFunc`), trace service client (`tsc`) under `tscMu`.
  - `NewClient/newClient`: builds config via internal `otlpconfig`, sets retry via `RetryConfig.RequestFunc(retryable)`.
  - `Start`: creates gRPC connection if not injected, initializes instrumentation (`observ`), sets OTLP `TraceServiceClient`.
  - `Stop`: lock-based shutdown coordination; can cancel in-flight exports on context timeout; closes conn only if created internally.
  - `UploadTraces`: read-lock guarded export, timeout/header context injection, partial-success handling (`TracePartialSuccessError`), retry wrapper.
  - Retry policy helpers: `retryable`, `retryableGRPCStatus`, `throttleDelay` with `RetryInfo` support.
- **Dependencies**:
  - External: `grpc`, `grpc/status/codes/metadata`, OTLP protobuf trace service, google `errdetails.RetryInfo`.
  - Internal vendor packages: `otlpconfig`, `retry`, `observ`, `counter`, `internal` error helpers.
- **Integration role**: Core transport adapter used by `otlptrace` exporter to push spans to OTLP collector over gRPC with bounded retries/timeouts.
- **Risks**:
  - Concurrency complexity around `Stop`/`UploadTraces` lock ordering and goroutine-based lock acquisition.
  - Export cancellation goroutine in `exportContext` per export call (small overhead, lifecycle-sensitive).
  - Partial success is aggregated into returned error; callers must correctly interpret non-fatal rejection info.
  - Behavior depends on internal retry config semantics not shown here.
- **Study notes**:
  - Good example of ownership-aware resource cleanup (`ourConn`).
  - Retryability is status-code-driven and may include server-provided backoff (`RetryInfo`), especially for `ResourceExhausted`.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/doc.go`
- **Purpose**: Package-level behavior/config documentation for environment variables and option precedence.
- **Important symbols/config**:
  - Endpoint vars: `OTEL_EXPORTER_OTLP_ENDPOINT` / `..._TRACES_ENDPOINT` (traces-specific wins).
  - Security vars: `..._INSECURE`.
  - Headers vars: `..._HEADERS` (W3C baggage-like format).
  - Timeout vars: `..._TIMEOUT` (default 10000 ms).
  - Compression vars: `..._COMPRESSION` (`gzip` supported).
  - TLS/mTLS vars: certificate, client certificate, client key.
  - Override paths via `WithEndpoint`, `WithEndpointURL`, `WithInsecure`, `WithGRPCConn`, etc.
- **Dependencies**: References gRPC naming rules and W3C baggage spec.
- **Integration role**: Primary contract for runtime configuration in deployed environments.
- **Risks**:
  - Misconfigured endpoint scheme/host or conflicting env vars can silently route incorrectly.
  - `WithGRPCConn` overrides many connection-related settings; easy to assume options still apply when they do not.
- **Study notes**: This is the authoritative precedence map; use it first when diagnosing configuration drift.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/exporter.go`
- **Purpose**: Thin constructors bridging package options into shared `otlptrace.Exporter`.
- **Important symbols/config**:
  - `New(ctx, opts...)`: constructs and starts exporter.
  - `NewUnstarted(opts...)`: constructs without starting.
- **Dependencies**: `go.opentelemetry.io/otel/exporters/otlp/otlptrace` plus local `NewClient`.
- **Integration role**: Public entry points consumed by instrumentation setup code.
- **Risks**: Minimal logic; behavior/risk inherited almost entirely from `client.go` and shared `otlptrace` package.
- **Study notes**: Choose `NewUnstarted` when explicit lifecycle control is needed (e.g., startup sequencing/tests).

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/options.go`
- **Purpose**: Defines option surface for configuring OTLP trace gRPC exporter/client.
- **Important symbols/config**:
  - `Option` interface + adapter (`wrappedOption`) into internal `otlpconfig.GRPCOption`.
  - Connection/security options: `WithInsecure`, `WithEndpoint`, `WithEndpointURL`, `WithTLSCredentials`, `WithGRPCConn`, `WithServiceConfig`, `WithDialOption`, `WithReconnectionPeriod`.
  - Export behavior options: `WithTimeout`, `WithRetry`.
  - Payload/meta options: `WithCompressor` (`gzip` only), `WithHeaders`.
  - `RetryConfig` alias and conversion to internal `retry.Config`.
  - Invalid compressor path logs via `otel.Handle` and falls back to no compression.
- **Dependencies**:
  - External: `grpc`, `grpc/credentials`, `time`, `fmt`.
  - Internal: `otlpconfig`, `retry`, `otel` error handler.
- **Integration role**: User-facing API for overriding env/default config before `client` creation.
- **Risks**:
  - Option precedence can be misunderstood, especially `WithGRPCConn` nullifying connection-establishment options.
  - `WithDialOption` replaces/sets `cfg.DialOptions` in this layer; interaction with internal defaults requires checking `otlpconfig` merge behavior.
  - Invalid compressor does not fail fast; it degrades to no compression with a handled error.
- **Study notes**:
  - This file is the practical map from app code to `doc.go` semantics.
  - For debugging config, trace from option call -> `otlpconfig` transformation -> `newClient` fields.

