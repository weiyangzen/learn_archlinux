# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/tracing/constants.go

Source group: `group-032866-bf80ea1d69e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/tracing/constants.go`

**Purpose**
Defines shared enum-like constants for tracing semantics: span role (`SpanKind`) and outcome (`SpanStatus`).

**Important symbols / configuration**
- `type SpanKind int` with values:
  - `SpanKindInternal = 1`
  - `SpanKindServer = 2`
  - `SpanKindClient = 3`
  - `SpanKindProducer = 4`
  - `SpanKindConsumer = 5`
- `type SpanStatus int` with values:
  - `SpanStatusUnset = 0`
  - `SpanStatusError = 1`
  - `SpanStatusOK = 2`

**Dependencies**
- No imports; pure type/constant declarations.

**Integration role**
- Provides stable contract values consumed by `SpanOptions.Kind` and `Span.SetStatus(...)` in tracing APIs.
- Encodes semantics compatible with common distributed tracing backends (role + status).

**Risks**
- Numeric constants are part of behavioral contract; changing values can break adapters/interop.
- `int`-based enums are not type-safe against invalid values at runtime.

**Study notes**
- This file is the semantic vocabulary for span classification and status across the package.
- Useful anchor when mapping Azure SDK tracing to OpenTelemetry-style concepts.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/tracing/tracing.go`

**Purpose**
Implements a minimal tracing abstraction layer (provider → tracer → span) with no-op defaults, so Azure SDK components can emit traces without depending directly on a concrete tracing backend.

**Important symbols / configuration**
- Provider layer:
  - `ProviderOptions` (currently placeholder for future expansion).
  - `NewProvider(newTracerFn, options)` stores factory callback.
  - `Provider.NewTracer(module, version)` returns backend tracer or zero-value no-op tracer.
- Tracer layer:
  - `TracerOptions{ SpanFromContext func(context.Context) Span }`.
  - `NewTracer(newSpanFn, options)` wires creation and context lookup hooks.
  - `Tracer.Start(ctx, spanName, options)` clones options, appends tracer-level attrs, creates span if enabled.
  - `Tracer.SetAttributes(attrs...)` stores default attrs for all future spans from this tracer.
  - `Tracer.Enabled()` checks `newSpanFn != nil`.
  - `Tracer.SpanFromContext(ctx)` returns backend span from context or no-op span.
  - `SpanOptions{ Kind SpanKind, Attributes []Attribute }`.
- Span layer:
  - `SpanImpl` function slots: `End`, `SetAttributes`, `AddEvent`, `SetStatus`.
  - `NewSpan(impl)` wraps backend implementation.
  - `Span` methods guard nil function pointers, yielding no-op behavior by default.
- Attributes:
  - `Attribute{ Key string, Value any }` with documented supported primitive types.

**Dependencies**
- Imports only `context`.
- Depends on local package types: `SpanKind`, `SpanStatus`, `Attribute`.

**Integration role**
- Acts as an adapter boundary between Azure SDK instrumentation points and concrete tracer implementations.
- Vendor placement in Moby means container-related code can compile with tracing hooks present, even if runtime tracing is disabled.

**Risks**
- `Tracer.SetAttributes` mutates shared slice state; concurrent mutation/read from reused tracer may race if caller does not synchronize.
- Attr merge behavior in `Start` appends tracer attrs after per-span attrs; documented “overwrite by key” is delegated to backend, not enforced here.
- Zero-value/no-op fallbacks can hide missing tracer wiring unless callers check `Enabled()`.
- `Attribute.Value any` allows arbitrary types, increasing backend formatting inconsistency risk.

**Study notes**
- Design favors dependency inversion via callbacks over direct OpenTelemetry types.
- Key pattern: safe zero-values + optional hooks to avoid hard runtime requirements.
- `module`/`version` parameters in `NewTracer` suggest per-library instrumentation identity propagation.

