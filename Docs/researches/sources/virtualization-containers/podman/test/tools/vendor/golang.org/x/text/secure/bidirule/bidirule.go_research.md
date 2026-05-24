# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/secure/bidirule/bidirule.go

Source group: `group-035066-86e493f2fc3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/secure/bidirule/bidirule.go`

**Purpose**
- Implements RFC 5893 bidirectional (Bidi) validation for IDNA labels.
- Exposes both one-shot validators (`Valid`, `ValidString`) and streaming validation via a `transform.Transformer` (`Transformer` type).

**Important symbols / configuration**
- `ErrInvalid`: canonical validation error for Bidi rule failure.
- State machine core:
  - `ruleState` enum (`ruleInitial`, `ruleLTR`, `ruleLTRFinal`, `ruleRTL`, `ruleRTLFinal`, `ruleInvalid`).
  - `transitions`: two-branch transition table per state enforcing RFC constraints (first char class, allowed classes, valid ending classes).
- `exclusiveRTL`: bitmask enforcing RFC 5893 §2.4 mutual exclusion of `EN` and `AN` in RTL labels.
- Direction helpers:
  - `Direction([]byte)`, `DirectionString(string)` classify label as LTR vs RTL by scanning for `R/AL/AN`.
- Validation helpers:
  - `Valid`, `ValidString` perform full parse and final-state check.
  - `Transformer.Span`/`Transform` support incremental processing with `atEOF` semantics.
- Performance optimization:
  - `asciiTable [128]bidi.Properties` precomputed in `init()` for fast ASCII path.

**Dependencies**
- `golang.org/x/text/unicode/bidi`: bidi class lookup and direction classes.
- `golang.org/x/text/transform`: transformer interface and short src/dst errors.
- stdlib: `errors`, `unicode/utf8`.

**Integration role**
- Vendored test/tool dependency under Podman’s tree; likely used by IDNA/text processing paths in tooling tests rather than Podman runtime core.
- Provides reusable transformer semantics compatible with Go’s `transform` pipeline patterns.

**Risks / edge cases**
- Invalid UTF-8 is always treated as invalid (`sz == 1` path), with an in-code TODO questioning correctness for non-RTL cases.
- Partial UTF-8 handling returns “incomplete” (`sz == 0`) and relies on caller `atEOF` discipline.
- `Transform` truncates processing when `dst < src`, forcing `ErrShortDst`; misuse may hide later invalid bytes until subsequent calls.
- Rule enforcement is label-scoped; callers must split domain labels correctly before applying.
- TODO notes indicate possible performance headroom (`CompactClass`).

**Study notes**
- The implementation is a compact DFA over bidi classes plus a seen-class bitset (`seen`) for cross-character constraints.
- `isFinal()` allows `ruleInitial`, meaning empty input is accepted by this file’s logic.
- Behavior differs for RTL relevance: transition failures in non-RTL context can defer hard failure unless RTL classes were seen (`isRTL()` checks).

