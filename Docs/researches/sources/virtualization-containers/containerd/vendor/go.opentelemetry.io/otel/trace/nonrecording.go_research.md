# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/nonrecording.go

Source group: `group-029094-c64d12a688e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/LICENSE](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/LICENSE)
- **Purpose:** Defines redistribution/legal terms for vendored `otel/trace` code.
- **Important symbols/configuration:** Apache License 2.0 terms (copyright + patent grant, redistribution conditions, warranty disclaimer), plus an additional Go Authors 3-clause BSD-style notice.
- **Dependencies:** Legal dependency for downstream distribution/compliance.
- **Integration role:** Governs how `containerd` can ship/modify this vendored package.
- **Risks:** Compliance risk if NOTICE/license propagation requirements are missed.
- **Study notes:** Treat as dual notice context in this directory; verify packaging includes required attribution text.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/README.md)
- **Purpose:** Minimal package entrypoint and pkg.go.dev badge.
- **Important symbols/configuration:** No API details beyond “Trace API” identity.
- **Dependencies:** Links to Go package docs.
- **Integration role:** Metadata/documentation only.
- **Risks:** Very low; no operational content.
- **Study notes:** Real design guidance is in `doc.go` and API source files.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/auto.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/auto.go)
- **Purpose:** Auto-instrumentable tracer/span implementation that can be driven by external eBPF auto-instrumentation.
- **Important symbols/configuration:** `newAutoTracerProvider`, `autoTracer.Start`, `autoSpan` methods, eBPF hook points `start`/`ended` (`go:noinline`), `maxSpan` env-derived limits (`OTEL_*_LIMIT` vars), conversion helpers (`conv*`, `truncate`).
- **Dependencies:** `attribute`, `codes`, `semconv/v1.40.0`, internal `telemetry` structs, `context`, `sync`, `atomic`, `json`.
- **Integration role:** Bridges API-level span operations into serialized telemetry payloads for auto SDK handling; enforces attribute/event/link limits at runtime.
- **Risks:** Silent fallback on invalid env values, ignored JSON marshal error in `end`, lock/atomic correctness critical, and drop policies can lose data under tight limits.
- **Study notes:** Key behavior centers on sampling gate (`sampled`), bounded buffers (drop-head for events/links), and UTF-8-safe truncation logic.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/config.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/config.go)
- **Purpose:** Option/config plumbing for tracer, span start/end, and event creation.
- **Important symbols/configuration:** `TracerConfig`, `SpanConfig`, `EventConfig`; option interfaces (`TracerOption`, `SpanStartOption`, `SpanEndOption`, `EventOption`); helpers `WithAttributes`, `WithTimestamp`, `WithStackTrace`, `WithLinks`, `WithNewRoot`, `WithSpanKind`, `WithInstrumentation*`, `WithSchemaURL`.
- **Dependencies:** `attribute` package set/merge APIs, `time`, `slices`.
- **Integration role:** Canonical API surface for instrumentation authors to specify metadata and runtime behavior.
- **Risks:** No validation/uniqueness enforcement at config construction (left to SDK/implementation); duplicate attrs can accumulate.
- **Study notes:** `WithInstrumentationAttributeSet` merge semantics are “last value wins” by construction via merge iterator ordering.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/context.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/context.go)
- **Purpose:** Context propagation helpers for current span/span-context.
- **Important symbols/configuration:** `ContextWithSpan`, `ContextWithSpanContext`, `ContextWithRemoteSpanContext`, `SpanFromContext`, `SpanContextFromContext`; private key `currentSpanKey`.
- **Dependencies:** Go `context`, `nonRecordingSpan`, `noopSpanInstance`.
- **Integration role:** Core mechanism for parent-child span linkage in user code and middleware.
- **Risks:** Context key collisions avoided via private type; nil-context fallback may hide missing instrumentation (returns noop span).
- **Study notes:** Remote context helper explicitly sets `remote=true` via `WithRemote(true)`.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/doc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/doc.go)
- **Purpose:** Package-level design docs and usage patterns.
- **Important symbols/configuration:** Guidance on acquiring `Tracer`, starting/ending spans, and API-implementation strategy via `embedded` interfaces.
- **Dependencies:** Conceptual references to `otel`, `embedded`, and `noop` packages.
- **Integration role:** Defines compatibility expectations for implementers in a non-standard API evolution model.
- **Risks:** Implementers embedding wrong interface may introduce runtime panics on minor upgrades.
- **Study notes:** Strong recommendation is embedding `trace/embedded` or `trace/noop`, not direct self-embedding of API interfaces.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/hex.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/hex.go)
- **Purpose:** Fast hex encode/decode lookup tables.
- **Important symbols/configuration:** `hexLU` (lowercase encode table), `hexRev` (256-byte decode/reject table using `0xff` sentinel).
- **Dependencies:** Used by ID parsing/formatting in `trace.go`.
- **Integration role:** Performance-critical primitive for trace/span ID conversion.
- **Risks:** Only lowercase hex accepted by decode table usage in parser paths.
- **Study notes:** Invalid detection uses high-nibble test on accumulated decode bytes for branch-light validation.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/nonrecording.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/nonrecording.go)
- **Purpose:** Minimal span wrapper that only carries `SpanContext`.
- **Important symbols/configuration:** `nonRecordingSpan` embedding `noopSpan` with override `SpanContext()`.
- **Dependencies:** Relies on noop span behavior for no-op methods.
- **Integration role:** Used for propagated contexts when recording is not active.
- **Risks:** Expected no-op behavior; misuse could confuse “present context” vs “recording span”.
- **Study notes:** Central to `ContextWithSpanContext` and noop tracer carry-forward behavior.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/noop.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/noop.go)
- **Purpose:** No-op tracer provider/tracer/span implementations.
- **Important symbols/configuration:** `NewNoopTracerProvider` (deprecated), `noopTracerProvider`, `noopTracer.Start`, `noopSpan` methods, `autoInstEnabled` pointer flag, `tracerProvider(autoEnabled *bool)` switch.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`, plus `newAutoTracerProvider`.
- **Integration role:** Safe default when no SDK installed; can dynamically route to auto-instrumentation provider when enabled.
- **Risks:** Global mutable `autoInstEnabled` relies on external instrumentation patching; behavior differs at runtime if toggled.
- **Study notes:** `Start` preserves existing `nonRecordingSpan` to keep remote/local span context continuity.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/provider.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/provider.go)
- **Purpose:** Defines `TracerProvider` API contract.
- **Important symbols/configuration:** `TracerProvider` interface with embedded `embedded.TracerProvider` and `Tracer(name, ...options)`.
- **Dependencies:** `embedded` package.
- **Integration role:** Primary injection point for instrumentation libraries to obtain scoped tracers.
- **Risks:** Interface may grow in minor releases; custom providers must follow embedded-interface guidance to avoid breakage.
- **Study notes:** Documentation emphasizes stable semantic identity via name/version/attributes options.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/span.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/span.go)
- **Purpose:** Defines `Span` API, span linkage model, and `SpanKind`.
- **Important symbols/configuration:** `Span` interface methods (`End`, `AddEvent`, `AddLink`, `RecordError`, `SetStatus`, etc.), `Link`, `LinkFromContext`, `SpanKind` constants, `ValidateSpanKind`, `SpanKind.String`.
- **Dependencies:** `context`, `attribute`, `codes`, `embedded`.
- **Integration role:** Core operation-level API used by all tracing instrumentation.
- **Risks:** Late attribute/link setting can miss sampler input; interface growth risk similar to provider/tracer.
- **Study notes:** `ValidateSpanKind` normalizes unknown values to `SpanKindInternal`.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/trace.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/trace.go)
- **Purpose:** Trace identity primitives and immutable `SpanContext` implementation.
- **Important symbols/configuration:** `TraceID`, `SpanID`, `TraceFlags` (`FlagsSampled`, `FlagsRandom`), hex parsers `TraceIDFromHex`/`SpanIDFromHex`, `SpanContextConfig`, `NewSpanContext`, `SpanContext` getters/withers/equality/JSON.
- **Dependencies:** `encoding/json`, `hexLU`/`hexRev` tables, `TraceState`.
- **Integration role:** Foundation for wire-compatible W3C trace context handling and in-process identity propagation.
- **Risks:** Parsers require exact lowercase hex lengths and reject all-zero IDs; callers must handle parse errors.
- **Study notes:** Parser optimization processes 4 hex chars at a time and uses bitwise invalidity aggregation.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/tracer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/tracer.go)
- **Purpose:** Defines `Tracer` interface (`Start` span creation).
- **Important symbols/configuration:** `Start(ctx, spanName, opts...)` semantics for parent inheritance and `WithNewRoot`.
- **Dependencies:** `context`, `embedded`.
- **Integration role:** Main factory path from instrumentation call sites to spans.
- **Risks:** Unended spans can leak resources (explicitly documented).
- **Study notes:** Best-practice guidance is to supply attributes at start for sampler visibility.

## FILE: [sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/tracestate.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/trace/tracestate.go)
- **Purpose:** W3C-compliant `tracestate` parser, validator, and immutable manipulation API.
- **Important symbols/configuration:** Limits/constants (`maxListMembers=32`), validators (`checkKey*`, `checkValue*`), `ParseTraceState`, `TraceState.String/Get/Walk/Insert/Delete/Len`, member dedupe/order semantics.
- **Dependencies:** `encoding/json`, `fmt`, `strings`.
- **Integration role:** Preserves vendor-specific cross-system trace metadata in `SpanContext`.
- **Risks:** Strict validation rejects non-compliant keys/values; `Insert` can evict right-most member at capacity; parse tolerates empty segments but errors on invalid members/duplicates.
- **Study notes:** `Insert` always moves new/updated key to front, matching W3C precedence/order rules.

