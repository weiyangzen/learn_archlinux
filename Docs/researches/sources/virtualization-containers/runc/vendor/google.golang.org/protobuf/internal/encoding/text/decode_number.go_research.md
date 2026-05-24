# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go

Source group: `group-037181-1a15e37d84d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/decode.go`

- **Purpose**: Core tokenizing parser for protobuf text format input; implements stateful `Decoder` with `Read`/`Peek`, structural stack tracking, field-name/scalar parsing, whitespace/comment skipping, and syntax-positioned errors.
- **Important symbols/configuration**:
  - `Decoder{lastCall,lastToken,lastErr,openStack,orig,in}`: parser state machine + source tracking.
  - `parseNext(lastKind Kind)`: central transition table for legal next tokens by context (`bof`, `Name`, `Scalar`, braces/brackets, separators).
  - `openStack` + `currentOpenKind()/pushOpenStack()/popOpenStack()`: nesting validation for `{}`, `<>`, `[]`.
  - `parseFieldName`, `parseTypeName`, `parseScalar`, `parseLiteralValue`, `parseIdent`, `consume`, `errId`.
  - Error helpers: `ErrUnexpectedEOF`, `newSyntaxError`, mismatch checks via `otherCloseChar`.
- **Dependencies**:
  - Internal: `Token`, `Kind`, number/string parsers in sibling files.
  - Stdlib: `bytes`, `fmt`, `io`, `strconv`, `utf8`.
  - Protobuf internal: `google.golang.org/protobuf/internal/errors`.
- **Integration role**: Produces normalized tokens consumed by higher-level prototext unmarshaling/semantic validation layers; deliberately separates syntax parsing from protobuf schema semantics.
- **Risks**:
  - Complex state transitions can hide edge-case bugs; unexpected combinations intentionally `panic` (“should be impossible” paths).
  - Accepts some liberal grammar for compatibility (e.g., comments/whitespace in places, extension/type URL handling), which may diverge from strict expectations.
  - `Position` uses rune counting; diagnostics may still be tricky with malformed UTF-8.
- **Study notes**:
  - Read `parseNext` as a finite-state machine keyed by previous token kind.
  - `Name` token separator `:` is optional at parse layer (`hasSeparator` only records presence).
  - `parseTypeName` is nuanced: URL prefix + typename validation rules and backward-compat exceptions.

---

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go`

- **Purpose**: Numeric literal scanner and token constructor for scalar numbers.
- **Important symbols/configuration**:
  - `parseNumberValue()`: converts parsed `number` to `Token{attrs:numberValue,numAttrs,...}`.
  - Numeric kinds: `numDec`, `numHex`, `numOct`, `numFloat`; sign bit `isNegative`.
  - `number{kind,neg,size,sep}` where `sep` preserves support for whitespace/comments after leading `-`.
  - `parseNumber(input)`: recognizes integer/float forms including hex, octal, exponent, optional `f/F`.
- **Dependencies**:
  - Reuses `consume` and `isDelim` from `decode.go`.
  - Used by token conversion accessors in `decode_token.go`.
- **Integration role**: Supplies syntax-level numeric canonicalization (`num.string`) so later `Token.Int*`/`Uint*`/`Float*` can parse consistently.
- **Risks**:
  - Legacy-compatible forms (octal, spaced negative sign) can surprise consumers expecting strict modern numeric syntax.
  - Float/integer ambiguity resolved by scanner rules; edge forms need careful tests (`.`-prefixed, exponent-only invalid forms).
- **Study notes**:
  - `num.string` strips float suffix and internal sign separators before strconv conversion.
  - Delimiter check at end is critical to reject partial matches like `123abc`.

---

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go`

- **Purpose**: Parses quoted string scalars, including protobuf escape sequences and concatenated adjacent literals.
- **Important symbols/configuration**:
  - `parseStringValue()`: loops over adjacent `'`/`"` literals and concatenates.
  - `parseString()`: decodes escapes (`\n`, octal, hex, `\u`, `\U`, surrogate pairs) and validates UTF-8/newline/null constraints.
  - `UnmarshalString(s)`: helper used by internal default-value parsing (`defval` path).
- **Dependencies**:
  - Stdlib: `bytes`, `strconv`, `strings`, `unicode`, `utf16`, `utf8`.
  - Internal: `google.golang.org/protobuf/internal/strs` for zero-copy conversion in `indexNeedEscapeInBytes`.
