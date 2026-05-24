# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-034341-47cb59edccdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

### Purpose
Implements RFC 5893 Bidi Rule validation for IDNA labels, including:
- Direction classification (`LTR` vs `RTL`) for labels.
- Stateful validation via a finite-state machine (FSM).
- Streaming compatibility through `transform.Transformer`.

### Important Symbols / Configuration
- `ErrInvalid`: returned when label violates Bidi Rule.
- FSM types:
  - `ruleState` (`ruleInitial`, `ruleLTR`, `ruleLTRFinal`, `ruleRTL`, `ruleRTLFinal`, `ruleInvalid`)
  - `ruleTransition` and `transitions` table: core RFC rule encoding.
- `exclusiveRTL`: bitmask enforcing RFC 5893 [2.4] mutual exclusion (`EN` and `AN` cannot both appear in RTL labels).
- Direction APIs:
  - `Direction([]byte)`, `DirectionString(string)` detect RTL presence (`R`, `AL`, `AN`).
- Validation APIs:
  - `Valid([]byte)`, `ValidString(string)` single-shot validation.
  - `Transformer` with `Transform`, `Span`, `Reset`, `isFinal`.
- Performance optimization:
  - `asciiTable [128]bidi.Properties` precomputed in `init()` for fast ASCII path.

### Dependencies
- Stdlib: `errors`, `unicode/utf8`.
- External:
  - `golang.org/x/text/transform` for streaming transform contract and short src/dst errors.
  - `golang.org/x/text/unicode/bidi` for bidi class lookup and direction enums.

### Integration Role
- Vendored text-security primitive likely used by higher-level IDNA/domain processing paths.
- Supports both:
  - Pure validation calls (`Valid*`) for full-label checks.
  - Incremental decoding/validation (`Transformer`) when input may arrive in chunks.
- Handles partial UTF-8 in streaming mode (`ErrShortSrc` path) while preserving state.

### Risks / Edge Cases
- Stateful object: `Transformer` must be `Reset()` between unrelated labels; reuse without reset can leak `seen/state`.
- Behavior on invalid UTF-8 is strict (treated invalid); comment notes uncertainty (`TODO: is this correct?`).
- `Span` semantics depend on `atEOF`; callers can mis-handle incomplete trailing UTF-8 if EOF signaling is wrong.
- Non-RTL labels may pass despite some transition failures until RTL determination is clear (`isRTL()` gating in invalid path), which is intentional but subtle.
- TODO-noted potential optimization (`CompactClass`) indicates current implementation may leave performance on table for non-ASCII-heavy text.

### Study Notes
- Read this as a table-driven FSM implementation of RFC clauses [2.1]–[2.6], with comments directly mapping each transition block to RFC conditions.
- `isFinal()` allows `ruleInitial`, meaning empty input is considered final by transformer logic; verify upstream expectations around empty label handling.
- `Transform` copies source bytes unchanged; this is a validator transformer, not a normalizing transformer.

