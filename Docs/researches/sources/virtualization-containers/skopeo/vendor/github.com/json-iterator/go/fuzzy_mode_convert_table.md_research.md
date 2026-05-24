# Research: sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md

Source group: `group-037320-0b1d23cf8124`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/.codecov.yml`
- **Purpose/role:** CI coverage reporting config for the vendored `json-iterator/go` project.
- **Important config:** `ignore: "output_tests/.*"` excludes generated/output test artifacts from coverage.
- **Dependencies/integration:** Consumed by Codecov in upstream CI; no runtime effect in Skopeo.
- **Risks/study notes:** Minimal risk; coverage metrics can be skewed if ignore patterns get stale.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/.gitignore`
- **Purpose/role:** Repo hygiene for upstream development.
- **Important config:** Ignores `/vendor`, `/bug_test.go`, `/coverage.txt`, `/.idea`.
- **Dependencies/integration:** Git tooling only; no runtime behavior.
- **Risks/study notes:** Indicates local test/IDE artifacts expected; vendored copy may omit these files intentionally.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/.travis.yml`
- **Purpose/role:** Legacy upstream CI pipeline definition.
- **Important config/symbols:** Go versions `1.8.x`, `1.x`; runs `./test.sh`; uploads coverage via Codecov bash uploader.
- **Dependencies:** Travis CI, `go get`, Codecov script.
- **Risks/study notes:** Old CI stack and Go versions suggest this vendored snapshot is historically anchored.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/Gopkg.lock`
- **Purpose/role:** Pinned dependency lock for `dep`.
- **Important config:** Pins `github.com/modern-go/concurrent@1.0.0` and `github.com/modern-go/reflect2@1.0.1` plus exact revisions.
- **Dependencies/integration:** Build-time reproducibility for upstream; vendored code already includes resolved dependency code path expectations.
- **Risks/study notes:** `dep` ecosystem is deprecated; pinned versions may miss later fixes.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/Gopkg.toml`
- **Purpose/role:** `dep` manifest for dependency resolution constraints.
- **Important config:** Ignores test-only libs (`go-spew`, `gofuzz`, `testify`); constrains `reflect2` to `1.0.1`.
- **Dependencies/integration:** Influences lock generation, not runtime.
- **Risks/study notes:** Useful for provenance of upstream snapshot and compatibility assumptions.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/LICENSE`
- **Purpose/role:** Legal terms for vendored library.
- **Important symbols/config:** MIT license, warranty disclaimer.
- **Dependencies/integration:** Governs redistribution/use in Skopeo tree.
- **Risks/study notes:** Low legal friction; keep notice intact in redistributions.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/README.md`
- **Purpose/role:** Upstream positioning and migration guidance from `encoding/json`.
- **Important symbols:** `ConfigCompatibleWithStandardLibrary`, benchmark claims, quick usage snippets.
- **Dependencies/integration:** Documentation-only but explains intended drop-in API surface used by integrators.
- **Risks/study notes:** Performance claims workload-sensitive; compatibility depends on config and edge cases.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/adapter.go`
- **Purpose/role:** Compatibility adapters mirroring standard `encoding/json` API and stream types.
- **Important symbols:** Top-level `Marshal/Unmarshal/Get/Valid`; `Decoder`/`Encoder` wrappers; `UseNumber`, `DisallowUnknownFields`.
- **Dependencies:** Internal `ConfigDefault`, `Iterator`, `Stream`; stdlib `io`, `bytes`.
- **Integration role:** Entry point for drop-in use in callers expecting stdlib-like surface.
- **Risks/study notes:** `MarshalIndent` prefix unsupported (panic path in config); behavior parity mostly close, not strict identity.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any.go`
- **Purpose/role:** Core dynamic JSON node abstraction (`Any`) with lazy parsing and path navigation.
- **Important symbols:** `Any` interface; `Wrap*` constructors; `Iterator.ReadAny`; `locatePath`; `directAnyCodec`/`anyCodec`.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`, iterator capture/skip logic.
- **Integration role:** Fast selective traversal (`Get(path...)`) without full unmarshal.
- **Risks/study notes:** Heavy `unsafe` + reflection paths; `anyCodec.Decode` not implemented (panic if used unexpectedly).

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_array.go`
- **Purpose/role:** `Any` implementations for arrays (lazy JSON-buffer-backed and eager reflect-backed).
- **Important symbols:** `arrayLazyAny`, `arrayAny`, wildcard `int32('*')` path mapping, `Size`, `GetInterface`.
- **Dependencies:** Iterator callbacks, `reflect`, `unsafe`.
- **Integration role:** Enables cheap deferred parsing or wrapped Go-slice traversal via same `Any` API.
- **Risks/study notes:** `ToString` uses zero-copy `[]byte`→`string`; wildcard sentinel via `int32('*')` is non-obvious API contract.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_bool.go`
- **Purpose/role:** Boolean concrete `Any` types.
- **Important symbols:** `trueAny`, `falseAny`, numeric/string conversions, `WriteTo`, `ValueType`.
- **Dependencies:** Stream primitives.
- **Integration role:** Leaf node representation for fast scalar conversion.
- **Risks/study notes:** Conversion semantics are permissive by design (bool→number/string mapping).

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_float.go`
- **Purpose/role:** Float-backed `Any` scalar.
- **Important symbols:** `floatAny`, conversion methods, `ToString` scientific-format output.
- **Dependencies:** `strconv`, stream float writer.
- **Integration role:** Numeric scalar handling in wrapped Go values.
- **Risks/study notes:** Formatting (`'E'`) may differ from caller expectations for textual round-trips.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_int32.go`
- **Purpose/role:** `int32` scalar `Any`.
- **Important symbols:** `int32Any`, standard numeric casts, `WriteInt32`.
- **Dependencies:** `strconv`, stream.
- **Integration role:** Efficient typed integer leaf for wrapped objects.
- **Risks/study notes:** Unsigned casts of negatives follow Go conversion semantics (wrap), not clamped behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_int64.go`
- **Purpose/role:** `int64` scalar `Any`.
- **Important symbols:** `int64Any`, conversions, `WriteInt64`.
- **Dependencies/integration:** Same pattern as `any_int32.go`, larger width.
- **Risks/study notes:** Same cast semantics caveat on unsigned conversions.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_invalid.go`
- **Purpose/role:** Error-carrying sentinel `Any` for missing/invalid path results.
- **Important symbols:** `invalidAny`, `newInvalidAny`, `MustBeValid` panic behavior.
- **Dependencies:** `fmt`, stream no-op write.
- **Integration role:** Allows chained navigation while deferring error handling.
- **Risks/study notes:** Silent zero-value conversions can hide failures unless `LastError`/`MustBeValid` checked.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_nil.go`
- **Purpose/role:** Null `Any` representation.
- **Important symbols:** `nilAny`, zero conversions, `WriteNil`, `ValueType=NilValue`.
- **Dependencies:** Stream.
- **Integration role:** Consistent null semantics across lazy/eager node trees.
- **Risks/study notes:** `ToString` empty string can blur null vs empty-string when loosely consumed.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_number.go`
- **Purpose/role:** Lazy numeric `Any` backed by raw number bytes.
- **Important symbols:** `numberLazyAny`, parse-on-demand conversion methods, error capture in `any.err`.
- **Dependencies:** Borrowed iterators from `frozenConfig`, `unsafe`.
- **Integration role:** Avoids upfront numeric parsing cost for unused fields.
- **Risks/study notes:** Shared mutable `err` field updates on conversion; not safe for concurrent use of same instance.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_object.go`
- **Purpose/role:** Object `Any` implementations for lazy JSON object and wrapped struct/map.
- **Important symbols:** `objectLazyAny`, `objectAny`, `mapAny`, `Get`, wildcard map/struct projection, `Keys`.
- **Dependencies:** Iterator map/object callbacks, `reflect`, `unsafe`.
- **Integration role:** Unified object traversal across parsed bytes and live Go values.
- **Risks/study notes:** `mapAny.Get` relies on `reflect.ValueOf(firstPath)` exact key type matching; mismatches return invalid silently.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_str.go`
- **Purpose/role:** String scalar `Any` with fuzzy numeric/bool conversion behavior.
- **Important symbols:** `stringAny.ToInt64/ToUint64/ToFloat64` partial-prefix parsing logic.
- **Dependencies:** `strconv`, `fmt`.
- **Integration role:** Implements permissive “fuzzy” conversion mode semantics for dynamic access.
- **Risks/study notes:** Accepts numeric prefixes like `"123abc"`; convenient but can mask malformed input.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_uint32.go`
- **Purpose/role:** `uint32` scalar `Any`.
- **Important symbols:** `uint32Any`, conversions, `WriteUint32`.
- **Dependencies/integration:** Mirror of other numeric `Any` leaf types.
- **Risks/study notes:** Narrowing conversions may truncate for `ToInt32` on large values.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/any_uint64.go`
- **Purpose/role:** `uint64` scalar `Any`.
- **Important symbols:** `uint64Any`, conversions, `WriteUint64`.
- **Dependencies/integration:** Numeric leaf codec for large unsigned values.
- **Risks/study notes:** `ToInt64` may overflow on very large values per Go conversion rules.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/build.sh`
- **Purpose/role:** Upstream dependency refresh helper for GOPATH/dep workflow.
- **Important config:** Creates `/tmp/build-golang` GOPATH mirror, installs `dep`, runs `dep ensure -update`.
- **Dependencies:** Bash, Go toolchain, `dep`.
- **Integration role:** Maintenance script, not runtime.
- **Risks/study notes:** Assumes old GOPATH layout; unsuitable for modern module-native workflows without adaptation.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/config.go`
- **Purpose/role:** Central configuration, API contract, and frozen runtime state.
- **Important symbols:** `Config`, `API`, presets (`ConfigDefault`, `ConfigCompatibleWithStandardLibrary`, `ConfigFastest`), `Froze`, extension hooks, pools.
- **Dependencies:** `modern-go/concurrent`, `reflect2`, `encoding/json`, `sync`, `unsafe`.
- **Integration role:** Governs all encoding/decoding semantics, cache behavior, and extension composition.
- **Risks/study notes:** Some API choices panic (`MarshalIndent` prefix/non-space indent); global cache/extension interactions are subtle.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md`
- **Purpose/role:** Documents permissive cross-type conversion matrix used by fuzzy logic.
- **Important content:** Explicit examples for number/string/bool/object/array conversions to primitive targets.
- **Dependencies/integration:** Conceptual reference for `Any` conversion behavior.
- **Risks/study notes:** Non-strict conversions improve resilience but can hide data quality issues.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter.go`
- **Purpose/role:** Core pull-parser iterator state machine and shared parsing utilities.
- **Important symbols:** `Iterator` struct, `ValueType`, `nextToken`, `ReportError`, `Read`, depth guards (`maxDepth`).
- **Dependencies:** `io`, `fmt`, `encoding/json` for `UseNumber`.
- **Integration role:** Foundation for all decode/skip/get-any pathways.
- **Risks/study notes:** Mutable iterator state is performance-oriented and not concurrency-safe per instance.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_array.go`
- **Purpose/role:** Array traversal helpers.
- **Important symbols:** `ReadArray`, `ReadArrayCB` with depth management and null handling.
- **Dependencies:** Iterator tokenization/depth methods.
- **Integration role:** Used by generic decode and lazy-path lookup routines.
- **Risks/study notes:** Callback early-return paths must still maintain valid iterator position.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_float.go`
- **Purpose/role:** Float and big-number parsing with fast path + slow validation path.
- **Important symbols:** `ReadFloat32/64`, `ReadBigFloat`, `ReadBigInt`, `readNumberAsString`, `validateFloat`.
- **Dependencies:** `strconv`, `math/big`, `strings`, `unsafe`.
- **Integration role:** Numeric decode backbone and `UseNumber` support path.
- **Risks/study notes:** Complex fast/slow path split is performance-critical and error-prone for edge-case number forms.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_int.go`
- **Purpose/role:** Integer parsing with overflow checks and optimized digit loops.
- **Important symbols:** `ReadInt*`/`ReadUint*`, `readUint32`, `readUint64`, `assertInteger`.
- **Dependencies:** `math`, `strconv`, shared digit tables/constants.
- **Integration role:** Native numeric decoders and map key numeric parsing.
- **Risks/study notes:** Tight manual arithmetic paths are hard to audit; correctness depends on boundary constants.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_object.go`
- **Purpose/role:** Object field iteration/parsing and hash-based field matching support.
- **Important symbols:** `ReadObject`, `ReadObjectCB`, `ReadMapCB`, `readFieldHash`, `calcHash`.
- **Dependencies:** `strings`, `fmt`.
- **Integration role:** Enables fast struct decoding via hashed field dispatch.
- **Risks/study notes:** Hash-based dispatch can fall back to general decoder on collisions; case-sensitivity toggles behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_skip.go`
- **Purpose/role:** Generic skip primitives and capture helpers.
- **Important symbols:** `Skip`, `SkipAndReturnBytes`, capture state (`startCapture`, `stopCapture`), `ReadBool`, `ReadNil`.
- **Dependencies:** token parser + strict/sloppy specialized skip implementations.
- **Integration role:** Critical for unknown fields, raw message extraction, lazy-any buffering.
- **Risks/study notes:** Capture mode panics if misused (`already in capture mode` / `not in capture mode`).

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_skip_sloppy.go`
- **Purpose/role:** Build-tagged fast, less-validating skip implementation (`jsoniter_sloppy`).
- **Important symbols:** custom `skipNumber/Array/Object/String`, `findStringEnd`.
- **Dependencies:** iterator core + build tags.
- **Integration role:** Optional performance mode.
- **Risks/study notes:** Intentionally weaker validation; not suitable where strict JSON correctness is required.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_skip_strict.go`
- **Purpose/role:** Default strict skip implementation (`!jsoniter_sloppy`).
- **Important symbols:** `trySkipNumber`, `trySkipString`, strict object/array skip via callbacks.
- **Dependencies:** `io`, `fmt`.
- **Integration role:** Default safety path for skipping without full decode.
- **Risks/study notes:** More robust but slower than sloppy mode; fallback parse paths add complexity.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/iter_str.go`
- **Purpose/role:** String parsing, escaping, UTF-16 surrogate handling, and no-copy slice reads.
- **Important symbols:** `ReadString`, `ReadStringAsSlice`, `readEscapedChar`, `readU4`, `appendRune`.
- **Dependencies:** `unicode/utf16`, `fmt`.
- **Integration role:** Shared by object key parsing, scalar decode, and map handling.
- **Risks/study notes:** Correct Unicode/escape handling is security-sensitive; `ReadStringAsSlice` lifetime is temporary.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/jsoniter.go`
- **Purpose/role:** Package-level docs and compatibility statement.
- **Important content:** Positions library as `encoding/json`-compatible with extra iterator API.
- **Dependencies/integration:** Documentation only.
- **Risks/study notes:** Compatibility claim should be interpreted with config and edge-case context.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/pool.go`
- **Purpose/role:** Iterator/stream object pooling API and implementations.
- **Important symbols:** `IteratorPool`, `StreamPool`, `Borrow*/Return*` methods.
- **Dependencies:** `sync.Pool` instances owned by `frozenConfig`.
- **Integration role:** Reduces allocations in high-throughput encode/decode paths.
- **Risks/study notes:** Borrowed objects must not escape concurrent reuse; caller discipline required.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect.go`
- **Purpose/role:** Reflection-driven encoder/decoder factory and dispatch core.
- **Important symbols:** `ValDecoder`, `ValEncoder`, `ReadVal`, `WriteVal`, `DecoderOf`, `EncoderOf`, placeholder recursion guards.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`.
- **Integration role:** Converts type metadata to cached codecs used by all high-level APIs.
- **Risks/study notes:** Central complexity hotspot; unsupported types surface via lazy error codecs.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_array.go`
- **Purpose/role:** Fixed-length array codec generation.
- **Important symbols:** `arrayDecoder`, `arrayEncoder`, `emptyArrayEncoder`.
- **Dependencies:** `reflect2`, `unsafe`, `io`, `fmt`.
- **Integration role:** Type-specific codec used by reflection pipeline.
- **Risks/study notes:** Decoder truncates extra JSON elements beyond array length (skips remainder).

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_dynamic.go`
- **Purpose/role:** Dynamic interface encoding/decoding paths (`interface{}` and non-empty interfaces).
- **Important symbols:** `dynamicEncoder`, `efaceDecoder`, `ifaceDecoder`.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`.
- **Integration role:** Handles runtime-typed values where static concrete type is absent.
- **Risks/study notes:** Non-empty interface decode requires pre-initialized concrete value; otherwise reports error.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_extension.go`
- **Purpose/role:** Extension SPI and global registration plumbing for custom codecs/field behavior.
- **Important symbols:** `Extension`, `DummyExtension`, `RegisterType*`, `RegisterField*`, global maps (`typeDecoders`, `fieldEncoders`, etc.), `describeStruct`.
- **Dependencies:** `reflect2`, `reflect`, `sort`, `unicode`, `unsafe`.
- **Integration role:** Main customization mechanism for library consumers and internal config decorators.
- **Risks/study notes:** Global mutable registries can cause cross-package side effects and ordering sensitivity.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_json_number.go`
- **Purpose/role:** Special codec support for `encoding/json.Number` and package `Number`.
- **Important symbols:** `jsonNumberCodec`, `jsoniterNumberCodec`, `CastJsonNumber`.
- **Dependencies:** `encoding/json`, `reflect2`, `strconv`, `unsafe`.
- **Integration role:** Preserves numeric-as-text semantics when requested.
- **Risks/study notes:** Encodes empty number as `0`; may differ from strict caller expectations.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_json_raw_message.go`
- **Purpose/role:** Raw JSON byte passthrough codecs for stdlib and jsoniter raw message types.
- **Important symbols:** `jsonRawMessageCodec`, `jsoniterRawMessageCodec`, nil vs raw-byte handling.
- **Dependencies:** `encoding/json`, `reflect2`, `unsafe`.
- **Integration role:** Supports embedding pre-encoded JSON segments without re-serialization.
- **Risks/study notes:** Raw content is written directly; malformed bytes can propagate unless validation option enabled.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_map.go`
- **Purpose/role:** Map encode/decode and map-key codec logic including sorted-key mode.
- **Important symbols:** `mapDecoder`, `mapEncoder`, `sortKeysMapEncoder`, `decoderOfMapKey`, `encoderOfMapKey`.
- **Dependencies:** `reflect2`, `reflect`, `sort`, `unsafe`, `io`, `fmt`.
- **Integration role:** Implements JSON object handling for Go maps and key coercion behavior.
- **Risks/study notes:** Key-type constraints are strict; sorted mode allocates extra buffers and can cost performance.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_marshaler.go`
- **Purpose/role:** Integrates Go `json.Marshaler`/`Unmarshaler` and text marshaler interfaces.
- **Important symbols:** `createEncoder/DecoderOfMarshaler`, `marshalerEncoder`, `textUnmarshalerDecoder`, reference wrappers.
- **Dependencies:** `encoding`, `encoding/json`, `reflect2`, `unsafe`.
- **Integration role:** Ensures custom type marshal logic is honored within jsoniter pipeline.
- **Risks/study notes:** Delegated marshal/unmarshal errors are surfaced via iterator/stream error fields; behavior depends on user implementation quality.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_native.go`
- **Purpose/role:** Native primitive codecs and `[]byte` base64 codec.
- **Important symbols:** primitive `*Codec` structs, `base64Codec`, `ptrSize`, native type alias fallback logic.
- **Dependencies:** `reflect2`, `reflect`, `encoding/base64`, `strconv`, `unsafe`.
- **Integration role:** Fast-path codec layer for built-in kinds.
- **Risks/study notes:** `[]byte` accepts either base64 string or numeric array, which is flexible but can surprise strict schema consumers.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_optional.go`
- **Purpose/role:** Pointer/optional handling wrappers for codecs.
- **Important symbols:** `OptionalDecoder/Encoder`, `dereferenceDecoder/Encoder`, `referenceDecoder/Encoder`.
- **Dependencies:** `reflect2`, `unsafe`.
- **Integration role:** Uniform nil handling and pointer allocation/reuse during decode.
- **Risks/study notes:** Pointer reuse can retain prior allocations; callers relying on zero-allocation resets should verify semantics.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_slice.go`
- **Purpose/role:** Slice codec generation and element loop encode/decode.
- **Important symbols:** `sliceDecoder`, `sliceEncoder`, `UnsafeGrow` usage.
- **Dependencies:** `reflect2`, `unsafe`, `io`, `fmt`.
- **Integration role:** Core array handling for dynamic-length collections.
- **Risks/study notes:** Decoder grows slice incrementally; malformed closing token paths produce decode errors late.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_struct_decoder.go`
- **Purpose/role:** Struct decoder generation with optimized field-count-specific decoders and unknown-field control.
- **Important symbols:** `decoderOfStruct`, `generalStructDecoder`, `oneField...tenFieldsStructDecoder`, `stringMode*Decoder`.
- **Dependencies:** `reflect2`, `strings`, `unsafe`, `io`, `fmt`.
- **Integration role:** Major performance component for struct unmarshal throughput.
- **Risks/study notes:** Large specialized code surface increases maintenance risk; behavior differs with `caseSensitive` and `DisallowUnknownFields`.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/reflect_struct_encoder.go`
- **Purpose/role:** Struct encoder generation including tag conflict resolution and `omitempty`.
- **Important symbols:** `encoderOfStruct`, `resolveConflictBinding`, `structEncoder`, `stringMode*Encoder`.
- **Dependencies:** `reflect2`, `reflect`, `unsafe`, `io`, `fmt`.
- **Integration role:** Governs output field selection/order and tag-driven behavior.
- **Risks/study notes:** Embedded/tag conflict resolution rules are subtle; output differences vs stdlib can appear in edge embeddings.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/stream.go`
- **Purpose/role:** Core buffered JSON writer abstraction.
- **Important symbols:** `Stream`, `Write*` primitives, indentation/object/array formatting, `Flush`.
- **Dependencies:** `io`, config indentation settings.
- **Integration role:** Backend for all encoding paths and adapters.
- **Risks/study notes:** Error is stored on stream state (not returned immediately by each write), so callers must check/propagate.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/stream_float.go`
- **Purpose/role:** Float output formatting, including lossy fast encoders.
- **Important symbols:** `WriteFloat32/64`, `WriteFloat32Lossy/64Lossy`, `pow10`.
- **Dependencies:** `math`, `strconv`, `fmt`.
- **Integration role:** Used directly by native/extension float encoders and `ConfigFastest`.
- **Risks/study notes:** Rejects NaN/Inf; lossy mode trades precision for speed.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/stream_int.go`
- **Purpose/role:** High-performance integer serialization via precomputed digit triplets.
- **Important symbols:** `digits` lookup table, `WriteInt*`/`WriteUint*`.
- **Dependencies:** internal stream buffer only.
- **Integration role:** Fast numeric emit path for primitive codecs.
- **Risks/study notes:** Manual arithmetic path is optimized but less readable; edge correctness relies on careful decomposition logic.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/stream_str.go`
- **Purpose/role:** String escaping with and without HTML-safe escaping.
- **Important symbols:** `htmlSafeSet`, `safeSet`, `WriteString`, `WriteStringWithHTMLEscaped`, slow-path escape handlers.
- **Dependencies:** `unicode/utf8`.
- **Integration role:** Central for safe JSON string emission and XSS-conscious HTML embedding.
- **Risks/study notes:** Escaping policy differences (`EscapeHTML`) affect output compatibility and security posture.

### `sources/virtualization-containers/skopeo/vendor/github.com/json-iterator/go/test.sh`
- **Purpose/role:** Upstream test/coverage aggregation script.
- **Important config:** Iterates non-vendor packages, runs `go test -coverprofile`, appends to `coverage.txt`.
- **Dependencies:** Go tooling, shell.
- **Integration role:** CI/dev validation helper only.
- **Risks/study notes:** GOPATH-era assumptions and per-package coverage merge style may not match modern module tooling expectations.

