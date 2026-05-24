# Research: sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/omitzero_pre_go124.go

Source group: `group-028860-063465410e4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/encode.go`
- **Purpose:** Core CBOR encoding engine: public `Marshal`/`Encoder` entry points, encoding option model, type dispatch, scalar/container encoders, map/struct ordering, and marshaler integration.
- **Important symbols/config:**
  - `EncOptions` + presets: `CanonicalEncOptions`, `CTAP2EncOptions`, `CoreDetEncOptions`, `PreferredUnsortedEncOptions`.
  - Mode enums: `SortMode`, `TimeMode`, `NaNConvertMode`, `InfConvertMode`, `BigIntConvertMode`, `NilContainersMode`, `OmitEmptyMode`, `FieldNameMode`, etc.
  - Runtime mode object: `encMode` (`EncMode`, `UserBufferEncMode`) with validated immutable settings.
  - Encoding dispatch: `getEncodeFuncInternal`, wrappers for `Marshaler`, `encoding.BinaryMarshaler`, `encoding.TextMarshaler`, optional JSON transcoding.
- **Dependencies:** heavy `reflect` use; `bytes` + `sync.Pool` for buffer reuse; `github.com/x448/float16` for shortest-float logic; cross-calls into decoder validation (`decoder.wellformed`) for Marshaler/Transcoder outputs.
- **Integration role:** Main serialization path used by higher-level containerd/vendor consumers; tag handling bridges with `tag.go`; struct-field behavior relies on metadata from `structfields.go`; map key encoding path delegates to `encode_map.go`.
- **Risks/edge cases:**
  - Many mode interactions (tags/time/float/omitempty/omitzero) can produce subtle behavior shifts.
  - `SortFastShuffle` intentionally non-cryptographic and non-deterministic.
  - JSON transcoding path depends on external `Transcoder` correctness; library validates single well-formed item but semantics are still caller-defined.
  - `MarshalToBuffer` may leave partially written output on error by design.
- **Study notes:** Focus first on `encMode()` validation, then `getEncodeFuncInternal` dispatch graph, then container encoders (`encodeStruct`, `mapEncodeFunc.encode`) and float/time/tag special cases.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/encode_map.go`
- **Purpose:** Specialized map key/value iteration and encoding helpers used by map encoding in `encode.go`.
- **Important symbols/config:**
  - `mapKeyValueEncodeFunc` stores key/value encoder funcs plus pooled iterator `reflect.Value`s.
  - `encodeKeyValues` supports two modes: direct emission and keyed-offset capture (`kvs`) for later sort/reorder.
  - `getEncodeMapFunc` wires key/value encoders and returns `mapEncodeFunc.encode`.
- **Dependencies:** `reflect.MapRange`, `sync.Pool`, key/value `encodeFunc`s resolved from core dispatch.
- **Integration role:** Feeds map entry bytes and metadata to sort/rearrangement logic in `encode.go` (`SortLengthFirst` / `SortBytewiseLexical`).
- **Risks/edge cases:** Reflection-heavy path can be hot for large maps; correctness depends on key/value encode funcs being stable for deterministic modes.
- **Study notes:** Read together with `mapEncodeFunc.encode` in `encode.go` to understand how `kvs` offsets enable in-place sorted output.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/omitzero_go124.go`
- **Purpose:** Build-tag switch for Go 1.24+ behavior compatibility.
- **Important symbols/config:** `jsonStdlibSupportsOmitzero = true` under `//go:build go1.24`.
- **Dependencies:** Used by struct tag parsing in `structfields.go` when `cbor` tag is absent and `json` tag is used.
- **Integration role:** Keeps `omitzero` semantics aligned with stdlib `encoding/json` behavior on newer Go.
- **Risks/edge cases:** Version-dependent behavior differences across build environments.
- **Study notes:** Compare with `omitzero_pre_go124.go` and where `omitzero` is parsed.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/omitzero_pre_go124.go`
- **Purpose:** Pre-Go-1.24 counterpart for `omitzero` compatibility toggle.
- **Important symbols/config:** `jsonStdlibSupportsOmitzero = false` under `//go:build !go1.24`.
- **Dependencies:** Same call sites as above (`structfields.go`).
- **Integration role:** Prevents enabling `json`-tag `omitzero` semantics where stdlib did not support it.
- **Risks/edge cases:** Cross-version test expectations can diverge if CI/runtime Go versions differ.
- **Study notes:** Treat as compile-time policy flag, not runtime config.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/simplevalue.go`
- **Purpose:** Implements CBOR simple values (major type 7 non-float subset) via `SimpleValue`.
- **Important symbols/config:**
  - `type SimpleValue uint8`
  - `MarshalCBOR` enforces RFC 8949 canonical/simple-value well-formedness constraints.
  - `UnmarshalCBOR` (deprecated path retained for compatibility) validates and decodes simple values.
- **Dependencies:** Uses decoder validation (`wellformed`, `getHead`) and shared CBOR constants.
- **Integration role:** `encode.go` treats `SimpleValue` as a special type and delegates via marshaler path.
- **Risks/edge cases:** Invalid encoding attempt for reserved disallowed one-byte/two-byte simple-value forms returns `UnsupportedValueError`.
- **Study notes:** Useful reference for how the library enforces RFC-level representational constraints even for compatibility APIs.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/stream.go`
- **Purpose:** Streaming API: `Decoder` for incremental read/decode and `Encoder` for streaming writes, including indefinite-length construction helpers.
- **Important symbols/config:**
  - `Decoder.Decode`, `Skip`, `Buffered`, `NumBytesRead`.
  - Internal `readNext` + `read` loops validate exactly one next item before decode/skip.
  - `Encoder.Encode` and indefinite APIs: `StartIndefinite*`, `EndIndefinite`.
  - `RawMessage` passthrough type (`MarshalCBOR`, `UnmarshalCBOR`).
