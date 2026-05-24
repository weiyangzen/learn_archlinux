# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go

Source group: `group-034492-805e3b0653ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/decode.go`

- **Purpose**: Core tokenizing state machine for protobuf text format decoding. It advances through field names, scalars, message/list delimiters, separators, comments, and whitespace.
- **Important symbols/configuration**:
  - `Decoder` state: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
  - Public flow: `NewDecoder`, `Peek`, `Read`.
  - Grammar engine: `parseNext(lastKind Kind)` with transitions based on previous token kind and nesting context.
  - Structure tracking: `openStack`, `currentOpenKind`, `pushOpenStack`, `popOpenStack`, `otherCloseChar`.
  - Field/type parsing: `parseFieldName`, `parseTypeName` (supports `[type.name]` and Any URL forms).
  - Scalar dispatch: `parseScalar` -> string/literal/number parsing helpers.
  - Error handling: `ErrUnexpectedEOF`, `newSyntaxError`, `Position`, `errId`.
  - Lexical cleanup: `consume` (skips spaces/comments `#...`), `tryConsumeChar`, `isDelim`.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `io`, `strconv`, `utf8`.
  - Internal: `google.golang.org/protobuf/internal/errors`.
  - Cross-file: uses `parseNumber`, `parseStringValue`, `Token`/`Kind` metadata from sibling files.
- **Integration role**: This is the parser front-end used by higher-level protobuf text unmarshaling logic; it provides syntax-level tokens and minimal semantic checks (e.g., field number shape), leaving schema validation to upper layers.
- **Risks**:
  - Multiple intentional `panic` paths for “impossible” state-machine conditions; malformed internal state becomes hard failure.
  - `openStack` correctness is critical; mismatches produce syntax errors or panic if invariant breaks.
  - Very permissive/comment-aware scanning means edge-case behavior depends heavily on delimiter logic.
- **Study notes**:
  - Read `parseNext` as a finite-state machine keyed by `lastKind` + current container kind (`bof`/message/list).
  - Note `Read` auto-skips comma/semicolon tokens after reading them.
  - `parseTypeName` is a specialized parser with compatibility allowances not identical to strict proto identifier parsing.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go`

- **Purpose**: Numeric lexer for scalar tokens; recognizes decimal/hex/octal/float forms and preserves enough metadata for typed conversions later.
- **Important symbols/configuration**:
  - `parseNumberValue` builds `Token{kind: Scalar, attrs: numberValue, numAttrs...}`.
  - Numeric kinds: `numDec`, `numHex`, `numOct`, `numFloat`.
  - `number` struct fields: `kind`, `neg`, `size`, `sep` (separator length after `-`).
  - `parseNumber` supports:
    - Integer: optional `-`, decimal, `0x` hex, and leading-0 octal style.
    - Float: decimal point, exponent, optional `f/F`.
    - Optional whitespace/comments between `-` and digits via `consume`.
  - `number.string` normalizes token string (drops float suffix, removes post-`-` separator).
- **Dependencies**:
  - Uses `consume` and `isDelim` from `decode.go`.
  - Parsed output consumed by numeric accessors in `decode_token.go`.
- **Integration role**: Isolated numeric lexing layer feeding generic scalar tokenization; conversion policy (int32/int64/float/bool) is deferred to `Token` methods.
- **Risks**:
  - Legacy octal interpretation for leading `0` values can surprise callers.
  - Accepting comments/whitespace after unary minus may allow unusual but valid forms.
  - Delimiter checks are strict; adjacent identifier chars invalidate numeric parse.
- **Study notes**:
  - Distinguish lexical acceptance from semantic range checks; overflow handling happens in accessor methods.
  - `sep` handling is key for reconstructing parseable canonical numeric strings from split tokens.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go`

- **Purpose**: Parses quoted string scalars, escape sequences, Unicode escapes, and protobuf-style adjacent-string concatenation.
- **Important symbols/configuration**:
  - `parseStringValue`: repeatedly parses `"..."`/`'...'` segments and concatenates.
  - `parseString`: handles escapes `\"`, `\'`, `\\`, control escapes, octal, hex, `\u`, `\U`, surrogate-pair decoding.
  - UTF-8/character rules: rejects invalid UTF-8 runes, NUL, and newline inside string bodies.
  - `UnmarshalString`: utility for decoding one quoted literal (used by other internal package).
- **Dependencies**:
  - Stdlib: `bytes`, `strconv`, `strings`, `unicode`, `utf16`, `utf8`.
  - Internal: `google.golang.org/protobuf/internal/strs` for zero-copy string conversion in fast path indexer.
  - Shares `ErrUnexpectedEOF`, `newSyntaxError`, and consume flow from `Decoder`.
