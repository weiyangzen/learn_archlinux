# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/baggage/context.go

Source group: `group-029052-b6725ad07fd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/baggage/README.md`

- **Purpose**: Minimal package landing page; only exposes pkg.go.dev badge/link.
- **Important symbols/config**: None in this file.
- **Dependencies**: External documentation endpoint (`pkg.go.dev`).
- **Integration role**: Discovery/entry point for vendored package docs, not runtime logic.
- **Risks**: No behavioral risk; documentation is effectively empty, so maintainers must read source for semantics.
- **Study notes**: Treat this README as pointer-only; actual spec behavior is implemented in `baggage.go`.

---

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/baggage/baggage.go`

- **Purpose**: Core OpenTelemetry baggage model and codec for W3C baggage header format: define members/properties, validate, parse, serialize, and enforce limits.
- **Important symbols/configuration**:
  - Limits: `maxMembers=64`, `maxBytesPerBaggageString=8192`.
  - Delimiters: `,` (member), `=` (key/value), `;` (property).
  - Types:
    - `Property {key,value,hasValue}`
    - `Member {key,value,properties,hasData}`
    - `Baggage {list baggage.List}`
  - Constructors/parsers:
    - `NewKeyProperty`, `NewKeyValueProperty`, `NewKeyValuePropertyRaw`
    - `NewMember`, `NewMemberRaw`
    - `New`, `Parse`
    - Internal parsers `parseMember`, `parsePropertyInternal`
  - Validation/encoding:
    - `validateKey`, `validateValue`, UTF-8 checks (`validateBaggageName/value`)
    - `valueEscape`, `shouldEscape`, character sets `safeKeyCharset`, `safeValueCharset`
  - Mutation/access:
    - `Member`, `Members`, `SetMember`, `DeleteMember`, `Len`, `String`.
- **Dependencies**:
  - Stdlib: `errors`, `fmt`, `net/url`, `strings`, `unicode/utf8`.
  - Internal OTel store: `go.opentelemetry.io/otel/internal/baggage` (`List`, `Item`, `Property`).
- **Integration role**:
  - Canonical baggage representation used by instrumentation and propagators.
  - Bridges W3C wire format and internal typed storage.
  - Applies OpenTelemetry policy divergence: duplicate keys resolved as **last-one-wins**.
- **Risks / edge cases**:
  - Map iteration order in Go is nondeterministic; truncation/drop order in `New()` and serialized order in `String()`/`Members()` are not stable.
  - `Parse()` and `New()` can return partial results with joined errors; callers must check both baggage and error.
  - `SetMember()` does not re-run full spec limit checks (count/bytes) itself; it only inserts/replaces.
  - Compatibility nuance: API allows UTF-8 keys/values (`Raw` constructors), but W3C serialization drops invalid wire keys (`String()` returns empty for invalid key).
  - Invalid UTF-8 after percent-decoding is replaced with `�` per spec handling.
- **Study notes**:
  - Distinguish “raw UTF-8 permissive API” vs “strict W3C wire constraints”.
  - Understand that parsing is fault-tolerant: invalid members skipped until limit/error conditions.
  - Read `New()` vs `Parse()` carefully; they enforce limits differently (post-build truncation vs streaming check).

---

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/baggage/context.go`

- **Purpose**: Context integration helpers for storing/removing/retrieving `Baggage`.
- **Important symbols/configuration**:
  - `ContextWithBaggage(parent, b)`
  - `ContextWithoutBaggage(parent)`
  - `FromContext(ctx)`.
- **Dependencies**:
  - Stdlib `context`
  - `go.opentelemetry.io/otel/internal/baggage` context/list helpers.
- **Integration role**:
  - Thin adapter layer ensuring baggage is carried in `context.Context`.
  - Explicit delegation comments indicate hook compatibility for OpenTracing bridge behavior.
- **Risks**:
  - Context immutability semantics apply; callers must pass returned context onward.
  - No validation at this layer; assumes `Baggage` already well-formed.
- **Study notes**:
  - This file is intentionally minimal; most semantics live in `baggage.go` and internal baggage package.

---

## FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/baggage/doc.go`

- **Purpose**: Package-level GoDoc summary.
- **Important symbols/configuration**: Declares package import path `go.opentelemetry.io/otel/baggage`.
- **Dependencies**: None beyond package declaration.
- **Integration role**: Documentation contract: baggage in context, propagation delegated to `otel/propagation`.
- **Risks**: None runtime; only high-level doc, does not encode constraints/limits.
- **Study notes**: Use this as conceptual entry point, then rely on `baggage.go` for exact behavior and limits.

