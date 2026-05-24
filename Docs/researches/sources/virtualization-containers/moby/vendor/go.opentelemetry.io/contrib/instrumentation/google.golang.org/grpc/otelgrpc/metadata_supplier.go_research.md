# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/metadata_supplier.go

Source group: `group-034125-10c1e860e9bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/LICENSE`
- **Purpose**: Defines redistribution/usage terms for vendored `otelgrpc` code.
- **Important symbols/config**: Standard **Apache License 2.0** terms (copyright, patent grant, NOTICE obligations, warranty/liability disclaimer), plus an additional BSD-style notice for Go Authors code.
- **Dependencies**: Legal dependency, not runtime.
- **Integration role**: Governs how Moby can vendor, modify, and redistribute this instrumentation package.
- **Risks**: Non-compliance risk if NOTICE/license text is omitted in redistribution; potential confusion due to dual notice blocks (Apache + Go Authors BSD terms).
- **Study notes**: Track this file in third-party attribution pipelines; verify packaged artifacts include required notices.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/config.go`
- **Purpose**: Central option/config system for gRPC tracing/metrics handlers.
- **Important symbols/config**:
  - `config` struct: filters, propagators, tracer/meter providers, span/metric attributes, public-endpoint behavior, event flags.
  - `Option` pattern with `optionFunc`.
  - `parseSemconvMode()` reads `OTEL_SEMCONV_STABILITY_OPT_IN` (`rpc/old`, `rpc/dup`, default new).
  - Deprecated interceptor options retained for compatibility.
- **Dependencies**: `otel` globals, `trace`, `metric`, `propagation`, `grpc/stats`, `context`, `os`.
- **Integration role**: Shared by both client/server stats handlers; controls semantic-convention mode and custom instrumentation behavior.
- **Risks**: Env-driven semconv mode can silently alter emitted attributes/metrics; `WithSpanAttributes` replaces slice (not append), which can surprise callers.
- **Study notes**: Confirm expected semconv mode in deployment; prefer stats handler APIs over deprecated interceptor-based settings.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/doc.go`
- **Purpose**: Package-level usage guidance.
- **Important symbols/config**: Documents `NewClientHandler` + `grpc.WithStatsHandler`, and `NewServerHandler` + server stats handler registration.
- **Dependencies**: Documentation links to `google.golang.org/grpc`.
- **Integration role**: Entry-point docs for correct wiring style (stats handlers, not interceptor-first).
- **Risks**: Minimal; brief docs may not surface semantic-convention mode nuances.
- **Study notes**: Treat this as quick orientation; operational behavior is in `stats_handler.go` and `config.go`.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/interceptor.go`
- **Purpose**: Utility helpers for attribute/status mapping used by instrumentation flow.
- **Important symbols/config**:
  - `serverAddrAttrs(hostport)` -> `server.address`/`server.port`.
  - `serverStatus(*status.Status)` maps selected gRPC status codes to span `codes.Error`, others `codes.Unset`.
- **Dependencies**: `net`, `strconv`, OTel semconv/codes, gRPC status/codes.
- **Integration role**: Feeds span attributes and server-side status policy used in stats handler finalization.
- **Risks**: Host/port parsing fallback may lose port when malformed; status mapping intentionally marks only subset as errors, which may differ from local observability expectations.
- **Study notes**: Verify error-status policy aligns with organization conventions before relying on alerting semantics.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/interceptorinfo.go`
- **Purpose**: Defines legacy interceptor metadata abstraction.
- **Important symbols/config**:
  - `InterceptorType` enum (`UnaryClient`, `StreamClient`, `UnaryServer`, `StreamServer`).
  - `InterceptorInfo` union-like struct for method/server info.
- **Dependencies**: `google.golang.org/grpc`.
- **Integration role**: Supports deprecated `InterceptorFilter` option path.
- **Risks**: Legacy surface can be mistakenly used for new code; partial-populated struct fields depend on interceptor type.
- **Study notes**: Prefer `Filter` over `InterceptorFilter`; this file is mostly backward-compatibility scaffolding.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/metadata_supplier.go`
- **Purpose**: Adapts gRPC metadata to OTel `TextMapCarrier` for context propagation.
- **Important symbols/config**:
  - `metadataSupplier` implementing `Get/Set/Keys`.
  - `inject()` writes outgoing trace context into `metadata.MD`.
  - `extract()` reads incoming trace context from `metadata.MD`.
- **Dependencies**: `context`, OTel `propagation`, gRPC `metadata`.
- **Integration role**: Core cross-process trace propagation bridge for client/server handlers.
- **Risks**: Carrier is case-insensitive per gRPC metadata rules; misuse of contexts could drop propagation if overwritten later.
- **Study notes**: Confirm intercepting layers preserve outgoing/incoming contexts after these helpers run.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/stats_handler.go`
- **Purpose**: Main instrumentation implementation for gRPC via `stats.Handler` (client + server tracing and metrics).
- **Important symbols/config**:
  - `NewServerHandler`, `NewClientHandler`.
  - `TagRPC`: parse method, apply filters, start spans, attach metric attrs/context.
  - `HandleRPC` + shared `(*config).handleRPC`: process gRPC stats events, set span attrs/status/end, record duration histogram(s).
  - Dual semconv support: old (`v1.37 rpcconv`), new (`v1.40 rpcconv`), or both (`rpc/dup`).
  - `canonicalString(grpc_codes.Code)` for semantic-convention status attribute values.
- **Dependencies**: OTel trace/metric/semconv, grpc stats/status/codes, internal method parser package.
- **Integration role**: Actual runtime hook that emits telemetry from gRPC traffic in Moby via vendored OpenTelemetry contrib package.
- **Risks**:
  - Semconv duplication mode may increase cardinality/volume.
  - Metric attributes from dynamic function may add high-cardinality tags if not controlled.
  - Error handling for instrument creation only calls `otel.Handle(err)`; failed metric instruments degrade observability silently.
  - `context.WithValue` typed key is safe locally, but hidden coupling exists between `TagRPC` and `HandleRPC`.
- **Study notes**: Validate deployed semconv mode, attribute cardinality, and histogram units (`seconds` new, `milliseconds` old) before comparing dashboards.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/version.go`
- **Purpose**: Declares instrumentation package version.
- **Important symbols/config**: `const Version = "0.68.0"`.
- **Dependencies**: None runtime; consumed by tracer/meter instrumentation metadata.
- **Integration role**: Stamped into telemetry scope version via `trace.WithInstrumentationVersion` and `metric.WithInstrumentationVersion`.
- **Risks**: Version drift between vendored code and external expectations can confuse debugging/comparison.
- **Study notes**: Use this constant when correlating emitted telemetry with upstream otelgrpc behavior/release notes.

