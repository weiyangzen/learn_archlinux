# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go

Source group: `group-037754-6e8fc34d15ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/decode.go`

- **Purpose**: Core token-stream JSON decoder for protobuf internals. It lexes input into `Token`s and enforces JSON structural sequencing (objects/arrays, names, commas, value positions).
- **Important symbols/config**:
  - `Decoder` state: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - `Peek()`/`Read()` interaction via `lastCall` to avoid double-advancing.
  - `Read()` validates token order (`isValueNext`, stack checks) and converts string tokens to `Name` when followed by `:`.
  - `parseNext()` does raw token recognition only (null/bool/number/string/brackets/comma).
  - `ErrUnexpectedEOF`, `newSyntaxError`, `Position()` provide error quality with line/column.
  - `Clone()` supports speculative read-ahead without mutating original decoder state.
- **Dependencies**: stdlib `bytes`, `fmt`, `io`, `regexp`, `utf8`; internal `google.golang.org/protobuf/internal/errors`; plus local helpers (`parseNumber`, `parseString`, token constructors).
- **Integration role**: Entry point used by higher protobuf JSON parsing layers; sits between raw bytes and semantic protobuf field decoding.
- **Risks**:
  - Stateful API (`Peek`/`Read`) can be misused by callers if they assume stateless behavior.
  - Recursing in `Read()` when token is comma is simple but hides separator handling from callers.
  - `Position()` rune-count behavior comment (“ignore multi-rune characters”) may be confusing for diagnostics in multi-byte text.
- **Study notes**:
  - First understand `parseNext` (lexing) vs `Read` (grammar sequencing).
  - Track `openStack` + `lastToken.kind` transitions to reason about accepted/rejected token flows.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go`

- **Purpose**: JSON number validation and integer-normalization utilities for numeric token conversion.
- **Important symbols/config**:
  - `parseNumber([]byte) (n, ok)` validates RFC7159-style number syntax and delimiter boundary.
  - `numberParts` + `parseNumberParts` split number into sign/int/fraction/exponent components.
  - `normalizeToIntString` converts numeric forms (including exponent notation) into canonical integer string when possible.
  - Guardrails: exponent parse as 32-bit int; positive exponent digit cap (`maxDigits = 20`) to avoid large intermediate buffers.
- **Dependencies**: stdlib `bytes`, `strconv`; local `isNotDelim`.
- **Integration role**: Used by token numeric accessors (`Token.Int`/`Uint`) to safely decide if a JSON number is representable as integer.
- **Risks**:
  - Integer normalization deliberately rejects many valid JSON numbers as non-integer; callers must handle `ok=false`.
  - `maxDigits=20` is uint64-oriented; behavior is conservative and may reject values before later type-specific parsing.
- **Study notes**:
  - Compare `parseNumber` vs `parseNumberParts`: first validates tokenization, second supports semantic integer conversion.
  - Check edge cases: `-0`, trailing zeros in fractions, exponent sign and overflow.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go`

- **Purpose**: JSON string parser with escape handling, UTF-8 validation, and surrogate pair decoding.
- **Important symbols/config**:
  - `parseString(in []byte) (string, consumed, error)` expects leading `"`, scans until closing `"`.
  - Handles escapes: `\" \\ \/ \b \f \n \r \t \uXXXX`.
  - UTF-16 surrogate handling via `utf16.DecodeRune`; validates second `\uXXXX` for pair completion.
  - Fast path via `indexNeedEscapeInBytes` to copy contiguous safe spans.
- **Dependencies**: stdlib `strconv`, `unicode`, `unicode/utf16`, `unicode/utf8`; internal `strs.UnsafeString`.
- **Integration role**: Called by `Decoder.parseNext` for both JSON string values and object field names (later retyped to `Name` in `Read()`).
- **Risks**:
  - Uses unsafe string conversion helper for scan optimization; correctness depends on immutability assumptions.
  - Escape/surrogate logic is strict; malformed sequences return syntax errors/EOF quickly.
- **Study notes**:
  - Read alongside encoder `appendString` to verify round-trip behavior.
  - Test pathological inputs: lone surrogate, truncated escape, embedded control chars.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/decode_token.go`

- **Purpose**: Token model and value access APIs over parsed JSON tokens.
- **Important symbols/config**:
  - `Kind` bitmask enum (`Null`, `Bool`, `Number`, `String`, `Name`, delimiters; internal `comma`).
  - `Token` fields: `kind`, `pos`, `raw`, parsed caches (`boo`, `str`).
  - Accessors: `Name`, `Bool`, `ParsedString` panic on wrong kind; numeric accessors return `(value, ok)`.
  - `Int`/`Uint` rely on `getIntStr` -> `parseNumberParts` + `normalizeToIntString`.
  - `TokenEquals` compares structural and parsed fields.
- **Dependencies**: stdlib `bytes`, `fmt`, `strconv`; number helpers from sibling file.
- **Integration role**: Shared data contract between decoder and higher protobuf JSON unmarshal logic.
- **Risks**:
  - Panic-based accessors can crash if kind checks are skipped.
  - `RawString()` converts raw bytes directly; callers shouldn’t assume normalized formatting.
- **Study notes**:
  - For safe downstream code, always gate panic accessors with `Kind()` checks.
  - Numeric conversion semantics are intentionally strict for integer APIs.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/json/encode.go`

- **Purpose**: Stateful JSON writer for protobuf internals, supporting compact and indented output with deterministic syntax and intentionally unstable spacing.
- **Important symbols/config**:
  - `Encoder` state: `indent`, `lastKind`, `indents`, `out`.
  - Public write API: `WriteNull/Bool/String/Float/Int/Uint`, `WriteName`, `Start/EndObject`, `Start/EndArray`.
  - `NewEncoder` validates indent chars (spaces/tabs only).
  - `appendString` handles escaping + UTF-8 validation (`errInvalidUTF8`).
  - `appendFloat` handles NaN/±Inf as quoted strings and scientific formatting normalization.
  - `prepareNext` inserts commas/newlines/indentation based on previous and next token kind.
  - Uses `detrand.Bool()` to add random extra spaces (compact and pretty modes), making textual output intentionally non-stable.
- **Dependencies**: stdlib `math`, `math/bits`, `strconv`, `strings`, `unicode/utf8`; internal `detrand`, `errors`.
- **Integration role**: Low-level emitter used by protobuf JSON marshal path; correctness relies on caller emitting valid token sequence.
- **Risks**:
  - API does not enforce structural correctness; misuse can emit invalid JSON.
  - Randomized spacing can affect snapshot/golden tests if raw output bytes are compared.
  - NaN/Infinity encoded as JSON strings (not JSON numbers), which may surprise strict consumers.
- **Study notes**:
  - Understand `prepareNext` state machine first; it governs all separators/formatting.
  - For reproducible tests, normalize whitespace or compare semantic JSON, not raw bytes.

