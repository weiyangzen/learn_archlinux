# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go

Source group: `group-035832-117687282291`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go`

### Purpose
Implements a parser for HTTP Structured Field Values (SFV, RFC 9651-style grammar) in Go. It provides:
- Low-level `consume*` functions that parse prefixes and return `(consumed, rest, ok)`.
- Public `Parse*` helpers that require full-string consumption and return typed values (or callbacks for composite types).

### Important Symbols / Configuration
- Character-class helpers: `isLCAlpha`, `isAlpha`, `isDigit`, `isVChar`, `isSP`, `isTChar`.
- Whitespace handling: `countLeftWhitespace` (space/tab trimming at parse boundaries).
- Core recursive-ish consumers:
  - Composite: `consumeBareInnerList`, `consumeItem`, `consumeParameter`, `consumeKey`.
  - Scalars: `consumeIntegerOrDecimal`, `consumeString`, `consumeToken`, `consumeByteSequence`, `consumeBoolean`, `consumeDate`, `consumeDisplayString`, `consumeBareItem`.
- Public APIs:
  - Collection parsers with callbacks: `ParseList`, `ParseBareInnerList`, `ParseItem`, `ParseDictionary`, `ParseParameter`.
  - Typed scalar parsers: `ParseInteger`, `ParseDecimal`, `ParseString`, `ParseToken`, `ParseByteSequence`, `ParseBoolean`, `ParseDate`, `ParseDisplayString`.
- Defaults encoded by spec behavior:
  - Missing dictionary value => `?1` (boolean true).
  - Missing parameter value => `?1`.

### Dependencies
- Standard library only: `slices`, `strconv`, `strings`, `time`, `unicode/utf8`.
- No external runtime/config dependencies; behavior is fully grammar-driven from input string.

### Integration Role
- Vendored under Podman’s Go module tree as internal parser utility from `golang.org/x/net/internal/httpsfv`.
- Likely used by higher-level HTTP components that need strict SFV parsing/validation for headers and structured metadata.
- Callback style avoids object model commitment and lets callers extract only needed fields.

### Risks / Edge Cases
- `ParseByteSequence` returns raw bytes between `:` delimiters without base64 decoding; callers may incorrectly assume decoded bytes.
- `ParseString` strips quotes but does not unescape backslash escapes; may differ from caller expectations for final semantic value.
- `ParseDate` uses `time.Unix(n,0)` (timezone/precision fixed to Unix seconds; no fractional seconds allowed).
- Numeric constraints are strict (digit counts, decimal precision <=3 places); nonconforming producer data will hard-fail.
- Boolean/default parameter semantics (`?1`) are implicit; misuse can happen if caller expects explicit assignment only.
- Parser is ASCII/byte-oriented for most grammar checks; display-string UTF-8 validation is custom and careful but complex.

### Study Notes
- Design pattern: all `consume*` functions are pure prefix parsers; public `Parse*` wrappers enforce full consumption (`rest == ""`).
- Good file to study for hand-rolled parser style in Go: no lexer, deterministic branching on first byte, spec-linked comments per rule.
- `consumeDisplayString` is performance-conscious: validates UTF-8 incrementally without constructing full output first, then `ParseDisplayString` performs decode/build once validated.

