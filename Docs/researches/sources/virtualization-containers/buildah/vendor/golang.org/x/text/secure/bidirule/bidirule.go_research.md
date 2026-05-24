# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-028138-1d951d2eaecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

**Purpose**
- Implements RFC 5893 BiDi label validation for IDNA-style domain labels.
- Provides both one-shot validators (`Valid`, `ValidString`) and a streaming `transform.Transformer` implementation (`Transformer`).

**Important symbols / configuration**
- `ErrInvalid`: canonical validation failure.
- FSM core:
  - `ruleState` (`ruleInitial`, `ruleLTR`, `ruleLTRFinal`, `ruleRTL`, `ruleRTLFinal`, `ruleInvalid`)
  - `transitions`: state machine encoded as bitmask-based transitions over `bidi.Class`.
- `exclusiveRTL`: enforces RFC 5893 rule 2.4 (`EN` and `AN` cannot both appear in RTL labels).
- Direction helpers:
  - `Direction([]byte)`, `DirectionString(string)` classify labels as LTR/RTL by scanning for `R|AL|AN`.
- Streaming API:
  - `Transform`, `Span`, `Reset`, internal `advance` / `advanceString`, and `isFinal`.
- Perf optimization:
  - `asciiTable` precomputes bidi properties for ASCII code points (fast path).

**Dependencies**
- `golang.org/x/text/unicode/bidi`: bidi property lookup and class constants.
- `golang.org/x/text/transform`: transformer interface and short-buffer/source signaling.
- `unicode/utf8`, `errors` from stdlib.

**Integration role**
- Security/normalization guard in domain-name processing paths (likely IDNA handling in callers).
- Fits transform pipelines: can be composed with other `transform.Transformer` stages while preserving incremental processing semantics.

**Risks / edge cases**
- Stateful transformer: forgetting `Reset()` between independent labels can cause cross-label contamination (`state`, `seen`).
- UTF-8 behavior is strict: invalid sequences fail immediately; incomplete trailing sequence returns short-source behavior until EOF.
- `advance` marks `ruleInvalid` on disallowed classes; final validity is enforced via `isFinal()` and `Span` EOF semantics.
- TODOs indicate potential uncertainty/perf debt:
  - Comment questions correctness of always rejecting invalid UTF-8 early.
  - `CompactClass` optimization not implemented.

**Study notes**
- This file is effectively an FSM compiler for RFC rules 2.1–2.6; reading `transitions` side-by-side with RFC text is the fastest way to verify correctness.
- `Direction*` is classification-only, not full validation; callers still need `Valid*` / `Transformer`.
- `ruleInitial` being accepted in `isFinal()` implies empty input is treated as final-valid by this package behavior.

