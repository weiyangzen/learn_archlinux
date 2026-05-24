# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/nonrecording.go

Source group: `group-037456-5026ff0a672e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/LICENSE`
- **Purpose:** Declares licensing terms for vendored `otel/trace` code (Apache-2.0 text plus an additional BSD-style Go Authors notice).
- **Important symbols/configuration:** Legal definitions, redistribution conditions, patent grant/termination, warranty/liability disclaimers.
- **Dependencies:** None (legal document).
- **Integration role:** Governs how this vendored package can be redistributed/modified inside `skopeo`.
- **Risks:** Compliance risk if NOTICE/license propagation requirements are missed in downstream redistribution.
- **Study notes:** Track this as third-party licensing metadata, not runtime behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/README.md`
- **Purpose:** Minimal package marker for Trace API with pkg.go.dev badge.
- **Important symbols/configuration:** None beyond package link.
- **Dependencies:** External docs (`pkg.go.dev`).
- **Integration role:** Human-facing entry point; no effect on build/runtime.
- **Risks:** Very sparse; developers must rely on code/docs elsewhere.
- **Study notes:** Use `doc.go` and source files for real API understanding.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/auto.go`
- **Purpose:** Implements auto-instrumentation-aware `TracerProvider`, `Tracer`, and recording `Span` behavior for the API layer.
- **Important symbols/configuration:** `newAutoTracerProvider`, `autoTracer.Start`, eBPF hook points `start`/`ended`, `autoSpan`, conversion helpers (`convAttrValue`, `convCappedAttrs`, `truncate`), `spanLimits` from `OTEL_*` env vars.
- **Dependencies:** `context`, `sync/atomic`, `encoding/json`, `runtime`, `semconv`, `codes`, `attribute`, and internal `trace/internal/telemetry`.
- **Integration role:** Bridges API calls into telemetry payloads (`telemetry.Traces`) and emits serialized span data for auto-instrumentation pipeline consumption.
- **Risks:** Silent JSON marshal error ignore in `end`; global mutable hooks/flags (`start`, `ended`, env limits) can complicate tests; dropped data under limits; stack trace capture cost.
- **Study notes:** Key flow is `Start -> sampled decision -> build telemetry -> mutate under lock -> End marshals + callback`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/config.go`
- **Purpose:** Defines option/config types for tracers, spans, and events.
- **Important symbols/configuration:** `TracerConfig`, `SpanConfig`, `EventConfig`; option interfaces (`TracerOption`, `SpanStartOption`, `SpanEndOption`, `EventOption`); builders (`WithAttributes`, `WithTimestamp`, `WithLinks`, `WithNewRoot`, `WithSpanKind`, instrumentation metadata options).
- **Dependencies:** `time`, `slices`, `attribute`.
- **Integration role:** Shared API option plumbing consumed by tracer/span implementations (`auto`, `noop`, SDKs).
- **Risks:** No validation/bounding at config-build stage by design; duplicate attributes allowed unless later normalized; option order affects merged instrumentation attrs.
- **Study notes:** This file is the canonical option semantics layer.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/context.go`
- **Purpose:** Context propagation helpers for current span/span context.
- **Important symbols/configuration:** `ContextWithSpan`, `ContextWithSpanContext`, `ContextWithRemoteSpanContext`, `SpanFromContext`, `SpanContextFromContext`.
- **Dependencies:** `context` package.
- **Integration role:** Core glue between instrumentation call stacks and trace state propagation.
- **Risks:** Uses `context.WithValue`; wrong context threading loses active span; nil context falls back to no-op span.
- **Study notes:** `nonRecordingSpan` is used to carry context without recording.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/doc.go`
- **Purpose:** Package-level API documentation and implementation guidance.
- **Important symbols/configuration:** Guidance on tracer acquisition, instrumentation naming/versioning, and interface-embedding strategy via `embedded` vs direct API embedding vs `noop`.
- **Dependencies:** Conceptual references to `otel`, `trace/embedded`, `trace/noop`.
- **Integration role:** Defines expected implementation compatibility model (methods may be added in minor releases).
- **Risks:** Incorrect embedding choice can cause runtime panics or upgrade fragility.
- **Study notes:** Critical for anyone implementing API interfaces, not just consuming them.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/hex.go`
- **Purpose:** Fast lookup tables for lowercase hex encode/decode.
- **Important symbols/configuration:** `hexLU` and `hexRev` constants.
- **Dependencies:** None.
- **Integration role:** Performance-critical utility for trace/span ID parsing/formatting in `trace.go`.
- **Risks:** Assumes lowercase hex input for valid decode path.
- **Study notes:** `hexRev` encodes invalid chars as `0xff` to enable bitwise invalidity checks.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/nonrecording.go`
- **Purpose:** Implements a minimal span wrapper that only carries `SpanContext`.
- **Important symbols/configuration:** `nonRecordingSpan` embedding `noopSpan`, overriding `SpanContext()`.
- **Dependencies:** Internal types from same package.
- **Integration role:** Used when context should propagate trace identity without recording operations.
- **Risks:** Easy to mistake for active span; all mutating span operations are no-ops.
- **Study notes:** Central to extraction/injection and noop tracer behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/noop.go`
- **Purpose:** No-op implementations of `TracerProvider`, `Tracer`, and `Span`.
- **Important symbols/configuration:** `NewNoopTracerProvider` (deprecated), `noopTracer.Start`, `noopSpan`, global `autoInstEnabled`, `noopSpan.tracerProvider`.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`.
- **Integration role:** Safe default when no SDK is installed; can switch to auto-instrumentation provider when `autoInstEnabled` is set.
- **Risks:** Deprecated constructor may persist in older call sites; auto-instrumentation behavior depends on external mutation of `autoInstEnabled`.
- **Study notes:** Start preserves existing `nonRecordingSpan` from context to maintain propagation.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/provider.go`
- **Purpose:** Declares `TracerProvider` interface contract.
- **Important symbols/configuration:** `Tracer(name, ...TracerOption)` plus embedded compatibility interface.
- **Dependencies:** `trace/embedded`.
- **Integration role:** Entry point for instrumentation libraries to obtain scoped tracers.
- **Risks:** Interface may grow in minor releases; custom implementations must follow embedding guidance.
- **Study notes:** Comments document identity semantics (name/version/schema/attrs).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/span.go`
- **Purpose:** Defines `Span` interface, `Link`, `SpanKind`, and helpers.
- **Important symbols/configuration:** Lifecycle methods (`End`, `AddEvent`, `RecordError`, etc.), `LinkFromContext`, `SpanKind*` constants, `ValidateSpanKind`, `SpanKind.String`.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`.
- **Integration role:** Core instrumentation contract for per-operation tracing behavior.
- **Risks:** Forgetting to `End` spans can leak resources in implementations; delayed link/attribute setting may miss head-sampling decisions.
- **Study notes:** SpanKind numeric values intentionally align with OTLP proto enum.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/trace.go`
- **Purpose:** Implements IDs/flags/span-context primitives and parsing/serialization logic.
- **Important symbols/configuration:** `TraceID`, `SpanID`, `TraceFlags` (`FlagsSampled`, `FlagsRandom`), hex parse functions (`TraceIDFromHex`, `SpanIDFromHex`), immutable `SpanContext` + `SpanContextConfig`.
- **Dependencies:** `encoding/json`, `hex` tables from `hex.go`.
- **Integration role:** Foundational data model used by all tracers/spans/propagators.
- **Risks:** Parsing rejects uppercase/non-compliant IDs; equality uses `TraceState.String()` normalization; invalid all-zero IDs explicitly rejected.
- **Study notes:** Parsing path is optimized via table lookup and bitwise invalid marker checks.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/tracer.go`
- **Purpose:** Declares `Tracer` interface and `Start` semantics.
- **Important symbols/configuration:** `Start(ctx, spanName, opts...)`; guidance on parenting, `WithNewRoot`, attribute-at-start recommendation.
- **Dependencies:** `context`, `embedded`.
- **Integration role:** Main API used by instrumentation to create spans.
- **Risks:** Not ending spans violates contract and may leak implementation resources.
- **Study notes:** Interface extension warning mirrors provider/span compatibility model.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/trace/tracestate.go`
- **Purpose:** Implements W3C `tracestate` parsing, validation, storage, and mutation.
- **Important symbols/configuration:** `TraceState`, `ParseTraceState`, `Insert`, `Delete`, `Get`, `Walk`; validators (`checkKey`, `checkValue`); limit `maxListMembers=32`.
- **Dependencies:** `encoding/json`, `strings`, `fmt`.
- **Integration role:** Carries vendor-specific distributed-tracing metadata in `SpanContext`.
- **Risks:** Strict spec validation rejects malformed keys/values; insert may evict right-most member when full; ordering semantics matter for interoperability.
- **Study notes:** `TraceState` is immutable-by-returned-copy style; operations preserve spec constraints.