- **Integration role**: Provides exact textproto string semantics for decoder tokens; critical for both `string` and `bytes` textual input representation.
- **Risks**:
  - Escape handling complexity (especially surrogate-pair logic) is error-prone if modified.
  - Invalid UTF-8 and control-char behavior differs from some generic parsers; compatibility-sensitive.
- **Study notes**:
  - Concatenation without required whitespace is intentional (`"a"'b'"c"`).
  - Error surfaces are syntax errors with line/column from shared decoder state.

---

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/decode_token.go`

- **Purpose**: Defines token model (`Kind`, `Token`) and typed value accessors/conversions for parsed textproto scalars/names.
- **Important symbols/configuration**:
  - `Kind` enum includes internal separators (`comma`, `semicolon`) and structural kinds.
  - `NameKind`: `IdentName`, `TypeName`, `FieldNumber`; `hasSeparator` bit in `Token.attrs`.
  - Scalar tags: `numberValue`, `stringValue`, `literalValue`; number metadata in `numAttrs` + `isNegative`.
  - Accessors: `String`, `Enum`, `Bool`, `Uint32/64`, `Int32/64`, `Float32/64`, plus strict panic-on-wrong-kind name accessors.
  - Compatibility maps: `boolLits`, `floatLits`; legacy numeric behavior gated by `flags.ProtoLegacy`.
- **Dependencies**:
  - Stdlib: `bytes`, `fmt`, `math`, `strconv`, `strings`.
  - Internal: `google.golang.org/protobuf/internal/flags`.
- **Integration role**: Boundary between tokenizer and semantic unmarshaler: stores raw token bytes and exposes typed conversion logic with protobuf/C++-compat quirks.
- **Risks**:
  - Panic-based misuse detection in accessors requires caller discipline.
  - Legacy mode (`ProtoLegacy`) changes numeric acceptance; behavior may vary by runtime flags.
  - `Enum()` rejects negative literals by design; callers must use numeric accessors for signed enum representations.
- **Study notes**:
  - `Bool()` accepts numeric `0/1` forms for compatibility.
  - Float accessors treat range overflow as valid infinities when strconv reports `ErrRange`.

---

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/doc.go`

- **Purpose**: Package contract and compatibility policy for protobuf text format implementation.
- **Important symbols/configuration**:
  - States no full formal spec; C++ `TextFormat` is reference, but Go is neither strict superset nor subset.
  - Explicit policy: permit some historical Go compatibility, avoid replicating known C++ bugs.
- **Dependencies**: Documentation-only file.
- **Integration role**: Sets expectations for parser/encoder behavior and why grammar choices may look inconsistent vs strict spec assumptions.
- **Risks**:
  - Consumers assuming exact C++ parity may hit edge-case differences.
  - Backward-compat allowances can preserve surprising grammar acceptance.
- **Study notes**:
  - Top-level textproto must be an unwrapped message (unlike JSON object delimiters).
  - Use this file as rationale when evaluating odd grammar behavior elsewhere.

---

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/encoding/text/encode.go`

- **Purpose**: Stateful writer for protobuf text format tokens and scalar serialization, with configurable indentation, delimiters, and ASCII escaping.
- **Important symbols/configuration**:
  - `Encoder` + `encoderState{lastType,indents,out}` drive output sequencing.
  - `NewEncoder(buf, indent, delims, outputASCII)` validates:
    - `indent` only spaces/tabs,
    - delimiters only `{}` or `<>`,
    - `outputASCII` controls unicode escaping strategy.
  - Write APIs: `StartMessage/EndMessage`, `WriteName`, `WriteBool/String/Float/Int/Uint/Literal`.
  - `prepareNext(next encType)`: spacing/newline/indent FSM; intentionally injects randomized extra spaces via `detrand.Bool()`.
  - `Snapshot/Reset` support rollback-style emit flows.
- **Dependencies**:
  - Stdlib: `math`, `math/bits`, `strconv`, `strings`, `utf8`.
  - Internal: `detrand` (unstable spacing), `errors`.
- **Integration role**: Low-level text emitter used by higher-level prototext marshaling; caller is responsible for valid token order/structure.
- **Risks**:
  - Output intentionally non-stable in whitespace (random extra spaces), which can break text diffs/golden tests if not normalized.
  - API does not enforce semantic correctness; misuse can emit syntactically odd or invalid message sequences.
  - `outputASCII` may increase verbosity and affect readability.
- **Study notes**:
  - `appendString` escapes control chars and optionally all non-ASCII; treats invalid UTF-8 bytes as byte escapes (important for `bytes` fields).
  - `AppendString` helper exposes escaping behavior independent of full encoder.