- **Integration role**: Implements protobuf text string semantics, including compatibility behavior (adjacent literal concatenation), then returns normalized scalar token content.
- **Risks**:
  - Complex escape decoding paths (especially surrogate handling) are subtle and easy to regress.
  - Invalid escape lengths/types correctly raise syntax errors; caller must not treat raw bytes as already-safe text.
- **Study notes**:
  - Fast path is `indexNeedEscapeInBytes` to copy chunks without per-rune branching.
  - Pay attention to how `d.consume(...)` advances global decoder state only after successful close-quote detection.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/decode_token.go`

- **Purpose**: Defines token model (`Kind`, `Token`, name/scalar metadata) and typed accessors converting scalar tokens into bool/int/uint/float/string forms.
- **Important symbols/configuration**:
  - Kinds: `EOF`, `Name`, `Scalar`, `MessageOpen/Close`, `ListOpen/Close`, internal `comma/semicolon`, `bof`.
  - Name metadata: `IdentName`, `TypeName`, `FieldNumber`, `hasSeparator`.
  - Scalar metadata: `numberValue`, `stringValue`, `literalValue`, `isNegative`.
  - Typed accessors: `String`, `Enum`, `Bool`, `Uint64/32`, `Int64/32`, `Float64/32`.
  - Compatibility flags: `flags.ProtoLegacy` enables C++-style large-hex-as-negative behavior.
  - Literal maps: `boolLits`, `floatLits` (case-insensitive for float via `ToLower`).
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `math`, `strconv`, `strings`.
  - Internal: `google.golang.org/protobuf/internal/flags`.
  - Consumes token metadata produced by decode lexer files.
- **Integration role**: Boundary between syntax tokenization and semantic consumption by unmarshaler logic; provides safe `(value, ok)` APIs and panic-on-wrong-kind structural APIs.
- **Risks**:
  - Misuse of panic-based accessors (`NameKind`, `IdentName`, etc.) can crash callers if kind checks are skipped.
  - Legacy compatibility branches can produce non-obvious numeric behavior.
- **Study notes**:
  - `t.str` is the canonical parse string for numbers/typenames; `t.raw` is original slice.
  - `Bool()` accepts numeric 0/1 in multiple bases, which matters for proto text compatibility.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/doc.go`

- **Purpose**: Package contract and scope statement.
- **Important symbols/configuration**:
  - Declares `text` package as syntax parser/composer only, without protobuf schema semantics.
  - Documents compatibility philosophy: C++ implementation is reference, but Go is intentionally neither strict superset nor subset.
- **Dependencies**: None (documentation file).
- **Integration role**: Sets expectations for maintainers: prioritize practical C++ interoperability and historical Go compatibility, avoid adding Go-only grammar quirks.
- **Risks**:
  - Consumers may assume exact C++ behavior; doc explicitly warns this is not guaranteed.
- **Study notes**:
  - Keep this file in mind when evaluating parser “oddities”; many are deliberate compatibility decisions.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/encoding/text/encode.go`

- **Purpose**: Streaming-ish textproto encoder that emits names, scalar values, and message delimiters with configurable indentation/delimiters/ASCII escaping.
- **Important symbols/configuration**:
  - `Encoder` + `encoderState` (`lastType`, `indents`, `out`).
  - Constructor `NewEncoder(buf, indent, delims, outputASCII)` validates:
    - `indent` only spaces/tabs.
    - `delims` only `{}` or `<>` (or default).
  - Emitters: `StartMessage`, `EndMessage`, `WriteName`, `WriteBool`, `WriteString`, `WriteFloat`, `WriteInt`, `WriteUint`, `WriteLiteral`.
  - String escaping: `appendString`, `indexNeedEscapeInString`, `AppendString`.
  - Formatting engine: `prepareNext` handles single-line vs multiline spacing/newlines/indent nesting.
  - Snapshot support: `Snapshot`/`Reset`.
  - Determinism tweak: random extra spaces via `detrand.Bool()` to keep output unstable.
- **Dependencies**:
  - Stdlib: `math`, `math/bits`, `strconv`, `strings`, `utf8`.
  - Internal: `detrand`, `errors`.
- **Integration role**: Low-level formatter used by higher-level prototext marshaling code; expects caller to provide semantically valid write sequence.
- **Risks**:
  - Encoder does not enforce grammar sequencing beyond spacing behavior; invalid call order can generate invalid text.
  - `detrand`-driven spacing intentionally makes output non-stable, which can surprise tests relying on exact byte equality.
  - `outputASCII` changes escaping behavior and can affect interoperability expectations for human readability.
- **Study notes**:
  - Treat `prepareNext` as the central layout policy.
  - Distinguish emitted lexical content from semantic correctness; marshaler layer should orchestrate correct field/value ordering.

