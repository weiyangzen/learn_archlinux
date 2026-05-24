# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/trace_context.go

Source group: `group-029078-ff0ad369b655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/README.md`
- **Purpose:** Minimal package landing page for OpenTelemetry propagation module; mainly points to Go package docs.
- **Important symbols/configuration:** None in-file beyond package name and pkg.go.dev badge link.
- **Dependencies:** External docs hosting (`pkg.go.dev`).
- **Integration role:** Documentation stub in vendored dependency; no runtime effect.
- **Risks:** Sparse README means maintainers must rely on code/doc comments/specs for behavior details.
- **Study notes:** Treat this as an index, not authoritative implementation guidance.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/baggage.go`
- **Purpose:** Implements W3C Baggage propagation (`baggage` HTTP header) via `TextMapPropagator`.
- **Important symbols/configuration:** `Baggage` type; `baggageHeader="baggage"`; `maxMembers=64` (W3C limit); `Inject`, `Extract`, `Fields`; split extract paths `extractSingleBaggage` and `extractMultiBaggage`.
- **Dependencies:** `context`; `go.opentelemetry.io/otel/baggage` for parsing/building baggage; `internal/errorhandler` for non-fatal parse/build errors.
- **Integration role:** Adds user-defined key/value baggage into outbound carriers and restores it on inbound requests; supports multi-value headers when carrier implements `ValuesGetter` (e.g., `HeaderCarrier`).
- **Risks:** Invalid baggage is silently dropped after error handler call; multi-header merge truncates at 64 members; conflicting duplicate keys resolve per `baggage.New(...)` semantics (not redefined here).
- **Study notes:** Multi-value extraction behavior is important for real HTTP stacks where repeated header lines may appear.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/doc.go`
- **Purpose:** Package-level docs defining scope: OpenTelemetry context propagation for W3C Trace Context and W3C Baggage.
- **Important symbols/configuration:** Package comment only.
- **Dependencies:** References W3C specs by URL.
- **Integration role:** Clarifies intended propagator standards for this module.
- **Risks:** No operational detail; actual behavior must be verified in concrete propagator files.
- **Study notes:** Useful as canonical statement of supported propagation standards in this vendored version.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/propagation.go`
- **Purpose:** Defines core propagation abstractions and common carriers.
- **Important symbols/configuration:** `TextMapCarrier` (`Get/Set/Keys`), `ValuesGetter` (`Values`), `TextMapPropagator` (`Inject/Extract/Fields`); `MapCarrier`; `HeaderCarrier` adapter for `http.Header`; `NewCompositeTextMapPropagator`.
- **Dependencies:** `context`, `net/http`.
- **Integration role:** Foundation layer used by concrete propagators (`TraceContext`, `Baggage`), including composition of multiple propagators with deterministic inject/extract order and deduplicated `Fields`.
- **Risks:** `Fields()` dedup uses map iteration so output order is non-deterministic; carrier implementations must handle key casing/semantics appropriately (especially HTTP).
- **Study notes:** `ValuesGetter` is key extension point enabling correct parsing of repeated headers.

## `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/propagation/trace_context.go`
- **Purpose:** Implements W3C Trace Context propagation using `traceparent` and `tracestate`.
- **Important symbols/configuration:** `TraceContext` type; constants `traceparentHeader`, `tracestateHeader`, `supportedVersion=0`, `maxVersion=254`; `Inject`, `Extract`, `Fields`; helpers `extractPart`, `upperHex`.
- **Dependencies:** `context`, `encoding/hex`, `fmt`, `strings`; `go.opentelemetry.io/otel/trace`.
- **Integration role:** Preserves distributed trace continuity across process boundaries by serializing/deserializing remote `SpanContext`.
- **Risks:** Strict parser rejects uppercase hex and malformed/unsupported versions; for version `00`, rejects extra fields and reserved bits; tracestate parse errors are intentionally ignored (spec-compliant), which can hide metadata issues while still continuing traceparent propagation.
- **Study notes:** Inject masks trace flags to spec-defined bits (`sampled`, `random`), preventing propagation of unknown flags; extract marks context as remote (`Remote=true`) when valid.

