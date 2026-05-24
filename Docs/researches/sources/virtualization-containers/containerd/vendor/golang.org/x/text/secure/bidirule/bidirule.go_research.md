# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-029177-fbcf3d4addff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

**Purpose**
Implements RFC 5893 BiDi validation for IDNA labels via a small state machine, plus helpers to classify label direction (`LTR` vs `RTL`) and a streaming `transform.Transformer` interface.

**Important symbols / configuration**
- `ErrInvalid`: canonical validation failure error.
- `ruleState` + `transitions`: DFA encoding RFC 5893 rules 2.1–2.6 for LTR/RTL labels.
- `exclusiveRTL`: enforces rule 2.4 (cannot mix `EN` and `AN` in RTL label).
- `Direction`, `DirectionString`: fast direction detection (RTL if any `R/AL/AN` seen).
- `Valid`, `ValidString`: one-shot full-label validation.
- `Transformer` (`state`, `seen`, `hasRTL`): incremental validator implementing `transform.Transformer`.
- `Span`, `Transform`, `advance`, `advanceString`, `isFinal`: core streaming/validation flow.
- `asciiTable` init cache: precomputed ASCII bidi properties for fast path.

**Dependencies**
- Stdlib: `errors`, `unicode/utf8`.
- External:
  - `golang.org/x/text/unicode/bidi` for character bidi class lookup/properties.
  - `golang.org/x/text/transform` for transformer contract and short src/dst errors.

**Integration role**
- Vendored utility likely used by IDNA/domain-name processing paths to reject labels violating bidi constraints.
- Supports both batch validation (`Valid*`) and pipeline integration (`transform.Transformer`) where input may arrive in chunks.

**Risks / edge cases**
- `Transformer` is stateful; caller must `Reset()` between independent labels.
- Incomplete UTF-8 returns “need more input” behavior in `advance*`; caller must handle `atEOF` correctly in `Span/Transform`.
- Invalid UTF-8 is treated as invalid even before RTL determination (explicit TODO questions correctness rationale).
- `hasRTL` field is currently unused (potential maintenance smell).
- Rule enforcement relies on bitmask transitions; future bidi class changes upstream could subtly affect behavior.

**Study notes**
- `Span` logic is key to understanding streaming semantics: distinguishes invalid, short source, and non-final state.
- The implementation allows some non-RTL-invalid paths to continue until RTL is observed (`isRTL()` gating in invalid transitions), reflecting RFC scope around bidi domain names.
- Performance points are explicitly documented: ASCII table cache and TODO to use `CompactClass` for further speedup.

