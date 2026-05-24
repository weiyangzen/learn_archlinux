# Research: sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/scanner.go

Source group: `group-035251-3918d1c68b00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/LICENSE`
- **Purpose**: BSD-3-Clause style license for this vendored JSON fork.
- **Important terms/config**: Requires retaining copyright + disclaimer; disallows using Google/contributor names for endorsement without permission.
- **Dependencies**: Legal metadata only.
- **Integration role**: Governs redistribution/use of this vendored code inside Podman/go-jose.
- **Risks**: Compliance risk if notices are dropped in source/binary redistribution.
- **Study notes**: Treat as inherited upstream license obligations for this subtree.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/README.md`
- **Purpose**: Explains why this is a “Safe JSON” fork of `encoding/json` (Go 1.6 lineage).
- **Important symbols/configuration**: Two behavioral deltas: case-sensitive object-key matching and duplicate-key rejection.
- **Dependencies**: Policy document for behavior implemented in decoder.
- **Integration role**: Documents JOSE-focused interoperability/safety constraints for consumers.
- **Risks**: Compatibility differences vs stdlib `encoding/json` may break callers expecting case-insensitive matching or “last key wins”.
- **Study notes**: Use this README as the intent source when evaluating decoder behavior changes.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/decode.go`
- **Purpose**: Core JSON deserialization engine (`Unmarshal`) using scanner + reflection.
- **Important symbols/configuration**:
  - `Unmarshal`, `decodeState`, panic/recover error path.
  - `Number`, `NumberUnmarshalType` (`UnmarshalFloat`, `UnmarshalJSONNumber`, `UnmarshalIntOrFloat`).
  - `object`/`objectInterface` enforce duplicate-key rejection via per-object `keys` map.
  - Struct field lookup uses exact byte match (`bytes.Equal(ff.nameBytes, []byte(key))`), aligning with case-sensitive policy.
  - `literalStore` handles primitive conversion, `,string` tag handling, base64 decode for `[]byte`, and numeric overflow checks.
- **Dependencies**: `scanner`/`checkValid`/`nextValue` from `scanner.go`; field metadata cache (`cachedTypeFields`) and tag parsing support from encoder/tags code.
- **Integration role**: Used directly by `Unmarshal` and indirectly by streaming `Decoder.Decode`.
- **Risks**:
  - Heavy reflection and recursive decoding cost.
  - Panic-based internal control flow increases maintenance complexity.
  - Numeric coercion mode (`UnmarshalIntOrFloat`) can surprise callers (precision/representation edges).
  - Duplicate-key hard failure can reject payloads accepted by other parsers.
- **Study notes**: Top-level comments still describe case-insensitive matching (stdlib wording), but implementation is stricter; rely on code behavior, not legacy comment text.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/encode.go`
- **Purpose**: Core JSON serialization (`Marshal`, `MarshalIndent`, HTML-safe escaping).
- **Important symbols/configuration**:
  - `encodeState`, `encoderFunc`, `typeEncoder` dispatch + recursive encoder cache.
  - Interface hooks: `Marshaler`, `encoding.TextMarshaler`.
  - Struct field selection via `typeFields`/`dominantField`, honoring tags (`omitempty`, `string`).
  - Deterministic map output: string keys sorted before emission.
  - `string`/`stringBytes` escape `<`, `>`, `&`, U+2028/U+2029 for script safety.
- **Dependencies**: Reflection/sync; `compact` from `indent.go` for validating custom `MarshalJSON` output.
- **Integration role**: Main outbound JSON path; shared field-cache logic also supports decode mapping.
- **Risks**:
  - No cycle detection (can recurse infinitely on cyclic graphs).
  - Rejects NaN/Inf (`UnsupportedValueError`).
  - Only string-key maps supported.
- **Study notes**: `typeFields` embedding conflict resolution is central for compatibility with stdlib-like tag/embedding semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/indent.go`
- **Purpose**: Formatting/minification helpers (`Indent`, `Compact`) for valid JSON byte streams.
- **Important symbols/configuration**:
  - `compact(dst, src, escape bool)` optionally HTML-escapes while compacting.
  - `Indent` preserves trailing whitespace from input but normalizes structure spacing/newlines.
- **Dependencies**: Scanner state machine (`scanner`), shared hex table.
- **Integration role**: Used by `MarshalIndent`; also used internally to validate/compact bytes from custom marshalers.
- **Risks**: Operates on raw bytes; malformed input returns syntax errors and truncates destination back to original length.
- **Study notes**: `escape=true` path mirrors encoder’s script-safety escaping behavior.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/scanner.go`
- **Purpose**: Low-level JSON lexical/state parser used across validation, decoding, tokenization, and formatting.
- **Important symbols/configuration**:
  - `scanner` with step-function state machine and parse stack.
  - Publicly used helpers: `checkValid`, `nextValue`.
  - Opcodes (`scanBeginObject`, `scanEnd`, `scanError`, etc.) drive higher-level control flow.
  - `undo`/`stateRedo` provide 1-byte rollback used by decoder logic.
- **Dependencies**: Minimal (`strconv` for diagnostics).
- **Integration role**: Foundational component shared by `decode.go`, `indent.go`, and `stream.go`.
- **Risks**: Hand-written state machine is correctness-sensitive; subtle state/offset bugs can affect all consumers.
- **Study notes**: Understand `stateEndValue` and top-level termination rules first; most higher-level behavior depends on these transitions.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/stream.go`
- **Purpose**: Streaming API (`Decoder`, `Encoder`), token-level parsing, and `RawMessage`.
- **Important symbols/configuration**:
  - `Decoder.Decode` reads one whole JSON value (`readValue`) then delegates to `decodeState`.
  - Number mode controls: deprecated `UseNumber`, preferred `SetNumberType`.
  - Token API state machine (`tokenState`, `tokenStack`, `Token`, `More`, `Delim`) enforces delimiter correctness.
  - `Encoder.Encode` appends newline after each value.
  - `RawMessage` defers decode or preserves raw JSON blobs.
- **Dependencies**: `io`, `bytes`, shared decode/encode/scanner internals.
- **Integration role**: Entry point for stream-based processing and incremental token consumers.
- **Risks**:
  - Decoder is buffered and may over-read beyond requested value.
  - Sticky `dec.err`/`enc.err` behavior means one I/O failure poisons future calls.
  - Token/Decode interleaving depends on internal token state correctness.
- **Study notes**: `readValue` + scanner interaction is key for handling partial reads and EOF edge cases.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/json/tags.go`
- **Purpose**: Parse and query struct `json` tag options.
- **Important symbols/configuration**:
  - `parseTag(tag)` splits name/options on first comma.
  - `tagOptions.Contains("omitempty"|"string"|...)` checks option membership.
- **Dependencies**: `strings` only.
- **Integration role**: Used by field-discovery logic in encoder (and indirectly decode field mapping via shared cached fields).
- **Risks**: Simple comma-splitting means malformed/custom tag formats are not normalized beyond exact option-token matching.
- **Study notes**: This small helper drives major behavior (`omitempty`, quoted numeric/string encoding) through `typeFields`.

