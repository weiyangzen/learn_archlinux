# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/version.go

Source group: `group-034138-472212d8b26c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/LICENSE`

- **Purpose**: Declares redistribution, modification, patent, warranty, and liability terms for this vendored bridge code.
- **Important symbols/configuration**: Legal terms only; no runtime symbols.
- **Dependencies**: Legal dependency on Apache 2.0 terms, plus an additional Go Authors BSD-style notice block included at the end.
- **Integration role**: Governs how this vendored subtree can be used/distributed within Moby builds and downstream artifacts.
- **Risks**: Compliance risk if license text/notice retention rules are not followed (especially Apache §4 notice propagation and attribution handling).
- **Study notes**: Treat as compliance artifact; verify packaging pipelines preserve required license/notice material.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/README.md`

- **Purpose**: Minimal package identifier for the OpenTelemetry/OpenCensus bridge and pkg.go.dev link.
- **Important symbols/configuration**: None.
- **Dependencies**: References external docs site (`pkg.go.dev`) only.
- **Integration role**: Documentation pointer; no behavior impact.
- **Risks**: Very low; lacks local usage details, so maintainers must read source/docs elsewhere.
- **Study notes**: Use as entry breadcrumb, not as implementation guidance.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/config.go`

- **Purpose**: Defines bridge configuration model and option pattern for trace/metric bridge constructors.
- **Important symbols/configuration**:
  - `scopeName`: instrumentation scope string (`go.opentelemetry.io/otel/bridge/opencensus`).
  - `traceConfig{tp trace.TracerProvider}` defaulting to `otel.GetTracerProvider()`.
  - `TraceOption` interface + `traceOptionFunc` adapter.
  - `WithTracerProvider(tp)` to inject non-global provider.
  - `metricConfig` / `MetricOption` placeholders (no concrete metric options here).
- **Dependencies**: `go.opentelemetry.io/otel`, `go.opentelemetry.io/otel/trace`.
- **Integration role**: Centralizes option application for trace bridge creation; enables host app control over tracer provider.
- **Risks**: If caller does not pass `WithTracerProvider`, behavior depends on current global OTel provider.
- **Study notes**: Metric option API appears intentionally future-proofed; currently unused in `NewMetricProducer`.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/doc.go`

- **Purpose**: Package-level migration guidance and explicit bridge limitations.
- **Important symbols/configuration**: Narrative guidance only; no executable symbols.
- **Dependencies**: Conceptual dependency on both OpenCensus globals and OpenTelemetry SDK/exporters.
- **Integration role**: Defines intended migration sequence: configure OTel, install bridge, migrate instrumentation gradually, remove bridge.
- **Risks**:
  - Global capture side effects: bridge can ingest telemetry from all OC-using libs (including unexpected ones).
  - Trace limitations: OC `NewContext` interop constraint, custom sampler conversion unsupported.
  - Metric limitations: dropped `GaugeDistribution`; dropped histogram `SumOfSquaredDeviation`.
- **Study notes**: This file is the authoritative statement of known behavioral gaps; use it to set migration expectations.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/metric.go`

- **Purpose**: Implements an OTel `metric.Producer` that reads OpenCensus metrics and converts them into OTel metric data.
- **Important symbols/configuration**:
  - `type MetricProducer struct { manager *metricproducer.Manager }`.
  - `NewMetricProducer(...MetricOption)` returns producer bound to `metricproducer.GlobalManager()`.
  - `Produce(ctx)`:
    - pulls all OC producers via `GetAll()`,
    - reads OC metrics (`Read()`),
    - converts via `internal.ConvertMetrics`,
    - emits one `metricdata.ScopeMetrics` with scope name/version.
- **Dependencies**:
  - OpenCensus: `go.opencensus.io/metric/metricdata`, `metricproducer`.
  - OpenTelemetry SDK: `sdk/metric`, `sdk/metric/metricdata`, `sdk/instrumentation`.
  - Internal converter: `internal/ocmetric`.
- **Integration role**: Adapter layer for OTel SDK metric pipeline to ingest OC global metrics.
- **Risks**:
  - Uses OC global manager; broad collection scope and potential surprise ingestion.
  - `MetricOption` currently not used in constructor logic.
  - Returns conversion error even when partial data may exist; callers must handle mixed success/error semantics.
- **Study notes**: Key flow is “collect all OC producers -> convert -> expose as single OTel scope.”

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/trace.go`

- **Purpose**: Installs OC trace bridge and provides span context conversion helpers.
- **Important symbols/configuration**:
  - `InstallTraceBridge(opts...)`: sets `octrace.DefaultTracer` globally.
  - `newTraceBridge(opts)`: builds tracer from configured provider and bridge scope/version.
  - `OTelSpanContextToOC`, `OCSpanContextToOTel`: explicit context conversion APIs.
- **Dependencies**:
  - OpenCensus: `go.opencensus.io/trace`.
  - OTel: `go.opentelemetry.io/otel/trace`.
  - Internal adapters: `internal`, `internal/oc2otel`, `internal/otel2oc`.
- **Integration role**: Main trace migration hook; reroutes OC span creation/reporting into OTel tracer.
- **Risks**:
  - Global mutable side effect (`octrace.DefaultTracer` overwrite) affects process-wide OC behavior.
  - Conversion incompatibilities are delegated to internal handlers; edge cases depend on adapter behavior.
- **Study notes**: This is the critical “switch” point for OC tracing migration in mixed-instrumentation apps.

## `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/bridge/opencensus/version.go`

- **Purpose**: Exposes bridge version string.
- **Important symbols/configuration**: `Version() string` returns hardcoded `"1.43.0"`.
- **Dependencies**: None.
- **Integration role**: Used in instrumentation metadata (`trace.WithInstrumentationVersion`, metric scope version).
- **Risks**: Hardcoded value can drift from vendored module version if not updated consistently.
- **Study notes**: Track this when auditing telemetry metadata consistency across vendored upgrades.

