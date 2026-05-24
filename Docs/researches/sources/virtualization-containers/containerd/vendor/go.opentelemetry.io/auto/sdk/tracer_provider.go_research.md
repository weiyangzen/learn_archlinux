# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go

Source group: `group-029041-13d8aaea03ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/CONTRIBUTING.md`
- **Purpose:** Defines design priorities for `go.opentelemetry.io/auto/sdk` contributors.
- **Important symbols/config:** No code symbols; key policy is ordered goals: OpenTelemetry API compliance first, auto-instrumentation compatibility second, then lightweight deps/perf, then Go ergonomics.
- **Dependencies:** Anchors on `go.opentelemetry.io/otel` APIs and compatibility with `go.opentelemetry.io/auto` via OTLP-JSON-serializable telemetry.
- **Integration role:** Explains why this SDK is suitable as a global default when auto-instrumentation is active.
- **Risks:** Lower-priority usability/perf changes must not break API compliance or OTLP JSON compatibility.
- **Study notes:** Treat this as the architecture intent document for reviewing implementation tradeoffs.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/LICENSE`
- **Purpose:** Apache License 2.0 text governing use/distribution of this vendored module.
- **Important symbols/config:** Legal clauses, not code symbols.
- **Dependencies:** N/A technically; legal dependency for redistribution/compliance.
- **Integration role:** Containerd vendoring must preserve license/notice obligations when redistributing binaries/source.
- **Risks:** Compliance pitfalls: missing license copy, missing change notices, NOTICE handling, patent-claim termination trigger.
- **Study notes:** Keep as canonical legal baseline for downstream packaging and audits.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/VERSIONING.md`
- **Purpose:** Declares release/version policy for this module.
- **Important symbols/config:** Go module semantic import versioning (`/vN` for v2+), semver 2.0, GitHub release requirement.
- **Dependencies:** Go modules version semantics.
- **Integration role:** Signals how import paths and upgrades should be handled in dependents.
- **Risks:** Major-version upgrades may require import-path changes; vendored consumers can miss this if pinning loosely.
- **Study notes:** Use this when evaluating upgrade impact and compatibility expectations.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/doc.go`
- **Purpose:** Package-level behavior contract for `sdk`.
- **Important symbols/config:** `package sdk`; references `go.opentelemetry.io/auto.Instrumentation`.
- **Dependencies:** Depends conceptually on auto-instrumentation runtime presence.
- **Integration role:** Clarifies default behavior: no auto-instrumentation => no emitted telemetry.
- **Risks:** Easy to misdiagnose “no traces” as bug when instrumentation isn’t attached.
- **Study notes:** Read first to understand why SDK appears inert in normal runtime.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/limit.go`
- **Purpose:** Resolves span/event/link attribute limits from env vars at startup.
- **Important symbols/config:** `maxSpan` global, `spanLimits`, `newSpanLimits()`, `firstEnv()`. Env keys include `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`, `OTEL_*_VALUE_LENGTH_LIMIT`, event/link count keys.
- **Dependencies:** `os.Getenv`, `strconv.Atoi`, `log/slog`.
- **Integration role:** Central limit policy consumed by span/tracer conversion logic.
- **Risks:** Limits are read once at init (runtime env changes ignored); invalid env values silently fall back after warning; negative values imply “unlimited” in several paths.
- **Study notes:** Verify deployment env and startup ordering when debugging dropped telemetry.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/span.go`
- **Purpose:** Implements `trace.Span` behavior and conversion to internal OTLP-like telemetry structs.
- **Important symbols/config:** `span` struct (`sampled` atomic, mutex-guarded mutable telemetry), `SetStatus`, `SetAttributes`, `AddEvent`, `AddLink`, `RecordError`, `End`; helpers `convAttrValue`, `convCappedAttrs`, `truncate`, `convLink(s)`, `typeStr`.
- **Dependencies:** OTel APIs (`trace`, `attribute`, `codes`, `semconv`), internal `telemetry` model, `encoding/json`, `runtime`, UTF-8 handling.
- **Integration role:** Core bridge from API calls to serialized trace payload consumed by external auto-instrumentation/eBPF hook (`ended`).
- **Risks:** `json.Marshal` error intentionally ignored (`TODO`); event/link overflow uses drop-head policy (oldest removed); attribute truncation and invalid UTF-8 stripping can alter payload content; lock + sampled state transitions need care for concurrency assumptions.
- **Study notes:** Focus on limit enforcement and serialization boundary (`End()` -> `ended(buf)`) when tracing behavior differs from standard SDK exporters.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/tracer.go`
- **Purpose:** Implements `trace.Tracer` start path and initial span/trace structure construction.
- **Important symbols/config:** `tracer` fields (`name`, `schemaURL`, `version`), `Start`, hookable `start`/`t.start` noinline eBPF boundary, `traces(...)`, `spanKind(...)`, `intToUint32Bound`.
- **Dependencies:** OTel trace/noop APIs, internal `telemetry`, `time`, `math`.
- **Integration role:** Requests sampling/context from instrumentation hook, then conditionally builds telemetry only for sampled spans.
- **Risks:** If hook does not populate contexts/sampling correctly, spans may be inert or malformed; link dropping keeps tail portion when over limit (non-obvious ordering behavior).
- **Study notes:** This file is the primary control point for sampling and context handoff from external instrumentation.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go`
- **Purpose:** Exposes singleton auto-instrumentable `trace.TracerProvider`.
- **Important symbols/config:** `TracerProvider()`, global `tracerProviderInstance`, `tracerProvider.Tracer(...)` mapping tracer options into `tracer` metadata.
- **Dependencies:** OTel `trace` + `noop`.
- **Integration role:** Entry point expected to be used as process/global provider; creates tracers whose spans feed the auto SDK pipeline.
- **Risks:** Global singleton behavior can hide lifecycle assumptions; without instrumentation attached, provider intentionally emits nothing.
- **Study notes:** Pair with `doc.go` to understand default no-op-like runtime and with `tracer.go` for active path.

