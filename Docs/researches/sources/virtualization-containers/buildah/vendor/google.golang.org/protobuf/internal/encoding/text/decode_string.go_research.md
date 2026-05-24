# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go

Source group: `group-028228-b46002a96b8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/decode.go`

- **Purpose**
  - Core tokenizer/state machine for protobuf text-format decoding.
  - Converts raw bytes into `Token` stream (`Name`, `Scalar`, message/list delimiters, `EOF`) with position-aware syntax errors.

- **Important symbols / configuration**
  - `Decoder` fields: `lastCall`, `lastToken`, `lastErr` implement `Peek`/`Read` semantics; `openStack` tracks nesting (`{`, `<`, `[`); `orig`/`in` support offsets and diagnostics.
  - `parseNext(lastKind Kind)`: main transition table driven by previous token kind and current nesting context.
  - `currentOpenKind`, `pushOpenStack`, `popOpenStack`: structural tracking and close-char validation.
  - `parseFieldName`: supports identifier names, numeric field numbers, and bracketed type/extension names.
  - `parseTypeName`: permissive-but-checked parser for `[type]` and `[url/type]` forms, including `%xx`.
  - `parseScalar`: dispatches string/literal/number value parsing.
  - Error helpers: `newSyntaxError`, `ErrUnexpectedEOF`, `Position`, `errId`.

- **Dependencies**
  - Internal package peers: number/string parsers and `Token` definitions.
  - `google.golang.org/protobuf/internal/errors` for formatted errors.
  - Stdlib: `bytes`, `fmt`, `io`, `strconv`, `unicode/utf8`.

- **Integration role**
  - Front-end lexical parser used by higher-level protobuf text unmarshaling layers.
  - Intentionally syntax-focused: semantic validation (e.g., required separators by field type) is deferred upstream.

- **Risks / edge cases**
  - Large manual state machine; maintenance risk for transition regressions.
  - Panics are used for “impossible” states (`parseNext` fallback, invalid `openStack` contents).
  - `consume` strips `#` comments globally; behavior depends on exact text-format compatibility expectations.
  - Field-number acceptance is restricted to non-negative decimal int32 in tokenization step.

- **Study notes**
  - Read `parseNext` alongside `Kind` constants to understand legal token sequences.
  - Track how `openStack` plus `otherCloseChar` enforces `}` vs `>` matching.
  - `parseTypeName` is a key compatibility hotspot (Any URLs and extensions).


### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go`

- **Purpose**
  - Parses numeric scalars from decoder input and annotates number metadata for later typed conversion.

- **Important symbols / configuration**
  - `parseNumberValue`: wraps `parseNumber`, emits `Scalar` token with `attrs=numberValue`, sets `numAttrs` (base/float + negative bit), and canonical numeric string via `number.string`.
  - Number kind bits: `numDec`, `numHex`, `numOct`, `numFloat`; sign bit `isNegative` lives in token-level metadata.
  - `number{kind,neg,size,sep}`: `sep` captures whitespace/comments between `-` and numeric body.
  - `parseNumber`: recognizes decimal/hex/octal integers and float forms (`.`, exponent, optional `f/F`) with delimiter checks.

- **Dependencies**
  - Uses `consume` and `isDelim` from `decode.go`.
  - Consumed by `decode.go` (`parseScalar`) and interpreted by accessors in `decode_token.go`.

- **Integration role**
  - Supplies lexical correctness + token annotations; conversion/range behavior is deferred to `Token` numeric accessor methods.

- **Risks / edge cases**
  - Float exponent path (`e/E`) allows branch on `len(s) >= 2`; subtle malformed tails rely on later delimiter/parse checks.
  - Accepts `-` followed by comments/whitespace before digits (compat behavior), which may surprise strict parsers.
  - Octal handling is legacy-sensitive (`0...` path).

- **Study notes**
  - Distinguish lexical validity here from semantic acceptance in `Token.Int*`/`Uint*`/`Float*`.
  - `number.string` behavior is important for removing suffixes and sign separators before `strconv` parsing.


### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/decode_string.go`

- **Purpose**
  - Parses text-format string scalars, including escape sequences and concatenated adjacent string literals.

- **Important symbols / configuration**
  - `parseStringValue`: repeatedly parses `'...'` / `"..."` chunks and concatenates (`"foo""bar"` valid).
  - `parseString`: low-level quoted-string parser with UTF-8 checks and escape handling:
    - Simple escapes (`\n`, `\t`, etc.), octal, hex (`\x`), Unicode (`\u`, `\U`), surrogate pair decoding.
  - `indexNeedEscapeInBytes` fast-paths scanning via shared `indexNeedEscapeInString`.
  - `UnmarshalString`: helper used by internal default-value decoding.

- **Dependencies**
  - Stdlib: `bytes`, `strconv`, `strings`, `unicode`, `unicode/utf16`, `unicode/utf8`.
  - Internal `strs.UnsafeString` for efficient byte→string view.

- **Integration role**
  - String scalar branch for `decode.go::parseScalar`; reused utility for internal defval parsing.

