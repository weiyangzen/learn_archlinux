# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go

Source group: `group-036006-bd43e9f66031`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/decode.go`

- **Purpose**: Core token-stream parser for protobuf text format. Maintains parser state, emits `Token`s via `Read`/`Peek`, and enforces grammar transitions (field names, scalars, message/list delimiters, separators).
- **Important symbols/config**:
  - `Decoder` state: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - `parseNext(lastKind)` is the grammar state machine; drives legal next-token sets by prior `Kind`.
  - `openStack` + `currentOpenKind()` track nested `{}`, `<>`, `[]`.
  - `parseFieldName`, `parseTypeName`, `parseScalar`, `consume`, `newSyntaxError`, `Position`.
  - `ErrUnexpectedEOF`, `mismatchedFmt`, `unexpectedFmt`, `otherCloseChar`.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `io`, `strconv`, `utf8`.
  - Internal: `google.golang.org/protobuf/internal/errors`.
  - Cross-file helpers: `parseNumber` (`decode_number.go`), `parseStringValue` (`decode_string.go`), `Kind`/`Token` (`decode_token.go`).
- **Integration role**: Front-end tokenizer used by higher-level prototext unmarshal logic; this package remains syntax-focused (no protobuf schema semantics).
- **Risks/edge cases**:
  - `parseNext` contains panic paths labeled “bug” for impossible states; malformed internal transitions can crash.
  - `parseTypeName` is intentionally permissive for URL prefixes; subtle compatibility behavior.
  - Mixed delimiters (`{` with `>`, `<` with `}`) explicitly rejected with syntax errors.
  - `Position` counts UTF-8 runes for columns; byte/rune differences may affect diagnostics expectations.
- **Study notes**:
  - Read this file alongside `decode_token.go` first to map token attrs/accessors.
  - Build a mental model of allowed token transitions per prior `Kind` (top-level vs message vs list context).

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go`

- **Purpose**: Numeric lexer/parser for scalar tokens, including decimal/hex/octal/float forms and optional negative sign.
- **Important symbols/config**:
  - `parseNumberValue()` converts `parseNumber` output into `Token` (`attrs=numberValue`, `numAttrs` flags).
  - `number` struct: `kind`, `neg`, `size`, `sep` (whitespace/comment span after `-`).
  - `parseNumber()` grammar supports:
    - Integer: decimal, `0x`/`0X` hex, leading-`0` octal.
    - Float: decimal point, exponent, optional `f/F`.
- **Dependencies**:
  - Reuses `consume` and `isDelim` from `decode.go`.
  - Parsed result is consumed by `Token` numeric conversion methods (`decode_token.go`).
- **Integration role**: Supplies normalized numeric string forms (`number.string`) so later typed conversions can use `strconv` consistently.
- **Risks/edge cases**:
  - Allows whitespace/comments between `-` and digits; behavior is deliberate but non-obvious.
  - Octal detection on leading `0` can surprise callers expecting pure decimal.
  - Exponent parsing is permissive; range validation deferred to conversion stage.
- **Study notes**:
  - Trace `num.kind`/`numAttrs` into `Token.Int*`/`Uint*`/`Float*` for final semantics.
  - Test literals like `- /*c*/ 1`, `01`, `0xFF`, `.5`, `1e+`, `1f`.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go`

- **Purpose**: Parses quoted string scalars with protobuf text escape rules; supports concatenated adjacent literals.
- **Important symbols/config**:
  - `parseStringValue()` loops over back-to-back `'...'` / `"..."` and concatenates.
  - `parseString()` handles escapes: simple (`\n`), octal, hex, `\u`/`\U`, surrogate pairs.
  - `UnmarshalString()` utility for standalone unescaping (used by `internal/encoding/defval`).
- **Dependencies**:
  - Stdlib: `bytes`, `strconv`, `strings`, `unicode`, `utf16`, `utf8`.
  - Internal: `google.golang.org/protobuf/internal/strs` (`UnsafeString` in escape scan).
  - Uses `ErrUnexpectedEOF`/`newSyntaxError` from decoder core.
- **Integration role**: Produces decoded UTF-8 string payloads for `Scalar` tokens (`attrs=stringValue`) consumed by higher layers.
- **Risks/edge cases**:
  - Rejects raw newline/NUL and invalid UTF-8 in quoted strings.
  - Surrogate handling requires exact `\uXXXX\uYYYY` pairing; malformed pairs error.
  - Adjacent literals without whitespace are valid (`"a"'b'`), which may surprise readers.
- **Study notes**:
  - Compare escape acceptance with encoder escaping in `encode.go` for round-trip behavior.
  - Focus on error paths for short/incomplete escape sequences.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/decode_token.go`

