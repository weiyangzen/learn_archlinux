# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go

Source group: `group-034123-a973e45b2267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/CONTRIBUTING.md`
- **Purpose:** Defines design priorities for `go.opentelemetry.io/auto/sdk`: OpenTelemetry API compliance first, auto-instrumentable/OTLP-JSON-serializable telemetry second, then lightweight runtime/dependencies, then user-friendly API ergonomics.
- **Important symbols/configuration:** No code symbols; key contract is priority order `compliance -> instrumentability -> lightweight -> usability`.
- **Dependencies:** Conceptually depends on `go.opentelemetry.io/otel` API and compatibility with `go.opentelemetry.io/auto` instrumentation pipeline.
- **Integration role:** Sets contributor constraints for this vendored SDK so future changes do not break OTel API behavior or auto-instrumentation expectations.
- **Risks:** Contributor changes that improve ergonomics but add heavy deps or non-OTLP-compatible output would violate core goals.
- **Study notes:** Treat this file as architectural intent for reviewing behavior in `span.go`/`tracer.go` (especially serialization and minimalism choices).

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/LICENSE`
- **Purpose:** Apache License 2.0 terms for this module.
- **Important symbols/configuration:** Legal clauses: copyright grant, patent grant with termination on patent litigation, redistribution conditions, NOTICE handling, warranty/liability disclaimer.
- **Dependencies:** None in code; legal dependency for downstream redistribution/compliance.
- **Integration role:** Governs how Moby can vendor, modify, and redistribute this SDK.
- **Risks:** Non-compliance risk if license/notice propagation requirements are missed in redistribution workflows.
- **Study notes:** For source research, track whether vendor update tooling preserves LICENSE/NOTICE artifacts.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/VERSIONING.md`
- **Purpose:** Declares module versioning policy (Go modules + semantic import versioning + SemVer 2.0 + GitHub releases).
- **Important symbols/configuration:** `/vN` import-path rule for major versions `v2+`.
- **Dependencies:** Tied to Go module ecosystem behavior.
- **Integration role:** Signals compatibility expectations when Moby updates vendored versions.
- **Risks:** Major-version upgrades can require import-path changes and potentially broader refactors.
- **Study notes:** When auditing vendor bumps, verify module path/version alignment with semantic import versioning rules.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/doc.go`
- **Purpose:** Package doc: this SDK is auto-instrumentable; telemetry is processed by `go.opentelemetry.io/auto.Instrumentation` when present; otherwise default behavior is no telemetry emission.
- **Important symbols/configuration:** Package-level behavior contract for `sdk`.
- **Dependencies:** `go.opentelemetry.io/auto` instrumentation presence determines runtime effect.
- **Integration role:** Clarifies why SDK can be “quiet” unless external instrumentation hooks are active.
- **Risks:** Operators may expect telemetry without realizing instrumentation must be attached.
- **Study notes:** Use this to interpret nil/no-op patterns and deferred export behavior in implementation files.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/limit.go`
- **Purpose:** Resolves span/event/link limits from env vars at startup into global `maxSpan`.
- **Important symbols/configuration:** `spanLimits`, `maxSpan`, `newSpanLimits`, `firstEnv`; env keys include `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_SPAN_EVENT_COUNT_LIMIT`, `OTEL_EVENT_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_LINK_COUNT_LIMIT`, `OTEL_LINK_ATTRIBUTE_COUNT_LIMIT`.
- **Dependencies:** `os.Getenv`, `strconv.Atoi`, `log/slog` for invalid-value warnings.
- **Integration role:** Central configuration source used by span/tracer logic to enforce OTel limits and truncation behavior.
- **Risks:** Invalid env values silently fall back to defaults (with warning only); startup-time global capture means runtime env changes won’t apply.
- **Study notes:** Key to understanding dropped counters in `span.go` and link handling in `tracer.go`.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/span.go`
- **Purpose:** Implements span runtime behavior: status/attrs/events/links/name updates, error recording, truncation, and final JSON serialization on `End`.
- **Important symbols/configuration:** `span` struct (`sampled` atomic gate, mutex, `telemetry.Traces`/`telemetry.Span` pointers), `SetAttributes`, `RecordError`, `AddEvent`, `AddLink`, `End`, `truncate`, `convAttrValue`, `convCappedAttrs`, `ended` hook.
- **Dependencies:** OTel APIs (`trace`, `attribute`, `codes`, `semconv`), internal telemetry model (`go.opentelemetry.io/auto/sdk/internal/telemetry`), `encoding/json`, `runtime` stack capture, UTF-8 utilities.
- **Integration role:** Core bridge from OTel span API calls to JSON-serializable OTLP-like telemetry payloads for eBPF/auto-instrumentation handling.
- **Risks:** `json.Marshal` error is ignored (`TODO`), global limits are process-wide/static, event/link overflow drops oldest entries (head-drop), potential contention from per-span mutex under high mutation rates.
- **Study notes:** Sampling short-circuits almost all work; dropped counters are first-class telemetry signals; truncation is UTF-8-aware with invalid-byte stripping only on truncation path.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/tracer.go`
- **Purpose:** Implements tracer `Start` flow, delegates sampling/context decisions to external hook, and builds initial telemetry span/traces structures when sampled.
- **Important symbols/configuration:** `tracer` fields (`name`, `schemaURL`, `version`), `Start`, `start` hook, `traces`, `spanKind`, `intToUint32Bound`.
- **Dependencies:** OTel `trace`/`noop`, internal telemetry package, time/math; hook is designed for eBPF-provided behavior.
- **Integration role:** Entry point translating OTel start semantics into SDK span object plus instrumentation-managed context/sampling.
- **Risks:** If external `start` hook is absent/misconfigured, sampling/context may be wrong; link dropping logic keeps tail segment when capped, which may differ from some expectations.
- **Study notes:** Separation between control-plane (`start` hook decision) and data-plane (`traces` construction) is central to auto-instrumentation architecture.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go`
- **Purpose:** Exposes singleton `TracerProvider()` returning auto-instrumentable provider and creates tracers with instrumentation metadata.
- **Important symbols/configuration:** `TracerProvider()`, `tracerProviderInstance`, `tracerProvider.Tracer`, propagation of `InstrumentationVersion` and `SchemaURL`.
- **Dependencies:** OTel `trace` and `noop`.
- **Integration role:** Public SDK entrypoint intended for use as global OTel provider while allowing external instrumentation to process produced telemetry.
- **Risks:** Singleton/global usage can hide configuration assumptions; without active instrumentation, users may see no emitted trace telemetry (as documented).
- **Study notes:** Metadata wiring here feeds scope fields in `tracer.traces`, affecting downstream attribution and schema interpretation.

