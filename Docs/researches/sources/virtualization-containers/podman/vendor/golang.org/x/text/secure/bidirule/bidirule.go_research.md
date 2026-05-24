# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-035895-cfe6124a966e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

**Purpose**
- Implements RFC 5893 Bidi label validation for IDNA-style domain labels.
- Provides both simple validators (`Valid`, `ValidString`) and a streaming `transform.Transformer` implementation (`Transformer`) for incremental processing.

**Important symbols / configuration**
- `ErrInvalid`: canonical validation error for bidi-rule failure.
- `ruleState` + `transitions`: finite-state machine encoding RFC 5893 clauses:
  - Initial char must be `L` or `R/AL`.
  - Separate RTL/LTR allowed classes and end-of-label constraints.
- `exclusiveRTL`: enforces RFC 5893 §2.4 (`EN` and `AN` cannot coexist in RTL label).
- `Direction` / `DirectionString`: classify label as RTL if any `R`, `AL`, or `AN` appears; otherwise LTR.
- `Transformer` fields:
  - `state`: FSM state.
  - `seen`: bitset of seen bidi classes.
  - `hasRTL` exists but is unused in this file.
- `asciiTable` + `init()`: precomputed ASCII bidi properties for fast path.
- `advance` / `advanceString`: core scan logic (UTF-8 decode + FSM transitions).
- `isFinal`: accepts `ruleLTRFinal`, `ruleRTLFinal`, and `ruleInitial` (empty input).

**Dependencies**
- `golang.org/x/text/unicode/bidi`: bidi class lookup and direction properties.
- `golang.org/x/text/transform`: streaming transformer contracts and short-buffer errors.
- `unicode/utf8`: UTF-8 boundary handling.
- `errors`: error creation.

**Integration role**
- Vendored security/normalization primitive likely used by IDNA/domain handling paths in the broader `x/text` stack.
- Supplies both batch and streaming validation forms, so callers can validate full labels or validate while transforming buffered input.

**Risks / edge cases**
- Stateful transformer must be `Reset()` between independent labels; reuse without reset can leak state.
- Validation semantics differ for non-RTL labels until final checks; some invalid transitions only fail hard once RTL is known.
- UTF-8 handling has explicit TODO uncertainty (`advance` comment: “is this correct?”), indicating possible historical behavior concern.
- This validates label bidi rules, not full-domain sequencing constraints (e.g., cross-label digit/RTL ordering noted in comments).
- `hasRTL` appears unused, which may confuse maintainers or indicate leftover API/state design.

**Study notes**
- Read this as a DFA implementation of RFC clauses: comments map transition blocks directly to section numbers (2.1–2.6).
- Fast-path optimization is simple but material (`asciiTable`); useful pattern for other Unicode-heavy validators.
- `Span` behavior is subtle: distinguishes invalid input vs incomplete input (`ErrShortSrc`) when `atEOF=false`.

