# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go

Source group: `group-034489-8e26bb1b9922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/decode.go`

- **Purpose**: Core token-stream JSON decoder for protobuf internals. It lexes and validates token order/state (objects, arrays, names, values), not just raw token extraction.
- **Important symbols/configuration**:
  - `Decoder` fields: `lastCall` (`readCall`/`peekCall`), `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - `Peek()` caches a read token; `Read()` enforces JSON sequencing and structural correctness.
  - `parseNext()` handles lexical token recognition; semantic sequence checks are in `Read()`.
  - `ErrUnexpectedEOF`, `unexpectedFmt`, `newSyntaxError()`, `Position()` provide precise syntax diagnostics.
  - `isValueNext()` drives context-sensitive validation (object name/value vs array value).
  - `Clone()` supports speculative parsing without mutating current decoder state.
- **Dependencies**:
  - Internal: `Token`, `Kind`, `parseNumber`, `parseString`, helper constructors (`consumeToken` variants).
  - Stdlib: `bytes`, `fmt`, `io`, `regexp`, `unicode/utf8`.
  - Protobuf internal: `google.golang.org/protobuf/internal/errors`.
- **Integration role**: This is the stateful entry point used by higher-level protobuf JSON parsing logic; it bridges byte input to validated token stream with position-aware errors.
- **Risks / edge cases**:
  - Recursive `Read()` on commas may deepen call chain on malformed comma-heavy inputs.
  - `Position()` computes line/column by scanning prefix each time; repeated error reporting is O(n).
  - Strict delimiter logic can reject noncanonical-but-seen-in-the-wild inputs (intended, but compatibility-sensitive).
- **Study notes**:
  - Sequence validation is split cleanly: `parseNext()` (lex) vs `Read()` (grammar/state).
  - `openStack` plus `lastToken.kind` bitmasks are the key mental model for correctness.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go`

- **Purpose**: Number-specific parsing and integer-normalization utilities for JSON numeric tokens.
- **Important symbols/configuration**:
  - `parseNumber([]byte) (int, bool)`: RFC-style number validator returning consumed length.
  - `numberParts`: decomposed numeric form (`neg`, `intp`, `frac`, `exp`).
  - `parseNumberParts()`: parses slices for later integer conversion.
  - `normalizeToIntString()`: converts parsed number to canonical integer string when possible.
  - `maxDigits = 20`: conservative guard aligned with `uint64` decimal width.
- **Dependencies**:
  - Stdlib: `bytes` (trim trailing frac zeros), `strconv`.
  - Shared helper: `isNotDelim()` from decoder package.
- **Integration role**: Used by token conversion methods (`Token.Int`, `Token.Uint`) to safely accept only integral numeric forms, including exponent forms that represent integers.
- **Risks / edge cases**:
  - Exponent handling bounded via `ParseInt(..., 32)`, so very large exponents fail fast.
  - Normalization intentionally rejects values requiring huge expansion or non-integer fractional residue.
  - Leading-zero behavior follows strict JSON rules; callers relying on loose formats will fail.
- **Study notes**:
  - `parseNumber` and `parseNumberParts` are similar but serve distinct layers: token validation vs numeric coercion.
  - Trailing fractional zeros are stripped before integer test, enabling cases like `1.0e2`.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go`

- **Purpose**: JSON string token parser with UTF-8 validation and escape/unicode decoding.
- **Important symbols/configuration**:
  - `Decoder.parseString(in []byte) (string, int, error)`.
  - Fast-path scanning via `indexNeedEscapeInBytes` before entering slow escape-handling loop.
  - Supports standard escapes and `\uXXXX`, including surrogate pair decoding (`utf16.DecodeRune`).
  - Rejects invalid UTF-8, control chars `< ' '`, malformed escapes, incomplete sequences.
- **Dependencies**:
  - Stdlib: `strconv`, `unicode`, `unicode/utf16`, `unicode/utf8`.
  - Protobuf internal: `google.golang.org/protobuf/internal/strs` (`UnsafeString` in escape-index helper).
- **Integration role**: Called from `parseNext()` for quoted values/names; produces decoded string and consumed byte length used in token construction.
- **Risks / edge cases**:
  - Uses unsafe byte→string conversion helper; relies on non-mutation guarantees for safety.
  - Surrogate validation is strict; malformed pairings fail early (correct but may surface compatibility issues with permissive producers).
- **Study notes**:
  - Output buffer uses capped slice (`in[:i:i]`) to avoid accidental overwrite of source backing array.
  - EOF handling is explicit for partial escapes and truncated unicode sequences.

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/decode_token.go`

- **Purpose**: Token model and value-conversion API for decoded JSON stream.
- **Important symbols/configuration**:
  - `Kind` bitflag enum (`Null`, `Bool`, `Number`, `String`, `Name`, braces/brackets, internal `comma`).
  - `Token` fields: `kind`, `pos`, raw slice, parsed bool/string caches.
  - Accessors: `Kind`, `RawString`, `Pos`, `Name`, `Bool`, `ParsedString`.
  - Numeric conversion: `Float(bitSize)`, `Int(bitSize)`, `Uint(bitSize)`, with integral normalization path through `getIntStr()`.
  - `TokenEquals` deep-comparison utility.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `strconv`.
  - Internal numeric helpers: `parseNumberParts`, `normalizeToIntString`.
- **Integration role**: Public surface between decoder internals and higher-level protobuf JSON decoding logic; encapsulates safe typed extraction from raw token bytes.
- **Risks / edge cases**:
  - `Name/Bool/ParsedString` panic on wrong kind; misuse by callers can crash unless guarded.
  - `RawString()` allocates string copy from bytes; repeated use may add overhead.
- **Study notes**:
  - Kind constants are bitmask-oriented to simplify sequence validation in `decode.go`.
  - Integer conversion is stricter than float conversion by design (must be mathematically integral and in range).

---

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/json/encode.go`

- **Purpose**: Stateful JSON encoder for protobuf internals with optional indentation and deterministic-structure but intentionally unstable whitespace.
- **Important symbols/configuration**:
  - `Encoder` state: `indent`, `lastKind`, `indents`, `out`.
  - `NewEncoder(buf, indent)` validates indent to spaces/tabs only.
  - Write APIs: `WriteNull/Bool/String/Float/Int/Uint`, `WriteName`, `Start/EndObject`, `Start/EndArray`.
  - `appendString()` handles escaping and UTF-8 validation (`errInvalidUTF8` sentinel).
  - `appendFloat()` emits `"NaN"`, `"Infinity"`, `"-Infinity"` as strings; scientific-format cleanup removes `e-0x` form.
  - `prepareNext()` inserts commas/newlines/indentation, tracks structural transitions.
  - Random extra spaces via `detrand.Bool()` after commas or `name:` in some modes.
- **Dependencies**:
  - Stdlib: `math`, `math/bits`, `strconv`, `strings`, `unicode/utf8`.
  - Protobuf internal: `detrand`, `errors`.
- **Integration role**: Low-level emitter used by protobuf JSON marshaling paths to build output incrementally while maintaining JSON structure formatting.
- **Risks / edge cases**:
  - Caller must emit valid sequence; encoder does not fully validate semantic correctness.
  - Non-finite floats become quoted strings, which may surprise strict JSON-number consumers.
  - Deliberate whitespace instability can break text-based golden tests if not normalized.
- **Study notes**:
  - Design favors performance with append-on-slice and state-machine formatting.
  - Whitespace randomization likely exists to discourage brittle output-equality assumptions.

