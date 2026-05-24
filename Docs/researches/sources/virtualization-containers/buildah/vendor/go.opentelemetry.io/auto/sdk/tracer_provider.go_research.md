# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go

Source group: `group-027864-f48c96e43fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/CONTRIBUTING.md`
- **Purpose:** Defines design priorities for `go.opentelemetry.io/auto/sdk`.
- **Important principles:** Ordered goals are (1) OpenTelemetry API compliance, (2) auto-instrumentation compatibility via OTLP JSON-serializable telemetry, (3) lightweight/minimal dependencies, (4) Go-friendly usability.
- **Dependencies/configuration:** Explicitly tied to `go.opentelemetry.io/otel` API contracts and `go.opentelemetry.io/auto` instrumentation expectations.
- **Integration role:** Serves as contributor guardrails so code changes preserve compatibility with global OTel APIs and eBPF/auto-instrumentation pipeline.
- **Risks:** Later goals (UX/simplicity) must not violate first two goals; dependency growth is a stated anti-goal.
- **Study notes:** Treat this as architectural policy, not just contribution etiquette.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/LICENSE`
- **Purpose:** Apache License 2.0 legal terms for this vendored module.
- **Important symbols/configuration:** Defines redistribution conditions, patent grant/termination, NOTICE handling, warranty disclaimer, liability limits.
- **Dependencies:** None in code; legal dependency for redistribution/compliance.
- **Integration role:** Governs how Buildah (and downstreams) can distribute/modify this vendored SDK.
- **Risks:** Non-compliance risk around preserving notices, marking modifications, and propagating license/NOTICE text.
- **Study notes:** For packaging/release work, verify license file inclusion and attribution obligations.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/VERSIONING.md`
- **Purpose:** States module versioning policy.
- **Important symbols/configuration:** Go modules + semantic import versioning; SemVer 2.0; `/vN` import path requirement for `v2+`; release artifacts published as GitHub releases.
- **Dependencies:** Policy depends on Go module semantics.
- **Integration role:** Sets upgrade/import expectations for consumers of this SDK.
- **Risks:** Major-version upgrade mistakes (missing `/vN`) would break consumers.
- **Study notes:** Use this to interpret compatibility promises during vendor bumps.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/doc.go`
- **Purpose:** Package-level behavior contract for `sdk`.
- **Important symbols/configuration:** `sdk` is “auto-instrumentable”; telemetry is handled by `go.opentelemetry.io/auto.Instrumentation` when present.
- **Dependencies:** References `go.opentelemetry.io/auto` and OTel interfaces.
- **Integration role:** Clarifies default runtime behavior: no instrumentation configured => SDK emits no telemetry.
- **Risks:** “No telemetry by default” can look like broken tracing unless operator enables instrumentation.
- **Study notes:** This default explains why app code may see spans but no exported data without auto-agent presence.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/limit.go`
- **Purpose:** Centralized span/event/link limit resolution from environment variables.
- **Important symbols/configuration:**
  - `maxSpan` global initialized at startup via `newSpanLimits()`.
  - `spanLimits` fields: `Attrs`, `AttrValueLen`, `Events`, `EventAttrs`, `Links`, `LinkAttrs`.
  - Env precedence examples: `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT` over `OTEL_ATTRIBUTE_COUNT_LIMIT`; similar pattern for value-length.
  - Defaults: mostly `128`, attribute value length `-1` (unlimited).
  - `firstEnv(default, keys...)` parses first set key; warns via `slog.Warn` on invalid integer.
- **Dependencies:** `os`, `strconv`, `log/slog`; OTel env var conventions.
- **Integration role:** Enforces runtime caps used by span/tracer code paths.
- **Risks:** Limits are read at init time (no dynamic reload); malformed env silently falls back after warning; negative values can imply unlimited where accepted.
- **Study notes:** Debug unexpected dropped attributes/events/links by checking env values at process start.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/span.go`
- **Purpose:** Implements runtime span behavior and OTLP-JSON-ready telemetry mutation/serialization.
- **Important symbols/configuration:**
  - `span` struct: embeds `noop.Span`, holds immutable `spanContext`, atomic `sampled`, mutex-protected `traces/span` payloads.
  - Sampling gate pattern: most mutators no-op when `!sampled`.
  - `SetAttributes`, `AddEvent`, `AddLink` enforce `maxSpan` limits and dropped counters.
  - `truncate(limit, s)` enforces attribute string length with UTF-8-aware handling.
  - `End()` flips sampled via `Swap(false)`, sets end timestamp, marshals `s.traces` to JSON, calls `ended(buf)` hook.
  - Testing/eBPF seam: package vars/functions `ended` and noinline wrapper methods.
  - `RecordError` maps errors to semconv exception attributes and optional stacktrace.
- **Dependencies:** OTel trace/attribute/codes/noop APIs, semconv v1.37.0, internal telemetry model, `encoding/json`, sync/atomic, runtime, utf8 utilities.
- **Integration role:** Core bridge from OTel span API calls to serialized telemetry consumed externally by auto-instrumentation/eBPF path.
- **Risks:**
  - `json.Marshal` error is ignored (`TODO`), risking silent drop/corrupt emission path.
  - Uses global limits (`maxSpan`) fixed at startup.
  - Event/link overflow drops head entries (ring-like behavior), which may discard earliest context.
  - UTF-8 truncation behavior differs between short-path and invalid-encoding path; must be understood for data fidelity.
- **Study notes:** Concurrency model is atomic sampled flag + mutex for payload mutation; good target for race/fuzz tests around truncation and limit boundaries.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/tracer.go`
- **Purpose:** Implements `trace.Tracer` start flow and initial trace/span payload creation.
- **Important symbols/configuration:**
  - `tracer` carries instrumentation scope metadata: `name`, `schemaURL`, `version`.
  - `Start(...)` asks eBPF hook (`start`) for parent/span contexts and sampling decision, then conditionally builds telemetry only when sampled.
  - `traces(...)` builds nested OTLP structure (`Traces -> ResourceSpans -> ScopeSpans -> Span`) and start timestamp.
  - Link limiting at span start: drops oldest links when capped; tracks `DroppedLinks`.
  - `spanKind(...)` maps OTel `trace.SpanKind` to internal telemetry enum.
- **Dependencies:** OTel trace/noop APIs and internal telemetry package.
- **Integration role:** Entry point connecting API span creation to instrumentation-provided context/sampling and serializable telemetry objects.
- **Risks:** Relies on external `start` hook correctness; if hook misbehaves, context/sampling integrity can fail. Integer bound handling is defensive but should stay aligned with telemetry field widths.
- **Study notes:** This file defines where sampling short-circuits allocation/work, critical for lightweight design goal.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go`
- **Purpose:** Provides global, auto-instrumentable `trace.TracerProvider`.
- **Important symbols/configuration:**
  - `TracerProvider()` returns singleton `tracerProviderInstance`.
  - `tracerProvider` embeds `noop.TracerProvider` and implements `Tracer(name, opts...)`.
  - `Tracer(...)` pulls instrumentation metadata from `trace.NewTracerConfig(opts...)` into returned `tracer`.
- **Dependencies:** OTel trace/noop APIs.
- **Integration role:** Public factory used by application/global OTel API; ensures created tracers carry scope metadata and participate in auto-instrumentation flow.
- **Risks:** Singleton/global usage means behavior is process-wide; default no-instrumentation case emits no trace telemetry (intentional but easy to misread).
- **Study notes:** Minimal provider implementation aligns with module goals: low dependency surface, defer heavy behavior to instrumentation hooks.

