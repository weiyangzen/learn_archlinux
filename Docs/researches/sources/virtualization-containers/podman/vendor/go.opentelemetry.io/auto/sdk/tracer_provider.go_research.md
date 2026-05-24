# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go

Source group: `group-035531-4543a1a6c5e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/CONTRIBUTING.md`

- **Purpose**: Defines design priorities for this SDK: OpenTelemetry API compliance first, auto-instrumentation compatibility second, then lightweight/runtime-efficiency, then developer ergonomics.
- **Important symbols/config**: References required API surface from `go.opentelemetry.io/otel`; requires telemetry to be serializable as OTLP JSON for auto-instrumentation handoff.
- **Dependencies**: Conceptual dependency on `go.opentelemetry.io/auto` and OTLP JSON ecosystem.
- **Integration role**: Explains why this SDK is suitable as a default global SDK when auto-instrumentation is present.
- **Risks**: Priorities can conflict (e.g., ergonomics vs strict compatibility/perf). If future changes add dependencies, it can violate stated lightweight goals.
- **Study notes**: Treat this as architecture intent; validate implementation against these four ordered constraints.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/LICENSE`

- **Purpose**: Apache-2.0 license text for vendored module.
- **Important symbols/config**: Redistribution conditions (include license, mark modifications, preserve notices, handle `NOTICE`).
- **Dependencies**: Legal/compliance dependency for downstream redistribution and packaging.
- **Integration role**: Governs how Podman/vendor tree can ship and modify this SDK.
- **Risks**: Compliance gaps during repackaging (missing notices, missing modification markers) are the main operational risk.
- **Study notes**: For distro/release workflows, ensure license/notice propagation checks exist.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/VERSIONING.md`

- **Purpose**: States module versioning policy.
- **Important symbols/config**: Go module semantic import versioning, SemVer 2.0, `/vN` path for v2+, GitHub release for each release.
- **Dependencies**: Go modules semantics.
- **Integration role**: Sets expectations for upgrade behavior and import-path stability.
- **Risks**: Vendor updates across major versions require import-path awareness; policy drift vs actual tags/releases can cause confusion.
- **Study notes**: Cross-check vendored commit/tag when auditing compatibility.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/doc.go`

- **Purpose**: Package-level behavior contract.
- **Important symbols/config**: `sdk` package is “auto-instrumentable”; if no `go.opentelemetry.io/auto.Instrumentation` is attached, it emits no telemetry by default.
- **Dependencies**: Depends on external auto-instrumentation runtime to process emitted data.
- **Integration role**: Clarifies “silent by default unless instrumented” behavior for adopters.
- **Risks**: Users may expect telemetry without external instrumentation and misdiagnose as SDK failure.
- **Study notes**: Keep this behavior in mind when testing locally; absence of data may be expected.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/limit.go`

- **Purpose**: Resolves span/event/link attribute and count limits from environment variables at startup.
- **Important symbols/config**:
  - Global `maxSpan = newSpanLimits()` snapshot.
  - Env keys: `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_SPAN_EVENT_COUNT_LIMIT`, `OTEL_EVENT_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_LINK_COUNT_LIMIT`, `OTEL_LINK_ATTRIBUTE_COUNT_LIMIT`.
  - `firstEnv(default, keys...)` selects first non-empty valid integer; logs warning on parse errors.
- **Dependencies**: `os.Getenv`, `strconv.Atoi`, `log/slog`.
- **Integration role**: Central policy input used by span/tracer conversion logic for capping/dropping telemetry.
- **Risks**:
  - Limits are read once at package init; runtime env changes do not apply.
  - Invalid env values silently fall back (with warning), which can hide misconfiguration.
- **Study notes**: For deterministic tests, set env before process start/import.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/span.go`

- **Purpose**: Implements `trace.Span` behavior and conversion of span data into internal OTLP-like telemetry structures, including end-of-span serialization.
- **Important symbols/config**:
  - `span` struct: immutable `spanContext`, atomic `sampled`, mutex-protected mutable telemetry state.
  - Core methods: `SetStatus`, `SetAttributes`, `AddEvent`, `RecordError`, `AddLink`, `SetName`, `End`.
  - Conversion helpers: `convAttrValue`, `convAttrs`, `convCappedAttrs`, `convLink(s)`, `spanKind` mapping counterpart in tracer.
  - `truncate(limit, s)` applies UTF-8-aware string truncation for attribute values.
  - Hook points: `(*span).ended` / package var `ended` (test/eBPF interception).
- **Dependencies**:
  - OTel APIs: `trace`, `attribute`, `codes`, `semconv`, `noop`.
  - Internal model: `go.opentelemetry.io/auto/sdk/internal/telemetry`.
  - Stdlib: `encoding/json`, `sync`, `atomic`, `runtime`, UTF-8/string utilities.
- **Integration role**:
  - Finalizes telemetry as JSON (`json.Marshal(s.traces)`) and passes bytes to instrumentation hook.
  - Enforces limits from `maxSpan` for attrs/events/links and dropped counters.
  - Keeps a no-op-like behavior when not sampled or span is nil.
- **Risks**:
  - `json.Marshal` error is ignored (`TODO` present), so serialization failures are silent.
  - Event/link overflow policy drops oldest entries (head-drop), which may surprise consumers expecting first-N retention.
  - `RecordError` stacktrace buffer is fixed (2048 bytes), so traces can truncate.
  - Global `maxSpan` means static limit config after startup.
- **Study notes**:
  - Concurrency model is careful (atomic gate + mutex); `End` is idempotent via `sampled.Swap(false)`.
  - Understand `internal/telemetry` schema to verify OTLP JSON fidelity.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/tracer.go`

- **Purpose**: Implements `trace.Tracer.Start` and constructs telemetry span envelopes with instrumentation scope metadata.
- **Important symbols/config**:
  - `tracer{name, schemaURL, version}` from tracer provider config.
  - `Start(...)` calls eBPF/test hook `t.start(...)` to obtain parent/span contexts and sampling decision.
  - `traces(...)` builds `telemetry.Traces -> ResourceSpans -> ScopeSpans -> Span`.
  - `spanKind(...)` maps OTel span kind enum to internal telemetry enum.
  - Hook points: `(*tracer).start` / package var `start`.
- **Dependencies**:
  - OTel `trace`/`noop`.
  - Internal `telemetry`.
  - Stdlib `context`, `time`, `math`.
- **Integration role**:
  - Bridges runtime instrumentation decisioning into SDK span creation.
  - Applies initial attribute/link caps and dropped counters at span start.
- **Risks**:
  - Sampling/context source is external hook; if hook is absent/misbehaving, span behavior may be unexpected.
  - Timestamp fallback to `time.Now()` may differ from external clocking assumptions.
- **Study notes**:
  - Critical to inspect eBPF side implementation of `start` for full control flow and ABI expectations.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go`

- **Purpose**: Exposes singleton auto-instrumentable `trace.TracerProvider`.
- **Important symbols/config**:
  - `TracerProvider()` returns global `tracerProviderInstance`.
  - `tracerProvider.Tracer(name, opts...)` creates `tracer` carrying instrumentation scope name/version/schema URL.
- **Dependencies**: OTel `trace` and `noop`.
- **Integration role**: Entry point for applications using global OTel APIs; wires tracer identity metadata into created spans.
- **Risks**:
  - Singleton/global provider behavior can complicate tests if callers assume isolated providers.
  - Without external instrumentation, provider emits no effective telemetry (per package contract).
- **Study notes**: Pair with `doc.go` expectations; this is intentionally minimal and defers real processing outward.

