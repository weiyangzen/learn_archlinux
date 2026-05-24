# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/exporter.go

Source group: `group-034158-b600d1995e38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/LICENSE`

- **Purpose**: Defines redistribution and usage terms for vendored exporter code.
- **Important legal symbols/config**:
  - Full **Apache License 2.0** text (standard OTel licensing baseline).
  - Additional **Go Authors / Google BSD-style 3-clause** notice at the end.
- **Dependencies**: Not code-level, but downstream packaging depends on preserving required notices.
- **Integration role**: Governs how Moby can vendor, modify, and redistribute this OTLP exporter code.
- **Risks**:
  - Compliance risk if either Apache-2.0 obligations (NOTICE/attribution/change marking) or BSD attribution/disclaimer requirements are dropped in redistributions.
  - Mixed-license block means compliance tooling must not assume “single license file = single license”.
- **Study notes**: Treat this as a license bundle for vendored content; verify SBOM/license scanners capture both Apache-2.0 and BSD-3-Clause-like terms.

---

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/README.md`

- **Purpose**: Minimal package landing page for the OTLP Trace gRPC exporter.
- **Important symbols/configuration**: Only package title + pkg.go.dev badge link.
- **Dependencies**: Points users to external API docs rather than containing local usage instructions.
- **Integration role**: Human-facing signpost in vendored tree; no runtime impact.
- **Risks**: Documentation is intentionally sparse; operational behavior must be learned from `doc.go` and code.
- **Study notes**: Use as package identifier only; do not expect setup guidance here.

---

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/client.go`

- **Purpose**: Core OTLP trace gRPC client implementation backing exporter lifecycle (`Start`, `UploadTraces`, `Stop`) and retry behavior.
- **Important symbols/configuration**:
  - `type client` holds endpoint, dial options, metadata, timeout, retry function, connection ownership (`ourConn`), stop context, trace service client, and instrumentation handle.
  - `NewClient/newClient` build config via `otlpconfig.NewGRPCConfig(...)` and wire retry via `RetryConfig.RequestFunc(retryable)`.
  - `Start` creates connection if absent (`grpc.NewClient`), initializes observability instrumentation, and creates `TraceServiceClient`.
  - `Stop` uses `tscMu` lock coordination + context deadline handling; cancels active exports via `stopFunc` if needed; closes connection only when client owns it.
  - `UploadTraces` read-locks during export, applies timeout/metadata via `exportContext`, records partial success (`internal.TracePartialSuccessError`), and runs retry wrapper.
  - Retry classification: `retryable`, `retryableGRPCStatus`, `throttleDelay` with gRPC codes and optional `RetryInfo` backoff.
- **Dependencies**:
  - External: OTLP protobuf trace collector APIs, gRPC status/codes/metadata, retry hint proto (`errdetails.RetryInfo`).
  - Internal OTel exporter packages: `otlpconfig`, `retry`, `observ`, `counter`, `internal` partial-success error helper.
- **Integration role**: This is the transport engine used by `otlptrace` exporter; all span batches from SDK pipeline flow through this logic.
- **Risks**:
  - Concurrency complexity around `Stop`/`UploadTraces` lock ordering and goroutine-based lock acquisition; regressions here can deadlock or drop exports.
  - `exportContext` spawns a goroutine per export to bridge `stopCtx`; high export volume could increase goroutine churn.
  - Partial-success handling can return joined errors even when RPC status is OK, which callers must interpret correctly.
- **Study notes**:
  - Understand ownership contract for `WithGRPCConn` vs internally created conn.
  - Retry policy is application-level export retry, distinct from gRPC transport retry.
  - Shutdown semantics intentionally favor clean in-flight completion unless stop context expires.

---

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/doc.go`

- **Purpose**: Package-level behavior and environment-variable contract for exporter configuration.
- **Important symbols/configuration**:
  - Defaults target `https://localhost:4317`.
  - Precedence model: trace-specific env vars override generic OTLP vars.
  - Documents env keys for endpoint, insecure, headers, timeout, compression (`gzip`), cert/client cert/client key.
  - Explicitly maps env settings to overriding code options (`WithEndpoint`, `WithEndpointURL`, `WithInsecure`, `WithHeaders`, etc.).
- **Dependencies**: Relies on OTLP/gRPC endpoint semantics and W3C baggage-style header format.
- **Integration role**: Authoritative user-facing config reference for runtime behavior in deployments.
- **Risks**:
  - Misconfigured endpoint scheme/insecure flags can silently change transport security expectations.
  - Header format constraints (no extra semicolon metadata) can cause unexpected parsing failures.
- **Study notes**: Keep this as the primary source for env var precedence and defaults when debugging config issues.

---

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/exporter.go`

- **Purpose**: Thin constructors bridging this gRPC client package into generic `otlptrace.Exporter`.
- **Important symbols/configuration**:
  - `New(ctx, opts...)`: creates and starts exporter.
  - `NewUnstarted(opts...)`: creates exporter without starting.
- **Dependencies**: Delegates to `go.opentelemetry.io/otel/exporters/otlp/otlptrace` plus `NewClient`.
- **Integration role**: Public entry point most callers use; hides client internals.
- **Risks**: Minimal local logic; behavior risk is almost entirely in underlying client/config layers.
- **Study notes**: Choose `NewUnstarted` for explicit lifecycle control/testing; otherwise `New` is standard path.

---

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc/options.go`

- **Purpose**: Defines public option surface for configuring exporter/client transport, security, retry, endpoint, and metadata.
- **Important symbols/configuration**:
  - `Option` interface + `applyGRPCOption`, adapter via `wrappedOption`.
  - Endpoint options: `WithEndpoint` (host:port) vs `WithEndpointURL` (full URL), last-one-wins when both used.
  - Transport/security: `WithInsecure`, `WithTLSCredentials`, `WithGRPCConn`, `WithDialOption`, `WithServiceConfig`, `WithReconnectionPeriod`.
  - Export behavior: `WithTimeout`, `WithRetry`, `WithCompressor("gzip")`, `WithHeaders`.
  - `WithGRPCConn` takes precedence over connection-establishing options and shifts close responsibility to caller.
  - Invalid compressor triggers `otel.Handle(...)` and falls back to no compression.
- **Dependencies**:
  - gRPC core types/options and credentials.
  - Internal OTel config/retry packages (`otlpconfig`, `retry`).
  - OTel global error handler for non-fatal config issues.
- **Integration role**: Main API contract consumers use to tune exporter behavior and override env defaults.
- **Risks**:
  - Option precedence can be misunderstood (especially `WithGRPCConn` overriding others).
  - `WithDialOption` comment says options are appended/take precedence, but implementation assigns `cfg.DialOptions = opts`; verify upstream merge behavior in `otlpconfig` to avoid wrong assumptions.
  - Invalid compression is non-fatal (fallback), so misconfig may go unnoticed unless logs/handler are monitored.
- **Study notes**:
  - Cross-check option precedence against `doc.go` env precedence during incident debugging.
  - Distinguish exporter retry (`WithRetry`) from transport-level gRPC retry/policy.

