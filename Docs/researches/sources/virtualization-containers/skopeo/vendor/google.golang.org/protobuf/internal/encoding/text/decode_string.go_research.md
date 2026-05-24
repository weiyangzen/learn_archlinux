# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go

Source group: `group-037757-24d6b3cf56b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/decode.go`

**Purpose**
- Core tokenizing parser for protobuf text format input (`[]byte` -> stream of `Token`), with syntax-state validation and position-aware errors.

**Important symbols / configuration**
- `Decoder` state: `lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`.
- Public API: `NewDecoder`, `Peek`, `Read`, `Position`.
- Grammar engine: `parseNext(lastKind Kind)` drives legal token transitions by prior token and nesting context.
- Nesting/closures: `openStack`, `currentOpenKind`, `otherCloseChar` enforce `{}` / `<>` / `[]` pairing.
- Field/name parsing: `parseFieldName`, `parseTypeName`, `parseIdent`, `parseScalar`.
- Error handling: `ErrUnexpectedEOF`, `newSyntaxError`, `errId`.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `io`, `strconv`, `utf8`.
- Internal: `google.golang.org/protobuf/internal/errors`.
- Cross-file coupling: relies on number/string parsing (`parseNumber`, `parseStringValue`) and `Kind`/`Token` from `decode_token.go`.

**Integration role**
- This is the central lexical/syntactic front-end used by higher-level prototext unmarshaling layers; it intentionally does not do schema-level semantic validation.

**Risks / edge cases**
- State machine complexity in `parseNext` is high; regressions likely if token transition rules are modified.
- Some impossible branches intentionally panic (bug detector); malformed internal state becomes hard failure.
- `consume` removes comments/whitespace globally, including after `-` in numbers via `parseNumber`.
- `Position` counts runes for column and may differ from byte-oriented tooling on non-ASCII input.

**Study notes**
- Read `parseNext` as a deterministic automaton keyed by `lastKind` + `openStack` top.
- Separator (`:`) is attached as `hasSeparator` bit on `Name` token; validity is deferred to caller.
- Type URL / extension field parsing (`[ ... ]`) is intentionally permissive in URL prefix but strict in trailing type segment.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go`

**Purpose**
- Parses numeric scalar lexemes and annotates number kind/sign for later typed conversion.

**Important symbols / configuration**
- `parseNumberValue()` creates `Token{kind: Scalar, attrs: numberValue, numAttrs: ...}`.
- Numeric kind flags: `numDec`, `numHex`, `numOct`, `numFloat`; sign flag later OR’d with `isNegative`.
- `number` struct: `kind`, `neg`, `size`, `sep` (`sep` tracks whitespace/comments between `-` and digits).
- `parseNumber(input []byte)` handles integer/float forms, hex/octal, exponent, optional `f/F` suffix.

**Dependencies**
- Uses local `consume` and `isDelim` from `decode.go`.
- Used by `Decoder.parseScalar` and token conversion methods in `decode_token.go`.

**Integration role**
- Lexical numeric normalization layer; it preserves original token bytes while producing canonical string (`number.string`) for `strconv`.

**Risks / edge cases**
- Allows unusual but intentional formatting: `-` followed by comments/whitespace before digits.
- Exponent parsing accepts `e/E` with optional sign; malformed tails return “not a number”.
- Legacy octal semantics (`0[0-7]*`) can surprise modern users expecting strict decimal.

**Study notes**
- `number.string` strips float suffix and internal `-` separator gaps, which is critical for later parse correctness.
- Delimiter check at end is key to rejecting partial matches (`123abc`).

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go`

**Purpose**
- Parses quoted string literals, escape sequences, and protobuf text-format string concatenation behavior.

**Important symbols / configuration**
- `parseStringValue`: consumes adjacent quoted literals (`"a"'b'`) and concatenates.
- `parseString`: validates UTF-8, forbids raw newline/NUL, handles escapes:
  - simple escapes (`\n`, `\t`, etc.)
  - octal (`\ooo`), hex (`\xhh`)
  - Unicode (`\uXXXX`, `\UXXXXXXXX`) with surrogate-pair handling.
- `UnmarshalString`: utility used by internal default-value decoding.
- Fast path: `indexNeedEscapeInBytes` / shared `indexNeedEscapeInString` (from encoder file).

**Dependencies**
- Stdlib: `bytes`, `strconv`, `strings`, `unicode`, `unicode/utf16`, `utf8`.
- Internal: `google.golang.org/protobuf/internal/strs` for unsafe byte->string conversion in scanning helper.
- Coupled with `Decoder` error/consume machinery.

**Integration role**
- Provides scalar string token decoding for text parser and reusable unescape helper for internal packages.