- **Risks / edge cases**
  - Invalid UTF-8 is rejected in text strings (except encoder side has bytes-oriented behavior).
  - Escape parsing is complex; surrogate and partial escape EOF handling are common bug surfaces.
  - Concatenated literal behavior can affect consumers expecting one-token-one-literal mental model.

- **Study notes**
  - Compare accepted escapes with C++ text-format behavior for compatibility-sensitive changes.
  - Follow `raw` vs `str`: token raw keeps serialized bytes; `str` is fully unescaped/concatenated.


### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/decode_token.go`

- **Purpose**
  - Defines token model (`Kind`, `Token`) and typed accessors that convert lexical tokens into concrete Go values.

- **Important symbols / configuration**
  - `Kind` enum includes internal parser-only separators (`comma`, `semicolon`) and `bof`.
  - `NameKind`: `IdentName`, `TypeName`, `FieldNumber`; `hasSeparator` bit overlays `Token.attrs`.
  - Scalar attrs: `numberValue`, `stringValue`, `literalValue`; `numAttrs` includes sign/base/float bits.
  - Accessors:
    - Name-side: `NameKind`, `HasSeparator`, `IdentName`, `TypeName`, `FieldNumber`.
    - Scalar-side: `String`, `Enum`, `Bool`, `Int32/64`, `Uint32/64`, `Float32/64`.
  - Compatibility maps: `boolLits`, `floatLits`; legacy numeric behavior gated by `flags.ProtoLegacy`.
  - `TokenEquals` for structural equality checks.

- **Dependencies**
  - Stdlib: `bytes`, `fmt`, `math`, `strconv`, `strings`.
  - Internal: `google.golang.org/protobuf/internal/flags`.

- **Integration role**
  - Contract between tokenizer (`decode*.go`) and semantic unmarshaling layers.
  - Encapsulates conversion/compatibility policy so parser stays syntax-oriented.

- **Risks / edge cases**
  - Many accessors panic on wrong token kind; callers must guard with kind/boolean-returning helpers.
  - Legacy proto1 hex reinterpretation under `flags.ProtoLegacy` can produce surprising signed results.
  - `Bool` accepts numeric representations of 0/1 (including oct/hex forms), broadening accepted input.

- **Study notes**
  - Treat `attrs`/`numAttrs` bit-level conventions as ABI-like within this internal package.
  - Validate caller patterns to avoid panic paths in mixed token streams.


### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/doc.go`

- **Purpose**
  - Package-level contract and scope statement for protobuf text encoding/decoding implementation.

- **Important symbols / configuration**
  - No code symbols; key policy statements:
    - Parser/composer only, no protobuf semantic knowledge.
    - C++ TextFormat is reference, but Go intentionally diverges in selected places.
    - Go keeps some liberal grammar for backward compatibility; avoids known C++ bug behaviors.
    - Top-level text value is an undelimited message; format is “almost JSON superset” with notable differences.

- **Dependencies**
  - Documentation-only file; no imports.

- **Integration role**
  - Normative guidance for maintainers and reviewers on compatibility boundaries and change direction.

- **Risks / edge cases**
  - Ambiguity from “no formal spec” means behavior must be validated against real-world interoperability and historical Go behavior.

- **Study notes**
  - Use this file as policy baseline before changing parser permissiveness/strictness.


### `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/encoding/text/encode.go`

- **Purpose**
  - Stateful protobuf text-format writer for names, scalars, and message delimiters, with configurable indentation, delimiters, and ASCII escaping.

- **Important symbols / configuration**
  - `Encoder` + `encoderState`: tracks output buffer, indentation depth, and previous emission type.
  - `NewEncoder(buf, indent, delims, outputASCII)`:
    - `indent` must be spaces/tabs only.
    - `delims` allowed: `{}` or `<>` (default `{}`).
    - `outputASCII` forces non-ASCII escaping.
  - Emission APIs: `StartMessage`, `EndMessage`, `WriteName`, `WriteBool`, `WriteString`, `WriteFloat`, `WriteInt`, `WriteUint`, `WriteLiteral`.
  - `prepareNext`: formatting/state transitions for single-line vs multi-line output.
  - `appendString`: escape strategy for control chars, quotes, backslashes, Unicode.
  - `appendFloat`: canonical text literals for NaN/±Inf.
  - `Snapshot`/`Reset`: transactional emit support for callers.

- **Dependencies**
  - Stdlib: `math`, `math/bits`, `strconv`, `strings`, `unicode/utf8`.
  - Internal: `detrand` (intentional unstable spacing), `errors`.

- **Integration role**
  - Low-level serializer used by higher-level text marshaling logic; caller is responsible for valid token sequence/order.

- **Risks / edge cases**
  - Output intentionally unstable in spacing via `detrand.Bool()`; unsuitable for deterministic golden text unless caller normalizes.
  - API does not enforce semantic sequencing; misuse can emit syntactically invalid structures.
  - `outputASCII` and control-char escaping behavior must match downstream parser expectations.

- **Study notes**
  - Understand `prepareNext` as the formatting backbone (especially newline/indent transitions).
  - `Snapshot`/`Reset` can be used for speculative encoding paths in upstream marshaler logic.

