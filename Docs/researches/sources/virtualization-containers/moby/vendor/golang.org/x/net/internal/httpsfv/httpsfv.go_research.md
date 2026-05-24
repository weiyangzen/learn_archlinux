# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go

Source group: `group-034272-4bb6be35c1b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go`

**Purpose**
- Implements a low-level parser for HTTP Structured Field Values (SFV), aligned with RFC 9651 grammar.
- Exposes public `Parse*` helpers for top-level SFV types (`List`, `Item`, `Dictionary`, `Parameter`, scalars) and uses internal `consume*` scanners to parse prefixes and return `(consumed, rest, ok)`.

**Important symbols / configuration**
- Core scanners: `consumeBareItem`, `consumeParameter`, `consumeKey`, `consumeIntegerOrDecimal`, `consumeString`, `consumeToken`, `consumeByteSequence`, `consumeBoolean`, `consumeDate`, `consumeDisplayString`.
- Top-level entrypoints: `ParseList`, `ParseItem`, `ParseDictionary`, `ParseParameter`, plus scalar parsers like `ParseInteger`, `ParseDecimal`, `ParseDate`, etc.
- Callback-driven extraction:
  - `ParseList(func(member, param string))`
  - `ParseDictionary(func(key, val, param string))`
  - Others similarly pass parsed substrings instead of structured AST objects.
- Defaults encoded per SFV rules:
  - Missing dictionary value => `?1`
  - Missing parameter value => `?1`

**Dependencies**
- Standard library only: `slices`, `strconv`, `strings`, `time`, `unicode/utf8`.
- No external runtime config; behavior is entirely deterministic from input text.

**Integration role**
- Acts as a vendored internal parsing utility in `x/net` under Moby, likely reused by higher-level HTTP features that need RFC-compliant SFV parsing/validation.
- Designed for validation + extraction with minimal allocation (notably `consumeDisplayString` UTF-8 validation strategy).

**Risks / edge cases**
- Boolean/int/date parsing is strict; partial trailing input causes failure (`rest` must be empty in public `Parse*` APIs).
- `ParseByteSequence` validates `:...:` form but returns interior bytes as raw text (base64 characters), not decoded octets.
- `ParseString` returns quoted contents without unescaping `\"` / `\\`; callers expecting fully unescaped value must handle that separately.
- `decOctetHex` accepts only lowercase hex (`a-f`), so uppercase percent-hex would fail if encountered.
- Frequent `slices.Contains([]byte{...}, ch)` patterns create tiny temporary slices repeatedly; functionally correct but not ideal for hot paths.

**Study notes**
- Read this file as a parser-combinator style state machine using “consume prefix + return rest”.
- For correctness review, compare each `consume*` function to the RFC section cited in comments.
- Most useful audit points: numeric length limits, whitespace handling (`countLeftWhitespace`), and distinction between syntactic validity vs semantic decoding (string/byte sequence behaviors).

