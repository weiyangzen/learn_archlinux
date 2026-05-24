# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/encoding/text/decode_number.go

Source group: `group-029276-5afb092f13c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `decode.go`
- **Purpose:** Core token-stream parser for protobuf text format; converts raw bytes into `Token`s via a state-machine driven by previous token kind and nesting context.
- **Important symbols/config:** `Decoder` (`lastCall`, `lastToken`, `lastErr`, `openStack`, `orig`, `in`), `Peek`/`Read` cache behavior, `parseNext` transition logic, `ErrUnexpectedEOF`, `otherCloseChar`, name parsing (`parseFieldName`, `parseTypeName`), scalar routing (`parseScalar`), whitespace/comment skipping via `consume`.
- **Dependencies:** stdlib `bytes`, `fmt`, `io`, `strconv`, `utf8`; internal `google.golang.org/protobuf/internal/errors`; relies on helpers implemented across package (`parseNumber`, `parseStringValue`, token kinds/attrs).
- **Integration role:** Entry-point decoder used by higher layers (e.g., prototext) that enforce semantic protobuf rules; this layer only lexes/parses text grammar and tracks line/column diagnostics.
- **Risks:** Complex `parseNext` state transitions are easy to regress; intentional panics for “impossible” states; permissive/compatibility grammar areas (`[type/url]`, separators, top-level handling) can diverge from C++ behavior if changed.
- **Study notes:** `openStack` is the structural invariant; commas/semicolons are internal-only separators; field-name parsing includes identifier, numeric field number, and bracketed type/extension names with detailed validation.

## `decode_number.go`
- **Purpose:** Numeric lexer/parser for scalar tokens, including decimal/hex/octal/float and optional negative sign with intervening comments/whitespace.
- **Important symbols/config:** `parseNumberValue`, `number` struct (`kind`, `neg`, `size`, `sep`), numeric kind bits (`numDec`, `numHex`, `numOct`, `numFloat`), `number.string()` normalization (removes float suffix `f/F`, strips separator after `-`).
- **Dependencies:** Package-local `consume` and `isDelim`; consumed by `decode.go` and interpreted by token conversion methods in `decode_token.go`.
- **Integration role:** Produces canonical numeric token metadata (`numAttrs`) used later for typed conversions (`Int32`, `Uint64`, `Float64`, etc.).
- **Risks:** Grammar edge-cases around exponent parsing and delimiter checks; acceptance of whitespace/comments after `-` is subtle and can affect security/compat expectations; octal/hex parsing behavior must stay consistent with legacy textproto expectations.
- **Study notes:** Parsing is prefix-based and delimiter-terminated; `parseNumber` returning `size==0` is the only failure signal, so callers must branch carefully.

## `decode_string.go`
- **Purpose:** String scalar parser with protobuf text escape handling and concatenation of adjacent quoted literals.
- **Important symbols/config:** `parseStringValue` (concats `"a"'b'"c"`), `parseString` escape engine, support for octal/hex/`\u`/`\U` escapes and surrogate-pair handling, `UnmarshalString` helper for defval path.
- **Dependencies:** stdlib `bytes`, `strconv`, `strings`, `unicode`, `utf16`, `utf8`; internal `strs.UnsafeString`; uses decoder error/reporting and consume flow.
- **Integration role:** Supplies decoded string payloads for `Token{attrs:stringValue}` and shared unescape utility used by internal default-value decoding.
- **Risks:** Escape parsing is correctness-sensitive; malformed UTF-8/invalid escapes surface syntax errors; concatenation without required separators is intentional grammar behavior and can surprise maintainers.
- **Study notes:** Closing quote is the only boundary requirement; parser validates newline/NUL prohibition inside literals and normalizes Unicode escapes to actual runes.

## `decode_token.go`
- **Purpose:** Defines token model, token kinds/metadata, and typed accessors/conversions from parsed token text to protobuf scalar/name forms.
- **Important symbols/config:** `Kind`, `NameKind`, `Token` fields (`attrs`, `numAttrs`, `raw`, `str`), `hasSeparator`, scalar attr tags (`numberValue`, `stringValue`, `literalValue`), conversion APIs (`Bool`, `Int32`, `Float64`, etc.), compatibility maps `boolLits`/`floatLits`, `TokenEquals`.
- **Dependencies:** stdlib `bytes`, `fmt`, `math`, `strconv`, `strings`; internal `flags` for `ProtoLegacy` behavior on large positive hex to signed conversion.
- **Integration role:** Public-ish internal contract between lexer/parser and semantic unmarshal layer; enforces accessor correctness (panic on wrong token type) and conversion semantics.
- **Risks:** Panicking accessors require disciplined caller checks; legacy mode (`flags.ProtoLegacy`) alters numeric interpretation; bool/float literal acceptance is intentionally C++-compatible and case-sensitive rules matter.
- **Study notes:** `raw` preserves original lexeme while `str` carries normalized content; delimiter/separator validation is mostly parser-level, while type conversion validity is here.

## `doc.go`
- **Purpose:** Package contract and scope statement for `internal/encoding/text`.
- **Important symbols/config:** Documents non-goal of full semantic protobuf understanding; C++ `TextFormat` treated as practical reference but not strict superset/subset target.
- **Dependencies:** None (documentation-only).
- **Integration role:** Sets policy boundaries for contributors: allow compatibility where needed, avoid adding Go-only grammar quirks, and intentionally avoid known C++ bugs.
- **Risks:** Misreading this guidance can introduce unintentional grammar drift or backward-incompatible behavior.
- **Study notes:** Explicitly notes text format as “almost JSON superset” with key differences (identifier keys, top-level message form).

## `encode.go`
- **Purpose:** Text-format emitter for protobuf constructs and scalar values, with optional pretty indentation, delimiter style, and ASCII-escaped output mode.
- **Important symbols/config:** `Encoder`, `encoderState`, `NewEncoder(indent, delims, outputASCII)`, structural writers (`StartMessage`, `EndMessage`, `WriteName`), scalar writers (`WriteString`, `WriteInt`, `WriteFloat`, etc.), `prepareNext` spacing/newline policy, `Snapshot`/`Reset`.
- **Dependencies:** stdlib `math`, `math/bits`, `strconv`, `strings`, `utf8`; internal `detrand` (intentional unstable spacing), `errors`.
- **Integration role:** Low-level serializer used by higher protobuf text marshaling layers that decide field ordering/selection; this component handles lexical formatting and escaping.
- **Risks:** Output is intentionally non-stable in whitespace due to `detrand.Bool()`; callers needing deterministic byte-for-byte output must account for this. Delimiter/indent validation is strict and can fail construction.
- **Study notes:** `appendString` is the main escaping path; `outputASCII=true` forces non-ASCII escaping; `Snapshot`/`Reset` enable rollback-style encoding flows without reallocating encoder objects.

