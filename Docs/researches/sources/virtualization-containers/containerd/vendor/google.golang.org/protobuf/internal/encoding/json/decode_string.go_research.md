# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go

Source group: `group-029273-8b22262d4b60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `decode.go`
- **Purpose:** Core token-stream JSON decoder (`Decoder`) for protobuf’s internal JSON package; turns byte input into validated token sequence with structural checks (objects/arrays, names, commas, EOF behavior).
- **Important symbols/config:**
  - `Decoder` state: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - Public API: `NewDecoder`, `Peek`, `Read`, `Position`, `Clone`.
  - Internal parsing/validation: `parseNext`, `isValueNext`, `consume*`, `matchWithDelim`, `isNotDelim`.
  - Error helpers: `ErrUnexpectedEOF`, `newSyntaxError`, `unexpectedFmt`.
- **Dependencies:** stdlib `bytes`, `fmt`, `io`, `regexp`, `utf8`; protobuf internal `errors`.
- **Integration role:** Provides sequencing and syntax enforcement above raw token extraction; cooperates with number/string/token helpers in sibling files.
- **Risks/edge cases:**
  - Strict sequencing rules can reject slightly malformed streams quickly; callers must respect token order.
  - `Position` panics if passed out-of-range index.
  - `isValueNext` has an “unreachable” panic path if internal invariants break.
  - `Peek`/`Read` interplay relies on `lastCall` state correctness.
- **Study notes:** Read `Read()` switch first (it encodes JSON grammar constraints), then `parseNext()` (lexing), then `isValueNext()` + `openStack` (context-sensitive validation).

### `decode_number.go`
- **Purpose:** JSON number validation/parsing utilities, plus conversion of numeric lexemes into normalized integer strings for safe `int/uint` conversion.
- **Important symbols/config:**
  - `parseNumber([]byte) (n int, ok bool)` lexical validator.
  - `numberParts` (`neg`, `intp`, `frac`, `exp`) and `parseNumberParts`.
  - `normalizeToIntString(numberParts)` handles exponent shifting and integer-ness checks.
  - `maxDigits = 20` guard to avoid oversized uint64-like integer expansion.
- **Dependencies:** stdlib `bytes`, `strconv`; `isNotDelim` from `decode.go`.
- **Integration role:** Used by token numeric accessors (`Token.Int`, `Token.Uint`) for strict integer interpretation from JSON numbers.
- **Risks/edge cases:**
  - Exponent parsing constrained via `ParseInt(..., 32)`; very large exponents rejected.
  - Fractions with non-zero residuals correctly fail integer normalization.
  - Leading-zero behavior follows JSON rules (`0` special case).
- **Study notes:** Compare `parseNumber` vs `parseNumberParts`: first is lexer validity, second is semantic decomposition for integer conversion.

### `decode_string.go`
- **Purpose:** Decodes JSON string literals with escape handling, UTF-8 validation, and UTF-16 surrogate pair decoding.
- **Important symbols/config:**
  - `Decoder.parseString(in []byte) (string, int, error)`.
  - Escape handling for `\" \\ \/ \b \f \n \r \t \uXXXX`.
  - Surrogate logic via `utf16.IsSurrogate` + `utf16.DecodeRune`.
  - Fast-path helper: `indexNeedEscapeInBytes` (delegates to string scanner).
- **Dependencies:** stdlib `strconv`, `unicode`, `utf16`, `utf8`; protobuf internal `strs` (`UnsafeString`).
- **Integration role:** Called from `parseNext()` when leading `"` is seen; constructs parsed `Token.str`.
- **Risks/edge cases:**
  - Invalid UTF-8 or control chars cause syntax errors.
  - Incomplete escape sequences return `ErrUnexpectedEOF`.
  - Uses unsafe string conversion helper for performance; correctness depends on immutable byte usage assumptions.
- **Study notes:** Main loop is state machine over runes + backslash escapes; surrogate handling is the key non-trivial branch.

### `decode_token.go`
- **Purpose:** Defines token model (`Kind`, `Token`) and typed accessors/converters for decoded JSON tokens.
- **Important symbols/config:**
  - `Kind` bitmask-like enum (`Null`, `Bool`, `Number`, `String`, `Name`, structure tokens, internal `comma`).
  - `Token` fields: `kind`, `pos`, `raw`, `boo`, `str`.
  - Accessors: `Kind`, `RawString`, `Pos`, `Name`, `Bool`, `ParsedString`.
  - Numeric conversions: `Float`, `Int`, `Uint`, internal `getIntStr`.
  - Comparator: `TokenEquals`.
- **Dependencies:** stdlib `bytes`, `fmt`, `strconv`; numeric helpers from `decode_number.go`.
- **Integration role:** Shared value object between decoder and higher-level protobuf JSON unmarshaling logic.
- **Risks/edge cases:**
  - `Name`/`Bool`/`ParsedString` panic on wrong kind (callers must guard by `Kind()`).
  - `Float/Int/Uint` fail gracefully with `ok=false` on invalid conversion/overflow.
- **Study notes:** Distinguish panic-based “typed accessor” API from safe conversion APIs returning `(value, ok)`.

### `encode.go`
- **Purpose:** JSON encoder for protobuf internals; emits tokens/values with optional pretty indentation and deterministic grammar, while deliberately adding minor whitespace instability.
- **Important symbols/config:**
  - `Encoder` state: `indent`, `lastKind`, `indents`, `out`.
  - API: `NewEncoder`, `Bytes`, scalar writers (`WriteNull/Bool/String/Float/Int/Uint`), structural writers (`StartObject/EndObject/WriteName/StartArray/EndArray`).
  - Core formatter: `prepareNext(next kind)`.
  - String escaping: `appendString`, `indexNeedEscapeInString`.
  - Float formatting: `appendFloat` (special-cases `NaN`, `±Infinity` as JSON strings).
- **Dependencies:** stdlib `math`, `bits`, `strconv`, `strings`, `utf8`; protobuf internal `detrand`, `errors`.
- **Integration role:** Serialization backend used by protobuf JSON marshaling layers; writes bytes directly with low allocation style.
- **Risks/edge cases:**
  - Encoder does **not** enforce semantic correctness of caller sequence beyond comma/indent mechanics.
  - Non-finite floats become strings (`"NaN"`, `"Infinity"`), not JSON numbers.
  - Output whitespace intentionally unstable via `detrand.Bool()` (affects byte-for-byte reproducibility).
  - `WriteString`/`WriteName` can return UTF-8 errors.
- **Study notes:** `prepareNext` is the behavioral center; understand `lastKind` transitions to reason about commas/newlines/spaces.

