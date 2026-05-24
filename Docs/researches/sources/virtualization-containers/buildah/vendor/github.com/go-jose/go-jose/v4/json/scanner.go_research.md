# Research: sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/scanner.go

Source group: `group-027694-536a1cd9718a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/LICENSE`
- **Purpose:** BSD-3-Clause-style license text for this vendored JSON fork.
- **Important terms/configuration:** Requires copyright + license retention in source/binary redistribution; prohibits using Google/contributor names for endorsement.
- **Dependencies/integration role:** Legal metadata consumed by downstream redistributors (Buildah/go-jose vendoring chain).
- **Risks:** Compliance risk if this file/conditions are omitted in repackaging.
- **Study notes:** Treat as inherited third-party license boundary for any redistribution/audit work.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/README.md`
- **Purpose:** Explains why this package forks Go’s `encoding/json` (Go 1.6 lineage) for safer JOSE handling.
- **Important symbols/configuration:** Two behavioral changes are explicitly documented:
  - case-sensitive object member matching on unmarshal,
  - duplicate-key rejection during object decode.
- **Dependencies/integration role:** Sets semantic contract for `go-jose` parsing consistency across languages.
- **Risks:** If callers assume stdlib `encoding/json` behavior, they may hit stricter parsing failures.
- **Study notes:** Use this README as the authoritative delta against standard library semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/decode.go`
- **Purpose:** Core unmarshal implementation (`Unmarshal`, `decodeState`) with reflection-based decoding plus strict object-key checks.
- **Important symbols/configuration:**
  - `Unmarshal`, `Decoder`-shared `decodeState`, `Unmarshaler`, `Number`.
  - `NumberUnmarshalType` enum: `UnmarshalFloat`, `UnmarshalJSONNumber`, `UnmarshalIntOrFloat`.
  - `convertNumber` controls interface-number materialization strategy.
  - `object` / `objectInterface` enforce **duplicate key rejection** via `keys` map.
  - Struct field matching uses exact byte equality (`bytes.Equal(ff.nameBytes, []byte(key))`), implementing **case-sensitive** matching.
- **Dependencies:** `scanner` state machine (`scanWhile`, `nextValue`, `checkValid`), `cachedTypeFields` from `encode.go`, tag parsing behavior via `field.quoted`.
- **Integration role:** Decoding backbone used by both one-shot `Unmarshal` and streaming `Decoder.Decode`; enforces JOSE-oriented strictness.
- **Risks:**
  - Top-level comments still describe case-insensitive matching (stale relative to implementation).
  - Panic/recover error flow requires care when modifying internals.
  - `UnmarshalIntOrFloat` may coerce scientific integer-looking values through float path before int cast.
- **Study notes:** Trace `value -> object/array/literal -> literalStore`; strictness lives mainly in `object`/`objectInterface`.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/encode.go`
- **Purpose:** Reflection-based JSON marshaler and struct-field discovery/cache logic.
- **Important symbols/configuration:**
  - Public API: `Marshal`, `MarshalIndent`, `HTMLEscape`.
  - Interfaces/errors: `Marshaler`, `UnsupportedTypeError`, `UnsupportedValueError`, `MarshalerError`.
  - Encoder cache/pool: `encoderCache`, `encodeStatePool` for performance.
  - Field resolution pipeline: `typeFields`, `dominantField`, `cachedTypeFields`.
  - String escaping includes `<`, `>`, `&`, U+2028/U+2029 hardening.
- **Dependencies:** `tags.go` (`parseTag`, `tagOptions.Contains`), `indent.go` (`Indent`), shared `numberType` / `isValidNumber` from decode side.
- **Integration role:** Produces canonical JSON for go-jose structures; field cache is also reused by decode-side struct matching metadata.
- **Risks:**
  - Unsupported kinds (chan/func/complex) hard-fail.
  - Cyclic data not handled (infinite recursion risk as documented).
  - Subtle field dominance/tag conflict rules can hide fields silently.
- **Study notes:** For schema/debugging issues, inspect `typeFields` + `dominantField` first; for escaping/security output, inspect `string`/`stringBytes`.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/indent.go`
- **Purpose:** JSON post-processing helpers: compaction and pretty indentation.
- **Important symbols/configuration:**
  - `Compact`/`compact` remove insignificant whitespace.
  - Optional `escape` mode in `compact` performs HTML-safe escaping.
  - `Indent` applies prefix+indent while preserving trailing whitespace behavior.
- **Dependencies:** `scanner` opcodes/state progression; shared hex table from encoder.
- **Integration role:** Used by marshal path (`marshalerEncoder` validates custom JSON via `compact`; `MarshalIndent` formats output).
- **Risks:** Relies on scanner correctness; malformed input truncates appended output back to `origLen`.
- **Study notes:** `compact` doubles as validator/sanitizer for custom `MarshalJSON` bytes.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/scanner.go`
- **Purpose:** Low-level JSON lexical/state machine used across decode, token streaming, validation, and formatting.
- **Important symbols/configuration:**
  - Entry helpers: `checkValid`, `nextValue`.
  - Core types: `scanner`, `SyntaxError`.
  - Opcode model (`scanBeginObject`, `scanEnd`, `scanError`, etc.) and parse-state stack (`parseObjectKey`, `parseArrayValue`, ...).
  - 1-byte undo mechanism (`undo`, `stateRedo`) supports caller lookahead/backtracking.
- **Dependencies:** `strconv` only; foundational utility for most package operations.
- **Integration role:** Shared parser substrate for `decode.go`, `stream.go`, and `indent.go`.
- **Risks:** Hand-written FSM is performance-oriented but fragile for modifications; state transition bugs can cascade package-wide.
- **Study notes:** Keep a mental model of `stateBeginValue -> ... -> stateEndValue`; many higher-level behaviors are scanner-opcode driven.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/stream.go`
- **Purpose:** Streaming decode/encode APIs (`Decoder`, `Encoder`), token API, and `RawMessage`.
- **Important symbols/configuration:**
  - `Decoder.Decode`, `readValue`, `refill`, `Buffered`.
  - Number mode controls: deprecated `UseNumber`, current `SetNumberType`.
  - Token stream state machine: `tokenState`, `tokenStack`, `Token()`, `More()`.
  - `RawMessage` passthrough marshal/unmarshal behavior.
- **Dependencies:** Uses `decodeState`, `scanner`, and encoder pool/state from `encode.go`.
- **Integration role:** Enables incremental parsing/writing over `io.Reader`/`io.Writer` for larger or streaming JOSE payloads.
- **Risks:**
  - Decoder buffers and may read past requested value (documented side effect).
  - Persistent `dec.err` / `enc.err` make instances effectively terminal after certain I/O failures.
  - Token API correctness depends on careful `tokenState` transitions.
- **Study notes:** For streaming bugs, inspect `readValue` end-detection logic and token separator handling (`tokenPrepareForDecode`).

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/json/tags.go`
- **Purpose:** Minimal parser/helpers for struct `json` tags.
- **Important symbols/configuration:**
  - `parseTag(tag)` splits name/options at first comma.
  - `tagOptions.Contains(optionName)` checks comma-separated options.
- **Dependencies:** `strings` only.
- **Integration role:** Consumed by struct field discovery (`typeFields`) to implement `omitempty`, `string`, renaming, ignore (`-`).
- **Risks:** Simple parser intentionally does not support escaping/complex tag grammars; behavior is deterministic but minimal.
- **Study notes:** Small but central: tag interpretation here directly affects both marshal and unmarshal field selection.

