# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/baggage/context.go

Source group: `group-037444-e52da5ac5ece`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/baggage/README.md`

### Purpose
Minimal package landing page for `go.opentelemetry.io/otel/baggage`, mainly linking to Go package docs (`pkg.go.dev` badge).

### Important symbols/configuration
No code or configuration; just heading + badge URL.

### Dependencies
External doc endpoint: `https://pkg.go.dev/go.opentelemetry.io/otel/baggage`.

### Integration role
Acts as vendor-copied package metadata/readme, not runtime logic.

### Risks
Low technical risk; documentation is effectively empty, so maintainers must rely on source/docs elsewhere.

### Study notes
Use `doc.go` and `baggage.go` as primary API/spec behavior references; README adds no behavioral detail.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/baggage/baggage.go`

### Purpose
Implements OpenTelemetry baggage data model and W3C baggage header parsing/serialization:
- `Property` (member metadata),
- `Member` (key/value + properties),
- `Baggage` (collection with limits and context-facing operations).

### Important symbols/configuration
- Limits:
  - `maxMembers = 64`
  - `maxBytesPerBaggageString = 8192`
- Delimiters:
  - `,` member separator, `=` key/value separator, `;` property separator.
- Core constructors/parsers:
  - `NewKeyProperty`, `NewKeyValueProperty`, `NewKeyValuePropertyRaw`
  - `NewMember`, `NewMemberRaw`
  - `Parse` for full baggage-string
  - `New` for building `Baggage` from `Member`s
- Mutation/query:
  - `Baggage.Member`, `Members`, `SetMember`, `DeleteMember`, `Len`, `String`
- Validation/encoding internals:
  - `validateKey`, `validateValue`, UTF-8 checks (`validateBaggageName/value`)
  - `valueEscape`, `shouldEscape`
  - `parsePropertyInternal`, `parseMember`
  - `replaceInvalidUTF8Sequences` (invalid decoded UTF-8 replaced with `�`)
- Error model:
  - typed sentinel errors (`errInvalidKey`, `errBaggageBytes`, etc.), combined via `errors.Join` for partial-success parsing/truncation reporting.
- Duplicate key behavior:
  - Last-one-wins (explicit OpenTelemetry divergence from permissive W3C duplicate semantics).

### Dependencies
- Stdlib: `errors`, `fmt`, `net/url`, `strings`, `unicode/utf8`.
- Internal package: `go.opentelemetry.io/otel/internal/baggage` for storage type bridge (`baggage.List`, `baggage.Item`, property conversions).

### Integration role
This is the main vendor implementation that higher layers use to:
1. parse incoming propagated baggage headers,
2. enforce OpenTelemetry/W3C constraints and limits,
3. serialize baggage for outbound propagation,
4. interoperate with internal context/list representation.

### Risks
- Map iteration order is nondeterministic; when truncating in `New` by count/bytes, dropped keys are effectively arbitrary.
- `SetMember` does not re-run `member.validate()`; it only checks `hasData`, assuming callers built valid members through constructors.
- `String()` output member order is map-dependent, so header ordering is unstable.
- Partial parse behavior keeps valid members and accumulates errors; callers must check returned error even when baggage is non-empty.
- UTF-8 recovery (`�` substitution) can mask upstream encoding defects if not monitored.

### Study notes
- Distinguish “raw” APIs (UTF-8 inputs) vs encoded APIs (W3C percent-encoded value expectations).
- Behavior intentionally balances strict parsing with resilience: invalid members are skipped, not fatal to whole parse.
- Internal conversion helpers (`fromInternalProperties`, `asInternal`) are key to understanding boundary between public and internal baggage representations.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/baggage/context.go`

### Purpose
Context integration helpers for storing/removing/retrieving baggage in `context.Context`.

### Important symbols/configuration
- `ContextWithBaggage(parent, b)`
- `ContextWithoutBaggage(parent)`
- `FromContext(ctx)`

All delegate to `go.opentelemetry.io/otel/internal/baggage` context/list hooks.

### Dependencies
- Stdlib: `context`
- Internal: `go.opentelemetry.io/otel/internal/baggage`

### Integration role
Bridges public `Baggage` type to context propagation mechanism while preserving internal bridge hooks (notably OpenTracing bridge behavior per comments).

### Risks
- Behavior depends on internal package hooks; vendor upgrades there can change context semantics.
- `FromContext` returns wrapper over internal list; callers should treat returned value as API object and avoid assumptions about ordering.

### Study notes
- This file is intentionally thin; real semantics for context storage/retrieval live in internal baggage package.
- Public API stability is here; implementation variability is in delegated internals.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/baggage/doc.go`

### Purpose
Package-level documentation: baggage is stored/retrieved via context; propagation handled by `otel/propagation`.

### Important symbols/configuration
No runtime symbols; package doc comment only.

### Dependencies
Mentions external package contract: `go.opentelemetry.io/otel/propagation`.

### Integration role
Defines conceptual boundary:
- this package = data model + context attachment,
- propagation package = wire transmission.

### Risks
Low; only risk is misunderstanding if readers expect propagation logic in this package.

### Study notes
Use this as architectural cue when navigating vendor tree: parsing/serialization lives here, transport propagators live elsewhere.

