# Research: sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_json_raw_message.go

Source group: `group-028900-36ca498d4c21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/.codecov.yml`
- **Purpose:** Codecov upload tuning; excludes generated/auxiliary test artifacts.
- **Key config:** `ignore: "output_tests/.*"`.
- **Integration role:** Keeps coverage metrics focused on real package code.
- **Risk/study note:** If tests move outputs elsewhere, coverage noise can return.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/.gitignore`
- **Purpose:** Ignore local/dev artifacts in upstream jsoniter repo.
- **Key config:** ignores `vendor/`, `bug_test.go`, `coverage.txt`, `.idea/`.
- **Integration role:** Prevents accidental check-in of transient files.
- **Risk/study note:** Vendored copy in containerd may not use these ignore rules directly.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/.travis.yml`
- **Purpose:** Legacy CI definition for upstream package.
- **Key config/symbols:** Go versions `1.8.x` and `1.x`; runs `./test.sh`; uploads to Codecov.
- **Dependencies:** Travis CI, `go get`, codecov bash uploader.
- **Risk/study note:** Very old CI matrix; not representative of modern Go toolchain behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/Gopkg.lock`
- **Purpose:** Locked dependency snapshot for `dep`.
- **Key symbols:** pins `modern-go/concurrent@1.0.0`, `modern-go/reflect2@1.0.1` revisions.
- **Integration role:** Reproducible upstream builds in pre-modules era.
- **Risk/study note:** Legacy lock system; vendored code in containerd bypasses active dep resolution.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/Gopkg.toml`
- **Purpose:** `dep` manifest constraints.
- **Key config:** ignore fuzz/test helper packages; constrain `reflect2` to `1.0.1`.
- **Integration role:** Controls dependency solver input for upstream maintenance.
- **Risk/study note:** Historical only for vendored consumer; no direct runtime effect.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/LICENSE`
- **Purpose:** MIT license grant and disclaimer.
- **Integration role:** Legal permission for redistribution in containerd vendor tree.
- **Risk/study note:** Compliance requires preserving license text in distributions.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/README.md`
- **Purpose:** Project overview, usage, compatibility and benchmark claims.
- **Key symbols/config:** `ConfigCompatibleWithStandardLibrary` as drop-in replacement path.
- **Dependencies:** Links to docs/benchmarks, CI badges.
- **Risk/study note:** Benchmark table is workload-specific; maintainers warn to benchmark own data.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/adapter.go`
- **Purpose:** `encoding/json`-like facade (`Marshal`, `Unmarshal`, `Encoder`, `Decoder`, `Valid`).
- **Key symbols:** `RawMessage`, `Decoder.Decode/More/UseNumber/DisallowUnknownFields`, `Encoder.SetIndent/SetEscapeHTML`.
- **Dependencies:** wraps `ConfigDefault`, `Iterator`, `Stream`, `io`, `bytes`.
- **Integration role:** Main migration compatibility layer for callers expecting stdlib API shape.
- **Risks/study notes:** `MarshalIndent` prefix unsupported; decoder mutates config copies; API comments note partial parity (`Token` missing).

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any.go`
- **Purpose:** Defines dynamic `Any` abstraction and lazy JSON path traversal.
- **Key symbols:** `Any` interface, `Wrap*` constructors, `ReadAny`, `locatePath`, `directAnyCodec/anyCodec`.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`, iterator skip/capture logic.
- **Integration role:** Fast ad-hoc extraction (`Get`) without full struct decode.
- **Risks/study notes:** `anyCodec.Decode` is unimplemented (panic path if used); path wildcard uses `int32('*')` sentinel.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_array.go`
- **Purpose:** `Any` implementations for arrays (lazy-buffer and wrapped Go values).
- **Key symbols:** `arrayLazyAny`, `arrayAny`, wildcard `Get` mapping, `Size`, `ToVal`.
- **Dependencies:** iterator borrow/return pool, `reflect`, `unsafe`.
- **Integration role:** Enables deferred parse and path navigation across JSON arrays.
- **Risks/study notes:** `ToString` uses unsafe byte->string alias; lifetime tied to retained `buf`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_bool.go`
- **Purpose:** `Any` concrete bool values (`trueAny`, `falseAny`).
- **Key symbols:** numeric/string coercions, `WriteTo`, `ValueType`.
- **Integration role:** Primitive leaf nodes in `Any` tree.
- **Risks/study notes:** Includes unused `Parse()` stubs returning `nil`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_float.go`
- **Purpose:** `Any` concrete float representation.
- **Key symbols:** `floatAny`, conversion methods, `WriteFloat64`.
- **Dependencies:** `strconv`.
- **Integration role:** Non-lazy numeric wrapper used by `Wrap`.
- **Risks/study notes:** `ToString` uses scientific format (`'E'`), which may surprise callers expecting plain decimal.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_int32.go`
- **Purpose:** `Any` wrapper for `int32`.
- **Key symbols:** `int32Any` conversions and writer hook.
- **Integration role:** Typed numeric leaf for wrap/coercion pipeline.
- **Risks/study notes:** Unsigned conversions reinterpret negatives via Go casts.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_int64.go`
- **Purpose:** `Any` wrapper for `int64`.
- **Key symbols:** `int64Any` conversion methods and `WriteInt64`.
- **Integration role:** 64-bit integer leaf handling in `Any`.
- **Risks/study notes:** Same signed-to-unsigned cast caveat as `int32Any`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_invalid.go`
- **Purpose:** Error-carrying `Any` for missing/invalid path/state.
- **Key symbols:** `invalidAny`, `newInvalidAny`, `MustBeValid` panic behavior.
- **Integration role:** Non-throwing error propagation through `Any.Get(...)`.
- **Risks/study notes:** `WriteTo` is no-op; silent if caller ignores `LastError()`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_nil.go`
- **Purpose:** `Any` representation for JSON `null`.
- **Key symbols:** `nilAny`, zero-value coercions, `WriteNil`.
- **Integration role:** Null leaf semantics in lazy/dynamic traversal.
- **Risks/study notes:** `ToString` returns empty string, not literal `"null"`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_number.go`
- **Purpose:** Lazy numeric `Any` backed by raw bytes.
- **Key symbols:** `numberLazyAny`, parse-on-demand conversion methods.
- **Dependencies:** iterator pool, `io`, `unsafe`.
- **Integration role:** Defers number parsing until requested, reducing upfront cost.
- **Risks/study notes:** Conversion mutates `err` field; concurrent use on same instance unsafe.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_object.go`
- **Purpose:** `Any` for objects/maps/structs, lazy and wrapped modes.
- **Key symbols:** `objectLazyAny`, `objectAny`, `mapAny`, wildcard projection over fields.
- **Dependencies:** iterator callbacks, `reflect`, `unsafe`.
- **Integration role:** Core object path access (`Get`, `Keys`, `Size`) across dynamic and typed data.
- **Risks/study notes:** `objectAny.Get` uses `FieldByName` (Go field name, not JSON tag), which can diverge from encoded names.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_str.go`
- **Purpose:** `Any` string with fuzzy numeric/bool coercions.
- **Key symbols:** permissive parsing in `ToInt64/ToUint64/ToFloat64`, whitespace truthiness logic.
- **Integration role:** Supports “fuzzy mode” conversions reflected in docs table.
- **Risks/study notes:** Partial-number parsing (`"123abc" -> 123`) can hide input quality issues.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_uint32.go`
- **Purpose:** `Any` wrapper for `uint32`.
- **Key symbols:** `uint32Any`, numeric conversions, writer integration.
- **Integration role:** Unsigned numeric leaf in dynamic API.
- **Risks/study notes:** `ToString` uses `FormatInt` over casted value; functionally fine for uint32 range.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/any_uint64.go`
- **Purpose:** `Any` wrapper for `uint64`.
- **Key symbols:** `uint64Any` conversions, `WriteUint64`.
- **Integration role:** Unsigned 64-bit leaf support.
- **Risks/study notes:** Downcasts in `ToInt*` may truncate for large values.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/build.sh`
- **Purpose:** Legacy script to run `dep ensure -update` in GOPATH-style workspace.
- **Key config:** hardcoded `/tmp/build-golang`, symlink repo into `src/github.com/json-iterator/go`.
- **Dependencies:** bash, `go`, `dep`.
- **Integration role:** Upstream maintenance utility, not runtime path.
- **Risks/study notes:** Mutates global temp GOPATH; brittle outside old Go workflows.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/config.go`
- **Purpose:** Configuration model and frozen runtime API implementation.
- **Key symbols:** `Config`, `API`, presets (`ConfigDefault`, `ConfigCompatibleWithStandardLibrary`, `ConfigFastest`), `Froze()`, cache reuse.
- **Dependencies:** `modern-go/concurrent`, `reflect2`, `sync.Pool`, std `encoding/json`.
- **Integration role:** Central policy engine wiring decoder/encoder extensions, pools, and behavior toggles.
- **Risks/study notes:** `MarshalIndent` panics on non-space indent/prefix usage; global frozen-config caching can retain extension combinations longer than expected.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md`
- **Purpose:** Documents non-strict coercion semantics across JSON types.
- **Key content:** conversion matrix (number/string/bool/object/array to bool/int/uint/float/string).
- **Integration role:** Explains behavior of `Any.To*` and fuzzy decoders.
- **Risks/study notes:** Behavior is intentionally non-JSON-strict; useful for compatibility but dangerous for validation-heavy paths.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter.go`
- **Purpose:** Core `Iterator` type and tokenization primitives.
- **Key symbols:** `ValueType`, `Iterator` state (`head/tail/depth/Error`), `nextToken`, `Read`, `ReportError`, depth guard `maxDepth`.
- **Dependencies:** `io`, `encoding/json`, internal skip/read helpers.
- **Integration role:** Foundation for all decode, skip, and lazy capture flows.
- **Risks/study notes:** Error is stateful not return-based; callers must check `iter.Error`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_array.go`
- **Purpose:** Array parsing helpers and callback-based traversal.
- **Key symbols:** `ReadArray`, `ReadArrayCB`.
- **Integration role:** Used by generic decode and `Any` traversal.
- **Risks/study notes:** Callback early return stops traversal without consuming tail; caller must account for remaining input.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_float.go`
- **Purpose:** Float/number parsing fast paths plus fallback validation.
- **Key symbols:** `ReadFloat32/64`, `readNumberAsString`, `ReadBigFloat/ReadBigInt`, `validateFloat`.
- **Dependencies:** `strconv`, `math/big`, `encoding/json`, `unsafe`.
- **Integration role:** Performance-critical numeric decode backend.
- **Risks/study notes:** Validation differs from permissive `strconv` behavior by rejecting forms like `1.`; impacts compatibility expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_int.go`
- **Purpose:** Integer parsing with overflow checks and optimized digit loops.
- **Key symbols:** `ReadInt*/ReadUint*`, `readUint32/readUint64`, `assertInteger`.
- **Dependencies:** `math`, `strconv`.
- **Integration role:** Native numeric decoder path for primitives/map keys.
- **Risks/study notes:** Error message for invalid char uses converted sentinel byte, potentially confusing diagnostics.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_object.go`
- **Purpose:** Object/map field iteration and hashed field-name handling.
- **Key symbols:** `ReadObject`, `ReadObjectCB`, `ReadMapCB`, `readFieldHash`, `calcHash`.
- **Dependencies:** `strings` (case-insensitive hash option), iterator string helpers.
- **Integration role:** Drives struct decoders and map decode loops.
- **Risks/study notes:** Hash-based fast path assumes low collision risk; collisions fallback only at decoder construction checks.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_skip.go`
- **Purpose:** Generic skip/capture utilities and primitive readers (`ReadNil`, `ReadBool`).
- **Key symbols:** `Skip`, `SkipAndReturnBytes`, capture state machine.
- **Integration role:** Essential for lazy `Any`, raw message decode, and unknown-field skipping.
- **Risks/study notes:** Capture mode panics on misuse (`already in capture mode`).

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_skip_sloppy.go`
- **Purpose:** Build-tagged fast, less-validating skip implementation (`jsoniter_sloppy`).
- **Key symbols:** sloppy `skipNumber/skipArray/skipObject/skipString`.
- **Integration role:** Optional performance mode for trusted inputs.
- **Risks/study notes:** Reduced validation can accept malformed JSON paths that strict mode would reject.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_skip_strict.go`
- **Purpose:** Default strict skip implementation (`!jsoniter_sloppy`).
- **Key symbols:** `trySkipNumber`, `trySkipString`, strict array/object skip via callbacks.
- **Dependencies:** `io`, `fmt`.
- **Integration role:** Correctness-first fallback path used in normal builds.
- **Risks/study notes:** Falls back to full parse when uncertain; safer but slower.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/iter_str.go`
- **Purpose:** JSON string decode, escape handling, and rune append logic.
- **Key symbols:** `ReadString`, `readStringSlowPath`, `readEscapedChar`, `ReadStringAsSlice`, `appendRune`.
- **Dependencies:** `unicode/utf16`, internal hex parsing.
- **Integration role:** Core string reader used across object keys, values, and map keys.
- **Risks/study notes:** `ReadStringAsSlice` returns buffer-backed bytes that become invalid after iterator reuse.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/jsoniter.go`
- **Purpose:** Package-level docs and compatibility statement.
- **Integration role:** Declares intended parity with `encoding/json` plus iterator API.
- **Risk/study note:** Doc claims broad compatibility; exact edge-case parity depends on config/modes.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/pool.go`
- **Purpose:** Iterator/stream pooling interfaces and `frozenConfig` implementations.
- **Key symbols:** `BorrowIterator/ReturnIterator`, `BorrowStream/ReturnStream`.
- **Dependencies:** `sync.Pool` state from `config.go`.
- **Integration role:** Allocation reduction for high-throughput marshal/unmarshal.
- **Risks/study notes:** Reused objects require strict non-retention of transient buffers/attachments.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect.go`
- **Purpose:** Reflection-driven encoder/decoder resolution and caching.
- **Key symbols:** `ValDecoder/ValEncoder`, `ReadVal`, `WriteVal`, `DecoderOf/EncoderOf`, placeholders.
- **Dependencies:** `reflect2`, `unsafe`, extension hooks.
- **Integration role:** Central dispatch layer from user types to specialized codecs.
- **Risks/study notes:** Many paths rely on pointer-kind assumptions; misuse produces runtime errors not compile-time guarantees.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_array.go`
- **Purpose:** Array type codecs.
- **Key symbols:** `arrayDecoder`, `arrayEncoder`, `emptyArrayEncoder`.
- **Dependencies:** `reflect2`, `unsafe`, `io`.
- **Integration role:** Fixed-length array handling with overflow element skipping on decode.
- **Risks/study notes:** Extra JSON array elements are skipped silently when target array is shorter.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_dynamic.go`
- **Purpose:** Interface and dynamic encode/decode behavior.
- **Key symbols:** `dynamicEncoder`, `efaceDecoder`, `ifaceDecoder`.
- **Dependencies:** `reflect2`, `reflect`.
- **Integration role:** Supports `interface{}` and non-empty interface targets.
- **Risks/study notes:** Decoding into nil non-empty interface fails by design (“can not unmarshal into nil”).

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_extension.go`
- **Purpose:** Extension SPI and global/field/type registration plumbing.
- **Key symbols:** `Extension`, `DummyExtension`, `RegisterType*`, `describeStruct`, `processTags`, global registries.
- **Dependencies:** `reflect2`, `reflect`, `sort`, `unicode`, `unsafe`.
- **Integration role:** Customization surface for codecs, map keys, and struct field naming.
- **Risks/study notes:** Uses package-level mutable globals (`typeDecoders`, `extensions`), which can create cross-package side effects.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_json_number.go`
- **Purpose:** Codec support for `encoding/json.Number` and jsoniter `Number`.
- **Key symbols:** `CastJsonNumber`, `jsonNumberCodec`, `jsoniterNumberCodec`.
- **Integration role:** Preserves number-as-string semantics where requested.
- **Risks/study notes:** Empty number encodes as `0`; may not match caller intent for “unset”.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_json_raw_message.go`
- **Purpose:** Codec support for `json.RawMessage` and `jsoniter.RawMessage`.
- **Key symbols:** raw message codecs using `SkipAndReturnBytes`.
- **Integration role:** Enables raw JSON passthrough fields without full decode.
- **Risks/study notes:** Encoding writes raw bytes directly; malformed raw payload can emit invalid JSON unless validation extension is enabled.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_map.go`
- **Purpose:** Map encoding/decoding and map-key codec strategies.
- **Key symbols:** `mapDecoder`, `mapEncoder`, `sortKeysMapEncoder`, numeric/dynamic key codecs.
- **Dependencies:** `reflect2`, `sort`, `io`, extension hooks.
- **Integration role:** Handles object<->map conversion, optional deterministic key ordering.
- **Risks/study notes:** Sorted-key encoding allocates intermediary key/value buffers and decodes keys back to strings for sorting.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_marshaler.go`
- **Purpose:** Integrates `json.Marshaler`, `json.Unmarshaler`, and text marshaler interfaces.
- **Key symbols:** `marshalerEncoder`, `textMarshalerEncoder`, `unmarshalerDecoder`, reference wrappers.
- **Dependencies:** `encoding`, `encoding/json`, `reflect2`.
- **Integration role:** Honors user-defined serialization contracts in type system.
- **Risks/study notes:** MarshalJSON output is trusted (except newline trim); invalid custom output can propagate.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_native.go`
- **Purpose:** Native primitive codecs and base64 handling for `[]byte`.
- **Key symbols:** `createEncoder/DecoderOfNative`, scalar codecs, `base64Codec`, `ptrSize`.
- **Dependencies:** `reflect`, `reflect2`, `encoding/base64`, `strconv`, `unsafe`.
- **Integration role:** Fast path for built-in types, avoiding heavier reflect operations.
- **Risks/study notes:** `[]byte` accepts both base64 string and numeric array input, which can blur schema expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_optional.go`
- **Purpose:** Pointer/optional/reference codec wrappers.
- **Key symbols:** `OptionalDecoder/Encoder`, `dereference*`, `reference*`.
- **Dependencies:** `reflect2`, `unsafe`.
- **Integration role:** Controls nil handling and allocation-on-demand for pointer fields.
- **Risks/study notes:** Implicit allocation on decode may mask missing/null distinctions if callers expect strict nil preservation.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_slice.go`
- **Purpose:** Slice codecs with grow-on-decode behavior.
- **Key symbols:** `sliceDecoder`, `sliceEncoder`.
- **Dependencies:** `reflect2`, `unsafe`, `io`.
- **Integration role:** Dynamic array handling in struct/map decoding.
- **Risks/study notes:** Decoder grows target slice progressively; large/untrusted arrays can pressure memory.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_struct_decoder.go`
- **Purpose:** Struct decode generation and fast-path decoders by field count/hash.
- **Key symbols:** `decoderOfStruct`, `generalStructDecoder`, `oneField...tenFields...`, `stringMode*Decoder`.
- **Dependencies:** `reflect2`, `unsafe`, `strings`, `io`.
- **Integration role:** Critical performance path for object->struct unmarshalling.
- **Risks/study notes:** Very large generated switch-style code increases maintenance complexity; unknown-field behavior depends on config.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/reflect_struct_encoder.go`
- **Purpose:** Struct encoding with conflict resolution, `omitempty`, and string-tag modes.
- **Key symbols:** `encoderOfStruct`, `resolveConflictBinding`, `structFieldEncoder`, `stringMode*Encoder`.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`, `io`.
- **Integration role:** Main struct->JSON object serialization logic.
- **Risks/study notes:** Conflict resolution across embedded/tagged fields is nuanced; ambiguous embeddings may drop fields.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/stream.go`
- **Purpose:** Core buffered JSON writer abstraction.
- **Key symbols:** `Stream`, `WriteObjectStart/End`, `WriteArrayStart/End`, `Flush`, indentation tracking.
- **Dependencies:** `io`.
- **Integration role:** Output backend for all encoders and adapter `Encoder`.
- **Risks/study notes:** `Write` flush semantics differ when `out` set (partial buffer write handling); callers rely on stored `Error`.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/stream_float.go`
- **Purpose:** Float formatting and lossy fast formatting helpers.
- **Key symbols:** `WriteFloat32/64`, `WriteFloat32Lossy/WriteFloat64Lossy`, `pow10`.
- **Dependencies:** `math`, `strconv`, `fmt`.
- **Integration role:** Numeric output path; lossy mode tied to `ConfigFastest`.
- **Risks/study notes:** Lossy writers intentionally reduce precision; unsuitable for exact numeric domains.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/stream_int.go`
- **Purpose:** High-performance integer serialization via precomputed digit triplets.
- **Key symbols:** `digits` table and `WriteInt*/WriteUint*` family.
- **Integration role:** Fast primitive integer output with minimal allocations.
- **Risks/study notes:** Complexity is performance-driven and less readable; correctness depends on careful chunk math.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/stream_str.go`
- **Purpose:** String escaping routines (normal and HTML-safe).
- **Key symbols:** `safeSet`, `htmlSafeSet`, `WriteString`, `WriteStringWithHTMLEscaped`.
- **Dependencies:** `unicode/utf8`.
- **Integration role:** Security/correctness-critical escaping layer for string emission.
- **Risks/study notes:** Different escape mode toggled by config; HTML-unsafe mode may be risky for embedding JSON in HTML contexts.

### `sources/virtualization-containers/containerd/vendor/github.com/json-iterator/go/test.sh`
- **Purpose:** Coverage-oriented test runner for all non-vendor packages.
- **Key config:** loops `go list ./... | grep -v vendor`, merges `profile.out` into `coverage.txt`.
- **Integration role:** CI helper invoked by `.travis.yml`.
- **Risks/study notes:** Serial per-package runs can be slow; assumes Go workspace/test tooling conventions from older setup.

