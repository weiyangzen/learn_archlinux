# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go

Source group: `group-036003-75ef36a7dbdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/decode.go`
- **Purpose**
  - Implements a token-stream JSON decoder (`Decoder`) over `[]byte`, with lookahead (`Peek`), sequential reads (`Read`), structural validation, and syntax error location reporting.
- **Important symbols / configuration**
  - `Decoder` fields: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - `Read` enforces token-sequence correctness (value vs field-name positions, matching `{}`/`[]`, comma handling).
  - `parseNext` performs lexical tokenization only; sequence validity is checked in `Read`.
  - `ErrUnexpectedEOF`, `newSyntaxError`, `Position`, `currPos` provide error semantics and line/column mapping.
  - `matchWithDelim` + `isNotDelim` prevent accepting prefixes like `trueX`.
  - `Clone` supports speculative read-ahead without mutating original decoder state.
- **Dependencies**
  - Standard: `bytes`, `fmt`, `io`, `regexp`, `unicode/utf8`.
  - Internal: `google.golang.org/protobuf/internal/errors`.
  - Relies on same-package helpers/types: `Token`, `Kind`, `parseNumber`, `parseString`.
- **Integration role**
  - Core parser front-end for protobuf JSON handling in vendored `internal/encoding/json`; downstream code can consume typed tokens with position-aware errors.
- **Risks / edge cases**
  - `Position(idx)` panics if `idx` out of range; callers must pass trusted positions.
  - `isValueNext` has panic path marked “unreachable” if internal state is corrupted.
  - Recursive `Read` call when encountering internal `comma` tokens is intentional but easy to miss in debugging.
- **Study notes**
  - Clean split between lexing (`parseNext`) and grammar/state validation (`Read`) is key to understanding behavior.
  - `openStack` + `lastToken.kind` bitmask rules are the central grammar engine.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go`
- **Purpose**
  - Validates JSON number syntax, decomposes numbers into parts, and normalizes integral numbers for integer conversion.
- **Important symbols / configuration**
  - `parseNumber(input) (n, ok)`: RFC7159-style number validator with delimiter check.
  - `numberParts {neg, intp, frac, exp}` and `parseNumberParts`: structural decomposition.
  - `normalizeToIntString`: converts exponent/fraction forms to plain integer string when mathematically integral.
  - Guardrail: `maxDigits = 20` (uint64 decimal width) to avoid oversized constructions for positive exponents.
- **Dependencies**
  - Standard: `bytes`, `strconv`.
  - Uses same-package `isNotDelim`.
- **Integration role**
  - Supports token validation during decode and powers `Token.Int`/`Token.Uint` logic via canonical integer-string conversion.
- **Risks / edge cases**
  - Exponent parsing constrained via `ParseInt(..., 32)`: very large exponents rejected early.
  - Not all valid JSON numbers are integers; normalization intentionally returns `false` for fractional/non-integral exponent outcomes.
  - `parseNumberParts` assumes input already number-like; delimiter validation happens in `parseNumber`, not here.
- **Study notes**
  - Distinguish syntax validity (`parseNumber`) from integer convertibility (`normalizeToIntString`).

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go`
- **Purpose**
  - Parses JSON string literals with UTF-8 checks, escape handling, and surrogate pair decoding.
- **Important symbols / configuration**
  - `Decoder.parseString(in []byte) (string, int, error)`:
    - Requires opening `"`.
    - Rejects control chars and invalid UTF-8.
    - Handles escapes (`\" \\ \/ \b \f \n \r \t \uXXXX`).
    - Validates surrogate pairs via `utf16.DecodeRune`.
  - Fast path via `indexNeedEscapeInBytes` before looped decoding.
- **Dependencies**
  - Standard: `strconv`, `unicode`, `unicode/utf16`, `unicode/utf8`.
  - Internal: `google.golang.org/protobuf/internal/strs` (`UnsafeString` in escape-index helper).
- **Integration role**
  - String token payload parser used by decoder tokenization (`parseNext` in `decode.go`).
- **Risks / edge cases**
  - Returns `ErrUnexpectedEOF` for truncated escapes/surrogates.
  - Uses `currPos()` in errors (current decoder state), which is useful but can feel coarse if called with external slices.
  - Unsafe byte->string conversion in helper depends on internal package guarantees.
- **Study notes**
  - Escape/surrogate validation is strict and centralized here; downstream code receives already-decoded Go strings.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/decode_token.go`
- **Purpose**
  - Defines JSON token model (`Kind`, `Token`) and typed access/conversion helpers.
- **Important symbols / configuration**
  - `Kind` bitmask enum includes structural tokens and internal `comma`.
  - `Token` fields: `kind`, `pos`, `raw`, `boo`, `str`.
  - Accessors: `Name`, `Bool`, `ParsedString` panic on wrong kind.
  - Numeric conversion:
    - `Float(bitSize)` via `strconv.ParseFloat`.
    - `Int/Uint(bitSize)` via `getIntStr` -> `parseNumberParts`/`normalizeToIntString`.
  - `TokenEquals` compares all fields including raw bytes and parsed values.
- **Dependencies**
  - Standard: `bytes`, `fmt`, `strconv`.
  - Same-package numeric parsing helpers.
- **Integration role**
  - Shared token contract between decoder and consumers; encapsulates raw+parsed value and conversion semantics.
- **Risks / edge cases**
  - Panic-based typed accessors require caller discipline.
  - Integer conversions reject non-integral numeric spellings even if float-parsable.
- **Study notes**
  - `raw` preserves original lexeme; conversions are explicit and loss-aware via `(value, ok)`.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/json/encode.go`
- **Purpose**
  - Implements JSON writer (`Encoder`) for scalars/objects/arrays with optional indentation and deterministic-invalidating whitespace jitter.
- **Important symbols / configuration**
  - `Encoder` fields: `indent`, `lastKind`, `indents`, `out`.
  - `NewEncoder(buf, indent)` validates indent contains only space/tab.
  - Write APIs: `WriteNull/Bool/String/Float/Int/Uint`, `WriteName`, `Start/EndObject`, `Start/EndArray`.
  - `prepareNext(next kind)` drives comma/newline/indent insertion based on previous token class.
  - `appendString` performs escaping + UTF-8 validation (`errInvalidUTF8`).
  - `appendFloat` serializes finite numbers and emits `"NaN"`, `"Infinity"`, `"-Infinity"` as JSON strings.
  - Uses `detrand.Bool()` to inject random extra spaces after commas / key separators.
- **Dependencies**
  - Standard: `math`, `math/bits`, `strconv`, `strings`, `unicode/utf8`.
  - Internal: `google.golang.org/protobuf/internal/detrand`, `.../errors`.
- **Integration role**
  - Low-level JSON emission backend for protobuf internals; caller is responsible for semantically valid call order.
- **Risks / edge cases**
  - Output is intentionally unstable in whitespace (random spacing), which can affect snapshot tests/string comparisons.
  - Non-finite floats encoded as strings, not JSON numbers; consumers must tolerate protobuf JSON convention.
  - API does not enforce structural correctness; misuse can generate malformed JSON.
- **Study notes**
  - `prepareNext` is the state machine to study first; all formatting/comma behavior flows through it.
  - `appendString` + `indexNeedEscapeInString` are shared performance-sensitive paths.

