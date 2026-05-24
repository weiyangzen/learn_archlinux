# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-037672-1c9f57bb8f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

### Purpose
Implements RFC 5893 BiDi label checks for IDNA-style domain labels, with both one-shot helpers (`Valid`, `ValidString`) and a streaming `transform.Transformer` implementation.

### Important symbols / configuration
- `ErrInvalid`: canonical validation error for BiDi-rule failure.
- FSM core:
  - `ruleState` (`ruleInitial`, `ruleLTR`, `ruleLTRFinal`, `ruleRTL`, `ruleRTLFinal`, `ruleInvalid`)
  - `transitions`: 2-branch transition table per state encoding RFC clauses 2.1–2.6.
- `exclusiveRTL`: bitmask enforcing RFC 2.4 mutual exclusion of `EN` and `AN` in RTL labels.
- Direction detection:
  - `Direction([]byte)`, `DirectionString(string)` classify label as RTL if any `R|AL|AN` seen.
- Validation API:
  - `Valid`, `ValidString` run full input and require final accepting state.
  - `Transformer` (`Transform`, `Span`, `Reset`) supports incremental/streaming validation.
- Performance path:
  - `asciiTable` precomputed in `init()` for fast ASCII bidi property lookup.

### Dependencies
- Stdlib: `errors`, `unicode/utf8`.
- External:
  - `golang.org/x/text/unicode/bidi` for bidi class/property lookup.
  - `golang.org/x/text/transform` for streaming transformer contract and short src/dst errors.

### Integration role
Vendored low-level policy module likely consumed by higher-level IDNA/domain normalization/validation paths in `x/text`-based code. It encapsulates RFC 5893 logic so callers can gate label acceptance without reimplementing bidi rules.

### Risks / edge cases
- Stateful usage risk: `Transformer` retains `state`/`seen`; callers must `Reset()` between independent labels/domains.
- Partial UTF-8 handling: `advance*` treats invalid UTF-8 as hard failure; incomplete trailing sequences are deferred (short source semantics).
- Rule scope nuance: when state becomes invalid on non-RTL content, code may defer hard failure until RTL relevance is established; this matches “Bidi domain name” targeting but is subtle.
- TODOs indicate known performance/behavior review points (`CompactClass`, UTF-8 comment questioning correctness).

### Study notes
- Read this as a compact DFA implementation of RFC text: transitions directly map to numbered RFC conditions.
- Acceptance states are `ruleLTRFinal`, `ruleRTLFinal`, plus `ruleInitial` (empty input accepted by `isFinal`).
- `seen` bitset serves dual purpose: RTL-detection and EN/AN exclusivity enforcement.

