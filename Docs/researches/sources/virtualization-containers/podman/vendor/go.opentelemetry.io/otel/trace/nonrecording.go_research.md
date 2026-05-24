# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/nonrecording.go

Source group: `group-035552-a24ff7780ff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/LICENSE`
- **Purpose:** Declares legal terms for this vendored `otel/trace` code (Apache-2.0 text plus an additional Go Authors BSD-style notice).
- **Important symbols/configuration:** No code symbols; key obligations are license preservation, NOTICE handling, modification notices, and patent-termination clause.
- **Dependencies:** Legal dependency for redistribution/compliance, not runtime.
- **Integration role:** Governs how Podman can ship/modify this vendored module.
- **Risks:** Compliance risk if notices/terms are omitted in redistribution.
- **Study notes:** Track both license blocks when auditing third-party notices.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/README.md`
- **Purpose:** Minimal package entry for Trace API with pkg.go.dev badge.
- **Important symbols/configuration:** None.
- **Dependencies:** External docs link only.
- **Integration role:** Documentation pointer, not functional logic.
- **Risks:** Very limited local guidance; must rely on code/doc.go for behavior.
- **Study notes:** Treat as index, not design documentation.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/auto.go`
- **Purpose:** Auto-instrumentation tracer/span implementation bridging API calls to an eBPF/auto SDK path.
- **Important symbols/configuration:**
  - `newAutoTracerProvider`, `autoTracerProvider`, `autoTracer`, `autoSpan`.
  - Hook points: `(*autoTracer).start`, `(*autoSpan).ended` (`go:noinline`, expected override).
  - Limits via env-resolved `maxSpan`/`spanLimits` (`OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`, etc.).
  - Conversion helpers: `convAttrValue`, `convCappedAttrs`, `convLink(s)`, `truncate`.
- **Dependencies:** `attribute`, `codes`, `semconv/v1.40.0`, `embedded`, internal `telemetry`, stdlib sync/atomic/json/time/runtime.
- **Integration role:** Produces OTEL trace payload (`telemetry.Traces`), serializes on `End`, emits to auto-instrumentation backend via `ended(buf)`.
- **Risks:**
  - `json.Marshal` error ignored in `end` (`TODO` present).
  - Correctness depends on external hook wiring (`start`, `ended`, `autoInstEnabled` path in `noop.go`).
  - Locking/atomic interplay is careful but critical for race safety.
  - Attribute/event/link caps can silently drop telemetry.
- **Study notes:** This is the highest-value file for runtime behavior, sampling gates, and data-loss semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/config.go`
- **Purpose:** Option/config model for tracer/span/event creation (`With*` APIs).
- **Important symbols/configuration:**
  - Config structs: `TracerConfig`, `SpanConfig`, `EventConfig`.
  - Option interfaces/types: `TracerOption`, `SpanStartOption`, `SpanEndOption`, `EventOption`.
  - APIs: `WithAttributes`, `WithTimestamp`, `WithStackTrace`, `WithLinks`, `WithNewRoot`, `WithSpanKind`, `WithInstrumentationVersion`, `WithInstrumentationAttributes`, `WithSchemaURL`.
  - `mergeSets` duplicate-resolution rule: later attributes win.
- **Dependencies:** `attribute`, `time`, `slices`.
- **Integration role:** Common configuration surface consumed by tracer/span implementations (including `auto.go` and noop paths).
- **Risks:** No validation/bounds in config constructors; downstream implementation must enforce caps/uniqueness.
- **Study notes:** Central for understanding API ergonomics and instrumentation metadata semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/context.go`
- **Purpose:** Context propagation helpers for current span/span context.
- **Important symbols/configuration:** `ContextWithSpan`, `ContextWithSpanContext`, `ContextWithRemoteSpanContext`, `SpanFromContext`, `SpanContextFromContext`, internal key `currentSpanKey`.
- **Dependencies:** `context`, plus `nonRecordingSpan`/`noopSpanInstance`.
- **Integration role:** Core mechanism for parent-child span linkage across call boundaries.
- **Risks:** Incorrect context handling in callers leads to broken trace relationships.
- **Study notes:** `SpanFromContext(nil)` safely returns noop span, avoiding nil panics.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/doc.go`
- **Purpose:** Package-level API guidance and compatibility strategy for implementers.
- **Important symbols/configuration:** Explains embedded-interface pattern (`trace/embedded`) and implementation choices (compile-fail vs panic vs delegate to noop).
- **Dependencies:** Documentation references `otel`, `trace/noop`, `trace/embedded`.
- **Integration role:** Defines expectations for third-party tracer/provider implementations under non-standard interface evolution.
- **Risks:** Implementers ignoring this can ship runtime panics on minor API upgrades.
- **Study notes:** Critical for maintainers implementing custom providers/spans.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/hex.go`
- **Purpose:** Fast hex encoding/decoding lookup tables.
- **Important symbols/configuration:** `hexLU` (encode), `hexRev` (decode/validation via `0xff` invalid marker).
- **Dependencies:** None beyond package consumers.
- **Integration role:** Performance primitive used by ID/flag parse/format functions in `trace.go`.
- **Risks:** Table integrity is critical; corruption breaks ID parsing globally.
- **Study notes:** Validation trick (`upper bits` check) depends on `0xff` sentinel design.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/nonrecording.go`
- **Purpose:** Minimal non-recording span wrapper around `SpanContext`.
- **Important symbols/configuration:** `nonRecordingSpan` embedding `noopSpan`, overriding `SpanContext()`.
- **Dependencies:** `noopSpan`.
- **Integration role:** Used for propagation-only contexts (`ContextWithSpanContext`), preserving IDs without recording.
- **Risks:** Easy to confuse with fully no-op span behavior; this one still carries meaningful context.
- **Study notes:** Key to remote/parent propagation semantics.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/noop.go`
- **Purpose:** No-op provider/tracer/span implementations; also auto-instrumentation switchpoint.
- **Important symbols/configuration:**
  - `NewNoopTracerProvider` (deprecated in favor of `trace/noop` package).
  - `noopTracerProvider`, `noopTracer`, `noopSpan`, `noopSpanInstance`.
  - `autoInstEnabled` + `noopSpan.tracerProvider()` selects auto tracer provider when enabled.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`, and `newAutoTracerProvider`.
- **Integration role:** Safe default when no SDK configured; preserves non-recording span from context on `Start`.
- **Risks:** Global mutable `autoInstEnabled` influences provider selection; behavior depends on external auto-instrumentation attachment.
- **Study notes:** This file explains why API calls can still route into auto tracer without explicit SDK wiring by app code.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/provider.go`
- **Purpose:** Defines `TracerProvider` interface contract.
- **Important symbols/configuration:** `TracerProvider.Tracer(name, ...TracerOption)` and embedded `embedded.TracerProvider`.
- **Dependencies:** `trace/embedded`.
- **Integration role:** Root factory abstraction for instrumentation libraries; source of scoped tracers.
- **Risks:** Interface may grow in minor releases; custom implementations must embed correctly to avoid breakage.
- **Study notes:** Naming/version/scope guidance here informs stable instrumentation identity.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/span.go`
- **Purpose:** Defines `Span` interface, `Link`, and `SpanKind` semantics.
- **Important symbols/configuration:**
  - Span lifecycle/mutation methods (`End`, `AddEvent`, `SetAttributes`, `SetStatus`, etc.).
  - `LinkFromContext`, `ValidateSpanKind`, `SpanKind.String`.
  - `SpanKind*` constants aligned with OTEL proto values.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`.
