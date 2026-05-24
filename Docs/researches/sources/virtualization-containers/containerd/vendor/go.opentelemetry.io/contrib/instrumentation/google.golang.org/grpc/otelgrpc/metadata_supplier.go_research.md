# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/metadata_supplier.go

Source group: `group-029043-37400d408ebf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/LICENSE`
- Purpose: Declares third-party licensing terms for vendored `otelgrpc` code; required for redistribution/compliance.
- Important symbols/configuration: Contains Apache License 2.0 terms plus an additional Go Authors BSD-style notice block.
- Dependencies: Legal dependency, not runtime code dependency.
- Integration role: Enables containerd vendoring to legally include and distribute this instrumentation package.
- Risks: Compliance risk if downstream packaging omits this file/notice requirements; mixed-license text means both notice sets must be preserved.
- Study notes: Treat as provenance/compliance artifact; track in SBOM/license scans.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/config.go`
- Purpose: Defines the instrumentation configuration model and `Option` pattern used by client/server stats handlers.
- Important symbols/configuration: `config` struct, `Option`/`optionFunc`, `newConfig`, `parseSemconvMode`, `With*` option constructors, `Event` (`ReceivedEvents`, `SentEvents`), `ScopeName`.
- Dependencies: OpenTelemetry APIs (`otel`, `trace`, `metric`, `propagation`, `attribute`), gRPC `stats`, stdlib `context/os/strings`.
- Integration role: Central policy/config entrypoint consumed by `NewServerHandler` and `NewClientHandler`; controls provider injection, filters, semconv mode, span/metric attrs, and public-endpoint behavior.
- Risks: `OTEL_SEMCONV_STABILITY_OPT_IN` parsing is string-based and accepts only `rpc/dup` or `rpc/old`; unknown values silently fall back to new semconv. Deprecated interceptor options still exposed and could confuse adopters. `WithSpanAttributes` replaces (not appends) existing span attrs.
- Study notes: Semconv migration path is explicit (`new`, `old`, `dup`); this is the key compatibility switch for metric naming/shape.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/doc.go`
- Purpose: Package-level usage doc for `otelgrpc`.
- Important symbols/configuration: Points users to `NewClientHandler` with `grpc.WithStatsHandler` and `NewServerHandler` with server stats handler wiring.
- Dependencies: Documentation references `google.golang.org/grpc`.
- Integration role: Establishes that stats handlers are the intended integration surface (not legacy interceptors).
- Risks: Minimal; only risk is user misunderstanding if they rely on deprecated interceptor patterns.
- Study notes: Useful as quick orientation to intended API path.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/interceptor.go`
- Purpose: Helper logic for attribute/status mapping used by gRPC instrumentation.
- Important symbols/configuration: `serverAddrAttrs(hostport)` and `serverStatus(*status.Status)`.
- Dependencies: `net`, `strconv`, OTEL `attribute/codes/semconv`, gRPC `codes/status`.
- Integration role: Supplies normalized server address/port attributes and server-side span status mapping invoked from stats handling.
- Risks: Host/port parsing fallback may lose `server.port` when input is malformed/non-numeric; status mapping marks only a subset of gRPC codes as span errors (intentional per semantic convention, but can surprise operators).
- Study notes: `server.address` is always attempted; aligns with semconv requirement.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/interceptorinfo.go`
- Purpose: Defines legacy interceptor metadata types.
- Important symbols/configuration: `InterceptorType` enum and `InterceptorInfo` union-like struct.
- Dependencies: `google.golang.org/grpc` server info types.
- Integration role: Backward-compat support for deprecated interceptor filter APIs (`InterceptorFilter` in `config.go`).
- Risks: Deprecated path can diverge from stats-handler behavior over time.
- Study notes: Relevant mainly for migration audits; not core to current stats-handler flow.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/metadata_supplier.go`
- Purpose: Bridges gRPC metadata and OpenTelemetry text-map propagation.
- Important symbols/configuration: `metadataSupplier` implementing `propagation.TextMapCarrier`; `inject` and `extract`.
- Dependencies: OTEL `propagation`, gRPC `metadata`, stdlib `context`.
- Integration role: Handles trace context propagation into outgoing metadata (client) and extraction from incoming metadata (server).
- Risks: Carrier uses first value on `Get`, so multi-value metadata keys are collapsed for propagation reads; mutates metadata map in-context, so callers relying on strict immutability assumptions may be surprised.
- Study notes: Core for cross-service trace continuity; verify propagator selection via `WithPropagators`.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/stats_handler.go`
- Purpose: Implements gRPC `stats.Handler` client/server instrumentation for tracing and duration metrics.
- Important symbols/configuration: `serverHandler`, `clientHandler`, `NewServerHandler`, `NewClientHandler`, `TagRPC`, `HandleRPC`, shared `(*config).handleRPC`, `canonicalString`; semconv dual-emission support via `semconvMode` (`new/old/dup`).
- Dependencies: OTEL tracing/metrics/semconv (`v1.40.0` and legacy `v1.37.0/rpcconv`), gRPC `stats/codes/status`, internal method parser (`internal.ParseFullMethod*`), stdlib `time/strconv/context`.
- Integration role: Main runtime hook point; starts spans, sets attributes/status, injects/extracts context, and records duration histograms with explicit buckets.
- Risks: Metric attribute cardinality can grow (custom attrs + server addr/port + dynamic attrs), impacting backend cost/perf. `WithPublicEndpoint` alters trace topology (new root + link) and can change service maps. If instrumentation creation fails, errors are only sent to `otel.Handle`, potentially silent depending handler setup.
- Study notes: `handleRPC` records duration in seconds for new metric and milliseconds for old metric compatibility; semconv mode is crucial during migration to avoid dashboard breaks.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc/version.go`
- Purpose: Single source of instrumentation library version string.
- Important symbols/configuration: `const Version = "0.68.0"`.
- Dependencies: None beyond package usage.
- Integration role: Passed into tracer/meter instrumentation metadata (`WithInstrumentationVersion`) for observability attribution.
- Risks: Version drift if vendored code changes without updating this constant could mislabel telemetry.
- Study notes: Useful for correlating emitted telemetry with upstream `otelgrpc` release behavior.