- **Purpose**: Token type system and typed accessors/converters (name kinds, scalar conversions, bool/enum/ints/floats).
- **Important symbols/config**:
  - Enums: `Kind`, `NameKind`; hidden parse-only kinds `comma`, `semicolon`, `bof`.
  - `Token` fields: `kind`, `attrs`, `numAttrs`, `pos`, `raw`, `str`.
  - Flags: `hasSeparator`, scalar kinds (`numberValue`, `stringValue`, `literalValue`), `isNegative`.
  - Accessors: `NameKind`, `HasSeparator`, `FieldNumber`, `Bool`, `Int*`, `Uint*`, `Float*`.
  - Literal maps: `boolLits`, `floatLits`.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `math`, `strconv`, `strings`.
  - Internal: `google.golang.org/protobuf/internal/flags` (`ProtoLegacy` behavior).
- **Integration role**: Contract boundary between lexer/parser and semantic unmarshal logic; normalizes text tokens into typed values with protobuf-compatible quirks.
- **Risks/edge cases**:
  - Many methods panic if called on wrong token kind; callers must gate carefully.
  - `ProtoLegacy` affects hex-to-signed compatibility path (proto1 historical behavior).
  - Float conversion accepts range overflow as infinities.
- **Study notes**:
  - Review accessor preconditions before use in downstream code.
  - `TokenEquals` useful for parser tests/snapshots.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/doc.go`

- **Purpose**: Package-level contract and compatibility philosophy for protobuf text format parsing/composing.
- **Important symbols/config**:
  - Declares no semantic protobuf understanding; syntax-only package.
  - C++ TextFormat treated as reference, but Go implementation is intentionally neither strict superset nor subset.
  - Notes JSON similarity and key differences (unquoted identifiers, top-level must be message body).
- **Dependencies**: None (documentation only).
- **Integration role**: Defines expected compatibility scope for all encoder/decoder behavior in this package.
- **Risks/edge cases**:
  - Compatibility expectations are nuanced; contributors may incorrectly assume full C++ parity.
- **Study notes**:
  - Use this file to interpret intentional grammar deviations encountered in decode/encode logic.

---

## `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/encoding/text/encode.go`

- **Purpose**: Stateful textproto emitter for names, scalars, and message delimiters, with single-line or pretty-printed multiline output.
- **Important symbols/config**:
  - `Encoder` + `encoderState` track `lastType`, indentation stack, output buffer.
  - `NewEncoder(buf, indent, delims, outputASCII)` validates formatting options.
  - Emit APIs: `WriteName`, `WriteString`, `WriteBool`, `WriteInt`, `WriteUint`, `WriteFloat`, `WriteLiteral`, `StartMessage`, `EndMessage`.
  - Escaping path: `appendString`, `indexNeedEscapeInString`; float literals via `appendFloat`.
  - `Snapshot`/`Reset` allow backtracking/transaction-like emission.
- **Dependencies**:
  - Stdlib: `math`, `math/bits`, `strconv`, `strings`, `utf8`.
  - Internal: `detrand` (intentional unstable spacing), `errors`.
- **Integration role**: Serialization backend used by higher-level prototext marshal logic; assumes caller emits syntactically valid sequence.
- **Risks/edge cases**:
  - Encoder does not enforce full grammar correctness; misuse of call ordering can produce invalid text.
  - `detrand.Bool()` introduces nondeterministic spacing for instability; may affect golden tests unless normalized.
  - `outputASCII` changes escaping strategy; impacts readability vs transport guarantees.
- **Study notes**:
  - Pair with decoder string/float handling to assess round-trip expectations.
  - For deterministic tests, avoid strict whitespace matching or disable reliance on spacing layout.