- **Integration role:** Main instrumentation surface used by traced operations.
- **Risks:** Caller misuse (not ending spans, late attribute/link setting) can leak resources or reduce sampler visibility.
- **Study notes:** Comments explicitly prioritize setting attributes/links at start for head-sampling effectiveness.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/trace.go`
- **Purpose:** Core trace identity/state types (`TraceID`, `SpanID`, `TraceFlags`, `SpanContext`) and hex parsing/JSON encoding.
- **Important symbols/configuration:**
  - Validation errors: invalid hex/length/all-zero IDs.
  - Bit flags: `FlagsSampled`, `FlagsRandom`.
  - Constructors/modifiers: `TraceIDFromHex`, `SpanIDFromHex`, `NewSpanContext`, `With*` methods.
- **Dependencies:** `encoding/json`, `hexLU/hexRev` from `hex.go`, `TraceState`.
- **Integration role:** Canonical carrier for trace propagation and sampling bits.
- **Risks:** Parsing rejects uppercase/noncompliant IDs; upstream integrations must normalize to W3C-compliant lowercase hex.
- **Study notes:** `SpanContext` is immutable-by-copy style; update methods return new values.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/tracer.go`
- **Purpose:** Defines `Tracer` interface and span-start contract.
- **Important symbols/configuration:** `Tracer.Start(ctx, spanName, ...SpanStartOption)`.
- **Dependencies:** `context`, `embedded`, option types from `config.go`.
- **Integration role:** Entry point instrumentation code calls to create spans.
- **Risks:** API states spans must be ended; failing to do so may leak resources in implementations.
- **Study notes:** `WithNewRoot` and start-time `WithAttributes` behavior materially affect parentage and sampling.

## FILE: `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/trace/tracestate.go`
- **Purpose:** W3C `tracestate` parser/validator/manipulator with immutable-style operations.
- **Important symbols/configuration:**
  - Limits/errors: `maxListMembers=32`, `errInvalidKey/value/member`, duplicates, over-capacity.
  - APIs: `ParseTraceState`, `String`, `Get`, `Walk`, `Insert`, `Delete`, `Len`.
  - Validation helpers for key/value grammar (`checkKey`, `checkValue`, tenant/system forms).
- **Dependencies:** `encoding/json`, `fmt`, `strings`.
- **Integration role:** Maintains vendor-specific propagation metadata within `SpanContext`.
- **Risks:** Strict grammar means malformed upstream headers fail parse; insertion may evict right-most entry when at capacity.
- **Study notes:** `Insert` moves new/updated member to front per W3C ordering requirements.

