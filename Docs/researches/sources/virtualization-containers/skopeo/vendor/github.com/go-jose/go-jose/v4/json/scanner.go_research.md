# Research: sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/scanner.go

Source group: `group-037302-4f53d72aae68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/LICENSE`
- **Purpose:** BSD-3-Clause-style license text for this vendored JSON fork.
- **Important terms/configuration:** Redistribution allowed (source/binary, with/without modification) with attribution, disclaimer retention, and non-endorsement clause.
- **Dependencies:** None (legal metadata).
- **Integration role:** Governs reuse/distribution obligations for this vendored subtree inside Skopeo/go-jose.
- **Risks:** Compliance risk if attribution/disclaimer/non-endorsement terms are dropped in downstream packaging.
- **Study notes:** Treat as inherited upstream Go Authors license for this forked implementation.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/README.md`
- **Purpose:** Documents why this is a “Safe JSON” fork of Go `encoding/json` (from Go 1.6 lineage).
- **Important symbols/configuration:** Two explicit behavioral changes:
  - case-sensitive object member matching on decode
  - duplicate-key rejection during object decode
- **Dependencies:** Tied to JOSE interoperability/security expectations.
- **Integration role:** Defines the package’s security posture for strict JOSE parsing.
- **Risks:** Callers expecting stdlib permissiveness may break on previously accepted inputs.
- **Study notes:** Use this README as the contract when interpreting decode behavior differences.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/decode.go`
- **Purpose:** Core unmarshaling implementation (`Unmarshal`, reflection-based decode engine, literal parsing/unquoting).
- **Important symbols/configuration:**
  - `Unmarshal`, `Decoder`-shared `decodeState`
  - strict duplicate-key detection in `object`/`objectInterface` via `keys` map and hard error
  - struct key matching uses exact byte equality (`bytes.Equal(ff.nameBytes, []byte(key))`) for case-sensitive behavior
  - numeric policy via `NumberUnmarshalType` (`UnmarshalFloat`, `UnmarshalJSONNumber`, `UnmarshalIntOrFloat`)
  - `indirect` handles pointer allocation and `Unmarshaler`/`encoding.TextUnmarshaler`
  - `literalStore`, `convertNumber`, `isValidNumber`, `unquoteBytes`
- **Dependencies:** `scanner`/`nextValue` from `scanner.go`; struct field cache from `encode.go` (`cachedTypeFields`); `parseTag` behavior indirectly through field metadata.
- **Integration role:** Enforces strict JOSE-safe parse semantics for both direct `Unmarshal` and stream decode paths.
- **Risks:**
  - Comment drift: top-level docs still mention case-insensitive fallback, but implementation is strict case-sensitive.
  - Stricter duplicate-key rejection can surface as hard failures in legacy/loose JSON producers.
  - `UnmarshalIntOrFloat` may coerce scientific notation integral floats to `int64`; consumers must expect mixed numeric concrete types.
- **Study notes:** Focus on `object`, `literalStore`, and `indirect` for behavior-critical paths; they define most compatibility/security differences.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/encode.go`
- **Purpose:** Core marshaling engine (`Marshal`, type encoder dispatch, struct/map/slice encoders, string escaping).
- **Important symbols/configuration:**
  - `encodeState`, `encoderCache`, `typeEncoder`/`newTypeEncoder`
  - interface hooks: `Marshaler`, `encoding.TextMarshaler`
  - struct field discovery/caching: `typeFields`, `dominantField`, `cachedTypeFields`
  - deterministic map key order via sorted `stringValues`
  - security escaping in string emitters (`<`, `>`, `&`, U+2028, U+2029)
  - `string` tag handling (`quoted` path) and `isValidTag`
- **Dependencies:** `tags.go` (`parseTag`, `tagOptions`), `indent.go` (`compact` for marshaler output validation), shared number validation helpers.
- **Integration role:** Produces canonical-ish, stable JSON output and field selection rules used by decode-side field lookup cache.
- **Risks:**
  - Unsupported types (`chan`, `func`, complex) panic-to-error path (`UnsupportedTypeError`).
  - Cyclic structures are not handled (infinite recursion risk).
  - Behavior is older fork lineage; may differ from modern stdlib edge-case handling.
- **Study notes:** `typeFields` + conflict resolution logic is key to understanding tag/embedding behavior across marshal and unmarshal.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/indent.go`
- **Purpose:** JSON post-processing utilities: `Compact` and `Indent`.
- **Important symbols/configuration:**
  - `compact(dst, src, escape bool)` optionally HTML-escapes (`escape=true` used by marshal validation path)
  - `Indent` preserves trailing whitespace semantics while formatting structure
- **Dependencies:** `scanner` state machine + `hex` table from `encode.go`.
- **Integration role:** Used by `MarshalIndent`; also validates/normalizes custom `Marshaler` output via `compact`.
- **Risks:** Invalid JSON truncates destination back to original length and returns scanner error; callers must handle returned errors.
- **Study notes:** `compact` is both formatter and safety gate for `Marshaler`-provided raw bytes.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/scanner.go`
- **Purpose:** Low-level JSON tokenizer/state machine shared across decode/stream/format helpers.
- **Important symbols/configuration:**
  - public helpers: `checkValid`, `nextValue`
  - `scanner` with `step` function state transitions, parse stack, `undo` one-byte rollback
  - opcodes (`scanBeginObject`, `scanEnd`, `scanError`, etc.) and parse states (`parseObjectKey`, ...)
  - `SyntaxError` with byte offset tracking
- **Dependencies:** `strconv` only; foundational for package internals.
- **Integration role:** Central parser correctness and incremental-read logic backbone.
- **Risks:** Hand-rolled FSM complexity; subtle bugs here impact all decode/indent/compact/stream behavior.
- **Study notes:** `stateEndValue`, string escape states, and numeric states are the most critical transitions to audit.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/stream.go`
- **Purpose:** Streaming API (`Decoder`, `Encoder`), tokenized parsing (`Token`), and `RawMessage`.
- **Important symbols/configuration:**
  - `Decoder.Decode`, buffered incremental `readValue`/`refill`, `SetNumberType` (`UseNumber` deprecated wrapper)
  - token FSM (`tokenState`, `tokenStack`, `Token`, `More`, `Delim`)
  - `Encoder.Encode` emits newline-delimited JSON values
  - `RawMessage` passthrough marshal/unmarshal copy semantics
- **Dependencies:** `decodeState`/`scanner`/`encodeState` internals; `io`, `bytes`.
- **Integration role:** Entry point for stream-based JOSE/JSON consumption and production with same strict parsing rules.
- **Risks:**
  - Decoder keeps sticky `dec.err`; once fatal read/scan error occurs, instance is no longer usable.
  - Token/Decode mixed usage depends on token state correctness; malformed sequencing yields syntax errors.
- **Study notes:** For stream bugs, trace `readValue` + `tokenPrepareForDecode` interactions first.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/json/tags.go`
- **Purpose:** Minimal parser for `json` struct tag name/options.
- **Important symbols/configuration:**
  - `parseTag(tag) -> (name, tagOptions)`
  - `tagOptions.Contains(optionName)` for options like `omitempty`, `string`
- **Dependencies:** `strings`.
- **Integration role:** Consumed by field discovery in `encode.go` (and thus indirectly unmarshal field mapping metadata cache).
- **Risks:** Simple comma-split logic assumes standard tag formatting; malformed tags silently degrade to defaults.
- **Study notes:** Small file but high leverage: controls behavior toggles (`omitempty`, quoted numeric/string handling).