**Risks / edge cases**
- Strict invalid UTF-8 rejection inside parsed quoted strings (except encoded escapes).
- Unterminated or truncated Unicode escape sequences return `ErrUnexpectedEOF`.
- Surrogate logic expects second `\u` sequence immediately; malformed pairs trigger syntax error.

**Study notes**
- Concatenation semantics are a protocol text-format nuance and easy to miss in downstream reimplementations.
- Raw token (`raw`) spans all concatenated literals; decoded `str` is joined value.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/decode_token.go`

**Purpose**
- Defines token model (`Kind`, `Token`) and typed accessor/conversion APIs from parsed tokens to Go primitives.

**Important symbols / configuration**
- Token kinds: `Name`, `Scalar`, message/list delimiters, internal `comma`/`semicolon`, `EOF`.
- Name metadata: `NameKind` (`IdentName`, `TypeName`, `FieldNumber`) + `hasSeparator` bit.
- Scalar metadata: `numberValue`, `stringValue`, `literalValue`; numeric sign bit `isNegative`.
- Accessors/converters: `IdentName`, `TypeName`, `FieldNumber`, `Bool`, `Int32/64`, `Uint32/64`, `Float32/64`, `Enum`.
- Compatibility tables: `boolLits`, `floatLits`.
- `TokenEquals` for exact token structural equality.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `math`, `strconv`, `strings`.
- Internal: `google.golang.org/protobuf/internal/flags` (`ProtoLegacy` behavior).

**Integration role**
- Contract surface between lexer/parser and higher-level semantic decoding code; preserves both raw lexeme and normalized forms.

**Risks / edge cases**
- Many methods panic on wrong token kind/attrs; callers must check type first.
- `Int32/Int64` include legacy C++-compat hex-overflow behavior when `flags.ProtoLegacy` is enabled.
- `Bool` accepts numeric 0/1 in multiple radix forms; may accept more than users expect.

**Study notes**
- `Token.str` is authoritative for numeric parsing (already normalized by lexer), while `raw` preserves exact source spelling.
- `Enum()` explicitly rejects negative literal tokens.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/doc.go`

**Purpose**
- Package contract and scope statement for `internal/encoding/text`.

**Important symbols / configuration**
- No code symbols; policy-level documentation:
  - Parser/composer only (no protobuf semantic knowledge).
  - C++ implementation is reference baseline, but Go intentionally diverges in selected areas.
  - Some Go-accepted grammar is backward-compatibility only; avoid adding new Go-only grammar.

**Dependencies**
- None (doc-only file).

**Integration role**
- Sets design constraints for maintainers and consumers of this internal package.

**Risks / edge cases**
- Divergence policy can be misread; contributors may accidentally broaden grammar in incompatible ways.

**Study notes**
- Treat this doc as guardrails when evaluating parser changes: compatibility with C++ defaults matters more than strict superset/subset claims.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/text/encode.go`

**Purpose**
- Stateful protobuf text-format encoder that emits names, scalars, and message delimiters with configurable formatting.

**Important symbols / configuration**
- `Encoder` config: `indent`, `delims` (`{}` or `<>`), `outputASCII`.
- Construction validation: `NewEncoder` rejects non-space/tab indent and invalid delimiters.
- Write API: `StartMessage`, `EndMessage`, `WriteName`, `WriteBool`, `WriteString`, `WriteFloat`, `WriteInt`, `WriteUint`, `WriteLiteral`.
- Escaping: `appendString`, `indexNeedEscapeInString`.
- Float literals: `appendFloat` maps NaN/±Inf to `nan`/`inf`/`-inf`.
- Stateful formatting: `prepareNext(next encType)` handles spacing/newlines/indent transitions.
- Snapshotting: `Snapshot`/`Reset` allow rollback in higher-level encoders.

**Dependencies**
- Stdlib: `math`, `math/bits`, `strconv`, `strings`, `utf8`.
- Internal: `detrand` (intentional output instability), `errors`.

**Integration role**
- Low-level emitter used by higher layers to serialize prototext while controlling stylistic options.

**Risks / edge cases**
- Output may be intentionally non-stable (`detrand.Bool()` inserts extra spaces), so byte-for-byte deterministic tests can be flaky if not accounted for.
- `WriteLiteral` does no validation; caller must ensure valid enum/literal syntax.
- Invalid UTF-8 in strings is escaped bytewise rather than rejected (by design for bytes-like content).

**Study notes**
- `prepareNext` encodes most formatting behavior; understanding `lastType` transitions explains spacing/newline output.
- `outputASCII=true` forces non-ASCII escaping, useful for strictly ASCII transport/logging.