- **Dependencies:** `io.Reader`/`io.Writer`, internal `decoder.wellformed`, core `encode` path.
- **Integration role:** Primary path for sequential CBOR message streams; bridges strict validation with partial-buffer IO.
- **Risks/edge cases:**
  - Incomplete terminal items map to `io.ErrUnexpectedEOF`.
  - Indefinite-length state machine (`indefTypes`) requires balanced `Start...`/`EndIndefinite`.
  - Chunk-type enforcement for indefinite text/byte strings is runtime-checked.
- **Study notes:** Trace `readNext` carefully; it is central to stream framing guarantees and error semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/structfields.go`
- **Purpose:** Reflective struct field discovery, tag parsing, visibility/conflict resolution, and embedded-field traversal support.
- **Important symbols/config:**
  - `field` metadata struct (`name`, `idx`, `omitEmpty`, `omitZero`, `keyAsInt`, encoder hooks, cached encoded names).
  - `getFields` + sorters: resolves JSON-like field promotion/shadowing with depth/tag precedence.
  - Tag parsing supports `cbor` first, fallback `json`; options include `omitempty`, `omitzero`, `keyasint`.
  - `getFieldValue` handles embedded pointer-to-struct traversal with nil hooks.
- **Dependencies:** `reflect`, `sort`, `strings`, plus build-tag flag `jsonStdlibSupportsOmitzero`.
- **Integration role:** Supplies field layouts consumed by struct encoding/decoding logic and omit rules.
- **Risks/edge cases:** Embedded-field ambiguity/shadowing is complex; behavior intentionally mirrors JSON-style rules and can surprise users expecting plain Go field lookup.
- **Study notes:** Start from `appendFields` then `getFields` conflict pruning; this explains most struct-key emission behavior in `encode.go`.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/tag.go`
- **Purpose:** CBOR tag model and registration system for typed tag encoding/decoding.
- **Important symbols/config:**
  - Data types: `Tag` (decoded content as `any`), `RawTag` (raw enclosed CBOR bytes).
  - Modes: `DecTagMode`, `EncTagMode`, `TagOptions`.
  - Registry API: `TagSet` (`Add`, `Remove`) with concurrency-safe `syncTagSet`.
  - Validation in `newTagItem`: forbids built-in/special tags/types and enforces named non-interface content types.
- **Dependencies:** `reflect`, `sync`, shared encode/decode primitives.
- **Integration role:** Used by `EncOptions.*WithTags` and decode-side tag checks to map types↔tag numbers.
- **Risks/edge cases:**
  - Duplicate type/tag registration errors.
  - Built-in tags (time, bignum, self-described CBOR) intentionally blocked from user registration.
  - `RawTag` and `Tag` behavior differs from normal typed decode; misuse can bypass higher-level schema expectations.
- **Study notes:** Review `newTagItem` restrictions first; they define the supported extension boundary for tagging.

### `sources/virtualization-containers/containerd/vendor/github.com/fxamacker/cbor/v2/valid.go`
- **Purpose:** Core well-formedness and structural validation logic for CBOR input.
- **Important symbols/config:**
  - Error taxonomy: `SyntaxError`, `SemanticError`, `IndefiniteLengthError`, `TagsMdError`, max-depth/size errors, `ExtraneousDataError`.
  - `decoder.wellformed` and recursive `wellformedInternal`.
  - Head parsing: `wellformedHead`, `wellformedHeadWithIndefiniteLengthFlag`.
  - Indefinite helpers: `wellformedIndefiniteString`, `wellformedIndefiniteArrayOrMap`.
  - Float acceptance policy: `acceptableFloat` tied to decode mode (`nanDec`, `infDec`).
- **Dependencies:** `encoding/binary`, `io`, `math`, float16 library; decode-mode constraints from elsewhere.
- **Integration role:** Called before/alongside decode operations and to validate custom-marshaled/transcoded outputs in encode paths.
- **Risks/edge cases:**
  - Deeply nested or huge declared lengths trigger explicit guard errors.
  - Integer conversion overflow checks rely on `int(val)` negativity detection.
  - Tag recursion is iteratively scanned to reduce recursion pressure but still bounded by max depth.
- **Study notes:** This file is the enforcement layer for security and robustness; map each decode/encode entry point to whether it uses `wellformed(..., allowExtraData)` and with what flags (`checkBuiltinTags`).

