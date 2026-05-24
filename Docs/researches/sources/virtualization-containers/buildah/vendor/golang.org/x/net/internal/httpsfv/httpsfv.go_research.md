# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go

Source group: `group-028097-5579c7bc5fdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/net/internal/httpsfv/httpsfv.go`

- **Purpose:** Implements a parser for HTTP Structured Field Values (SFV), aligned to RFC 9651 grammar references in comments. Exposes top-level parse helpers for list, dictionary, item, parameters, and scalar SFV types.
- **Design pattern:** Uses many `consumeX` functions returning `(consumed, rest, ok)` for incremental parsing, then `ParseX` wrappers that require full-string consumption (`rest == ""`).
- **Important symbols:** `ParseList`, `ParseDictionary`, `ParseItem`, `ParseParameter`, plus scalar parsers (`ParseInteger`, `ParseDecimal`, `ParseString`, `ParseToken`, `ParseByteSequence`, `ParseBoolean`, `ParseDate`, `ParseDisplayString`).
- **Grammar helpers:** Character predicates (`isAlpha`, `isDigit`, `isTChar`, etc.), whitespace skipper (`countLeftWhitespace`), and percent-hex decoder (`decOctetHex`).
- **Behavioral defaults:** Parameters and dictionary bare keys default to boolean true (`"?1"`) when value is omitted.
- **Numeric constraints:** `consumeIntegerOrDecimal` enforces SFV digit-length limits (integer and decimal precision/scale checks) before `strconv` parsing.
- **Display string handling:** `consumeDisplayString` validates percent-decoding and UTF-8 incrementally with a 4-byte rune buffer to avoid large intermediate allocations; `ParseDisplayString` then materializes decoded output.
- **Dependencies:** Standard library only (`slices`, `strconv`, `strings`, `time`, `unicode/utf8`).
- **Integration role:** Low-level internal utility in vendored `x/net` for components that need strict SFV parsing/validation in HTTP-related code paths (e.g., header interpretation).
- **Risk:** `decOctetHex` accepts only lowercase hex (`a-f`), so uppercase hex digits in percent encoding would be rejected if encountered.
- **Risk:** `ParseString` returns quoted content without unescaping escape sequences (`\"`, `\\`) into their literal form; callers must know they get raw inner bytes.
- **Risk:** `ParseByteSequence` returns bytes of the base64 text between colons, not decoded binary payload; easy misuse if caller expects decoded bytes.
- **Risk:** Parsers are strict and fail-fast on any trailing/extra syntax; good for validation, but can reject loosely formatted real-world inputs.
- **Study notes:** Good file to learn hand-rolled recursive-descent style parsing in Go, especially the `consume + rest` pattern and callback-based extraction (`f(...)`) that avoids building full AST objects.


