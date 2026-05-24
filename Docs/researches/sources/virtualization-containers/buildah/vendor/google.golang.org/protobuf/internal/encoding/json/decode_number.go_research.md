# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go

Source group: `group-028225-164fdcd5d8cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/decode.go`
- **Purpose:** Core token-stream JSON decoder with `Read`/`Peek`, token sequencing checks, container stack tracking, and syntax error position reporting.
- **Important symbols/config:** `Decoder` (`lastCall`, `lastToken`, `openStack`, `orig`, `in`), `ErrUnexpectedEOF`, `parseNext`, `isValueNext`, `Position`, `Clone`.
- **Dependencies:** stdlib `bytes`, `io`, `regexp`, `utf8`, plus internal `errors`; relies on token/number/string helpers in sibling files.
- **Integration role:** Frontline parser state machine for protobuf JSON decoding; converts raw bytes into validated token order (`Name`, values, object/array boundaries).
- **Risks:** Stateful `Peek`/`Read` interaction can be misused if callers assume independent streams; recursive comma skipping (`Read` calling itself) depends on correct separator handling; EOF/position behavior is strict and may surface as hard parse failures on slightly malformed input.
- **Study notes:** `parseNext` is lexical only; structural validation happens in `Read`. `consume` always trims trailing whitespace after token consumption.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/decode_number.go`
- **Purpose:** JSON number lexer/parser plus conversion helpers for integer normalization.
- **Important symbols/config:** `parseNumber`, `numberParts`, `parseNumberParts`, `normalizeToIntString`, `maxDigits=20`.
- **Dependencies:** stdlib `bytes`, `strconv`; uses `isNotDelim` from `decode.go`.
- **Integration role:** Used by token decoding (`Number` recognition) and by `Token.Int`/`Token.Uint` conversion path.
- **Risks:** Integer normalization intentionally rejects large/ambiguous forms; exponent/fraction edge handling is subtle and worth fuzzing; conversion limits are tuned to `uint64`/`int64` fit, not arbitrary-precision math.
- **Study notes:** `frac` is right-trimmed (`TrimRight(...,"0")`), which affects “is integer” decisions; normalization rejects values that would require non-integer decimal placement.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/decode_string.go`
- **Purpose:** JSON string parser with escape handling, UTF-8 validation, and surrogate-pair decoding.
- **Important symbols/config:** `parseString`, `indexNeedEscapeInBytes`; handles escapes `\" \\ \/ \b \f \n \r \t \uXXXX`.
- **Dependencies:** stdlib `strconv`, `unicode`, `utf16`, `utf8`; internal `strs.UnsafeString`.
- **Integration role:** Called from `parseNext` when leading `"` is encountered; populates parsed string payload in `Token`.
- **Risks:** Strict invalid-UTF8/control-char rejection may break permissive inputs; heavy escaped content can increase processing cost; unsafe byte->string conversion helper should remain internal-only.
- **Study notes:** Fast path scans until first escapeworthy byte, then switches to decoded append path; surrogate handling requires valid second `\uXXXX` pair.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/decode_token.go`
- **Purpose:** Token model and typed accessors/converters for decoded JSON units.
- **Important symbols/config:** `Kind` enum (bitmask-style), `Token` fields (`kind`, `pos`, `raw`, `boo`, `str`), accessors `Name/Bool/ParsedString/Float/Int/Uint`, `TokenEquals`.
- **Dependencies:** stdlib `bytes`, `fmt`, `strconv`; number conversion uses `parseNumberParts`/`normalizeToIntString`.
- **Integration role:** Shared contract between low-level decoder and higher protobuf JSON unmarshal logic.
- **Risks:** Accessors panic on wrong kind (caller must guard with `Kind()`); `RawString()` exposes original lexical form, not normalized numeric/string value.
- **Study notes:** `Kind` is a bitset so sequence checks can use bitwise masks efficiently in `decode.go`.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/json/encode.go`
- **Purpose:** Streaming JSON encoder for protobuf internals, including scalar/object/array/name emission and optional pretty indentation.
- **Important symbols/config:** `Encoder` (`indent`, `lastKind`, `indents`, `out`), `NewEncoder`, `Write*`, `Start*/End*`, `prepareNext`, `appendString`, `appendFloat`.
- **Dependencies:** stdlib `math`, `bits`, `strconv`, `strings`, `utf8`; internal `detrand` and `errors`.
- **Integration role:** Counterpart to decoder; produces JSON text from protobuf values while managing separators/formatting.
- **Risks:** Encoder does not fully enforce semantic correctness (“caller responsible for valid sequence”); output intentionally non-deterministic in spacing via `detrand.Bool()`; `NaN`/`±Infinity` encoded as strings, which may surprise strict JSON consumers expecting numeric-only semantics.
- **Study notes:** `indent` must be spaces/tabs only; `prepareNext` drives comma/newline/indent transitions and is the key function to understand output shape.

