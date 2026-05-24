# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go

Source group: `group-037617-b1c09870f8d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go)

**Purpose**
- Internal parser/validator for HTTP Structured Field Values (RFC 9651), with focused entry points for list/item/dictionary/parameter and scalar bare-item types.
- Uses string-slicing parsers (`consume*`) plus public `Parse*` helpers that require full-input consumption.

**Important Symbols / Behavior**
- Low-level character helpers: `isLCAlpha`, `isAlpha`, `isDigit`, `isVChar`, `isSP`, `isTChar`, `countLeftWhitespace`.
- Core parser convention: `consumeX(s) -> (consumed, rest, ok)`, enabling incremental parse without AST allocation.
- Collection parsers with callbacks:
  - `ParseList`, `ParseBareInnerList`, `ParseItem`, `ParseDictionary`, `ParseParameter`.
  - Callback receives raw serialized fragments (not normalized values).
- Scalar parsers:
  - `ParseInteger`, `ParseDecimal`, `ParseString`, `ParseToken`, `ParseByteSequence`, `ParseBoolean`, `ParseDate`, `ParseDisplayString`.
- Defaults encoded per RFC semantics:
  - Missing dictionary value => `?1`.
  - Missing parameter value => `?1`.
- `consumeDisplayString` validates UTF-8 incrementally with a small rolling buffer to avoid large allocations; `ParseDisplayString` then decodes percent-octets.

**Dependencies**
- Standard library only: `slices`, `strconv`, `strings`, `time`, `unicode/utf8`.
- No external runtime/config inputs; behavior is pure parse logic over strings.

**Integration Role**
- Internal utility in vendored `x/net` path; likely consumed by higher-level HTTP header parsing where SFV compliance is needed.
- Callback-based design suggests integration for streaming extraction instead of building full parse trees.

**Risks / Gotchas**
- `ParseByteSequence` returns the base64 payload bytes between colons, not decoded binary bytes.
- `ParseString` validates escapes but returns inner substring as-is (no unescaping step).
- `ParseDictionary` appears permissive about comma separators (can continue after whitespace-only transition), which may accept non-canonical input.
- Repeated `slices.Contains([]byte{...}, ch)` in hot paths may be less efficient than table lookup.
- `countLeftWhitespace` iterates over `[]byte(s)` conversion each call; minor but frequent in loops.

**Study Notes**
- Verify intended strictness vs permissiveness against RFC 9651 test vectors, especially dictionary delimiter handling.
- Add/inspect boundary tests already implied by code:
  - integer/decimal digit limits,
  - decimal fraction precision (`<=3`),
  - date forbidding decimals,
  - display-string UTF-8 edge cases and `%` decoding failures.
- For callers, clarify whether they need semantic decoding on top (`base64`, string unescape) after parse success.

