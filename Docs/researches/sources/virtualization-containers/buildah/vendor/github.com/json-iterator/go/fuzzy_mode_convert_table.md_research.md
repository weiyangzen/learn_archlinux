# Research: sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md

Source group: `group-027716-baf64f688dde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/.codecov.yml`
- **Purpose/Integration:** Codecov config for this vendored library’s CI coverage upload.
- **Key config/Dependencies:** `ignore: "output_tests/.*"` excludes generated/output test files from coverage stats.
- **Risks/Study notes:** Minimal risk; only affects reporting quality, not runtime behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/.gitignore`
- **Purpose/Integration:** Prevents local/dev artifacts from being committed in upstream jsoniter repo.
- **Key config/Dependencies:** Ignores `vendor`, `bug_test.go`, `coverage.txt`, `.idea`.
- **Risks/Study notes:** Signals legacy development workflow and local IDE/test byproducts.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/.travis.yml`
- **Purpose/Integration:** Legacy Travis CI pipeline for tests and coverage upload.
- **Key config/Dependencies:** Tests on Go `1.8.x` and `1.x`; runs `go get -t -v ./...`, then `./test.sh`, then Codecov bash uploader.
- **Risks/Study notes:** Very old CI model; external `curl | bash` pattern and Travis config are supply-chain/maintainability concerns today.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/Gopkg.lock`
- **Purpose/Integration:** Locked dependency versions for `dep` tool.
- **Key config/Dependencies:** Pins `modern-go/concurrent@1.0.0` and `modern-go/reflect2@1.0.1` by revision.
- **Risks/Study notes:** Indicates pre-Go-modules era; pin drift from modern ecosystems may exist.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/Gopkg.toml`
- **Purpose/Integration:** Dependency constraints/ignore rules for `dep`.
- **Key config/Dependencies:** Ignores test/helper deps (`go-spew`, `gofuzz`, `testify`); constrains `reflect2` version.
- **Risks/Study notes:** Legacy package management; useful for understanding historical reproducibility, not modern builds.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/LICENSE`
- **Purpose/Integration:** MIT license terms for redistribution/use.
- **Key config/Dependencies:** Standard MIT grant + disclaimer.
- **Risks/Study notes:** Permissive licensing; ensure NOTICE/copyright retention in downstream packaging.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/README.md`
- **Purpose/Integration:** Project positioning: drop-in high-performance `encoding/json` replacement.
- **Key config/Dependencies:** Highlights `ConfigCompatibleWithStandardLibrary`; includes benchmark claims and migration snippets.
- **Risks/Study notes:** Benchmarks are workload-sensitive and historical; treat as directional, not guaranteed for Buildah workloads.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/adapter.go`
- **Purpose/Integration:** Compatibility adapter layer mirroring stdlib `json` APIs (`Marshal`, `Unmarshal`, `Decoder`, `Encoder`, `RawMessage`).
- **Key config/Dependencies:** Routes everything through `ConfigDefault`; `UseNumber` and `DisallowUnknownFields` mutate cloned frozen config.
- **Risks/Study notes:** `MarshalIndent` does not support non-empty prefix; decoder behavior intentionally close but not fully identical (`Token()` absent).

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any.go`
- **Purpose/Integration:** Core `Any` abstraction for lazy/dynamic JSON value handling and path traversal.
- **Key config/Dependencies:** `Any` interface, `Wrap*` constructors, `Iterator.ReadAny`, path locators (`locateObjectField`, `locateArrayElement`, `locatePath`), codecs for `Any`.
- **Risks/Study notes:** `anyCodec.Decode` is `panic("not implemented")` for custom `Any` implementers; wildcard path uses `int32('*')` sentinel.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_array.go`
- **Purpose/Integration:** `Any` implementations for arrays: lazy byte-backed and reflection-backed wrappers.
- **Key config/Dependencies:** `arrayLazyAny`, `arrayAny`, wildcard `'*'` mapping, `Size`, `Get`, `ToVal`, `WriteTo`.
- **Risks/Study notes:** `ToString` uses unsafe byte->string alias; wildcard traversal can allocate heavily.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_bool.go`
- **Purpose/Integration:** Boolean `Any` implementations (`trueAny`, `falseAny`).
- **Key config/Dependencies:** Fixed conversion semantics across numeric/string/bool outputs; `WriteTo` emits JSON literals.
- **Risks/Study notes:** Simple and stable; conversion behavior under fuzzy mode should be cross-checked with table doc.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_float.go`
- **Purpose/Integration:** Float-backed `Any` implementation.
- **Key config/Dependencies:** Numeric conversions and `WriteFloat64`; string output uses scientific formatting (`FormatFloat(...,'E',...)`).
- **Risks/Study notes:** Conversion truncation/casting rules are permissive; study downstream expectations for string form.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_int32.go`
- **Purpose/Integration:** `int32`-backed `Any`.
- **Key config/Dependencies:** Direct casts to/from numeric types and JSON stream writing.
- **Risks/Study notes:** Unsigned conversions reinterpret negatives via Go cast rules.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_int64.go`
- **Purpose/Integration:** `int64`-backed `Any`.
- **Key config/Dependencies:** Same pattern as int32 variant with `WriteInt64`.
- **Risks/Study notes:** Same cast caveats when converting signed to unsigned.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_invalid.go`
- **Purpose/Integration:** Sentinel `Any` for path/type errors.
- **Key config/Dependencies:** `invalidAny` holds error, returns zero-values, `MustBeValid` panics.
- **Risks/Study notes:** Error is opt-in (`LastError`/`MustBeValid`); silent zero-value reads can mask bugs.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_nil.go`
- **Purpose/Integration:** `null` representation in `Any` model.
- **Key config/Dependencies:** Always false/zero/empty conversions; `WriteTo` outputs `null`.
- **Risks/Study notes:** Straightforward; note empty string conversion for null may differ from strict domain expectations.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_number.go`
- **Purpose/Integration:** Lazy number `Any` backed by raw bytes + config iterator pool.
- **Key config/Dependencies:** `BorrowIterator` parse-on-demand methods (`ToInt*`, `ToUint*`, `ToFloat*`), cached error on parse failure.
- **Risks/Study notes:** Mutates internal `err` during reads; repeated conversions can have side effects on error state.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_object.go`
- **Purpose/Integration:** Object `Any` implementations for lazy JSON bytes, Go structs, and maps.
- **Key config/Dependencies:** `Get` by key/wildcard, `Keys`, `Size`, `wrapStruct`, `wrapMap`.
- **Risks/Study notes:** Reflection-based `Get` on structs uses field name (not json tag) in this layer; may surprise users.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_str.go`
- **Purpose/Integration:** String `Any` with fuzzy numeric/bool conversions.
- **Key config/Dependencies:** Manual prefix-parsing logic for int/uint/float, permissive partial-number extraction.
- **Risks/Study notes:** Non-strict parsing (`"123abc" -> 123`) can hide data-quality issues; aligned with fuzzy conversion mode.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_uint32.go`
- **Purpose/Integration:** `uint32`-backed `Any`.
- **Key config/Dependencies:** Direct numeric conversions and stream serialization.
- **Risks/Study notes:** Signed conversions may overflow/truncate per Go semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/any_uint64.go`
- **Purpose/Integration:** `uint64`-backed `Any`.
- **Key config/Dependencies:** Standard numeric conversion/write methods.
- **Risks/Study notes:** `ToInt*` may overflow depending on platform width/type range.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/build.sh`
- **Purpose/Integration:** Upstream maintainer script to run `dep ensure -update` in GOPATH workspace.
- **Key config/Dependencies:** Uses `/tmp/build-golang`, symlink into `github.com/json-iterator/go`, installs `dep` tool.
- **Risks/Study notes:** Non-hermetic, network-dependent, legacy GOPATH/dep workflow; mostly historical in vendored context.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/config.go`
- **Purpose/Integration:** Central config/API construction and default profiles (`ConfigDefault`, `ConfigCompatibleWithStandardLibrary`, `ConfigFastest`).
- **Key config/Dependencies:** `frozenConfig`, encoder/decoder caches (`modern-go/concurrent`), iterator/stream pools, extension hooks, options like `UseNumber`, `EscapeHTML`, `DisallowUnknownFields`, `CaseSensitive`.
- **Risks/Study notes:** `MarshalIndent` panics on non-space indent/prefix; config mutation happens via re-freeze/cache reuse, so behavior depends on correct clone semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md`
- **Purpose/Integration:** Documents permissive type-conversion behavior (“fuzzy mode” semantics).
- **Key config/Dependencies:** Matrix for number/string/bool/object/array conversions to bool/int/uint/float/string.
- **Risks/Study notes:** Several conversions are non-strict and potentially lossy; this is a critical behavior reference for debugging coercion surprises.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter.go`
- **Purpose/Integration:** Core parser iterator state machine and token/type classification.
- **Key config/Dependencies:** `Iterator` struct, `ValueType`, token tables, buffering/loading, error reporting, generic `Read`, nesting depth guard (`maxDepth`).
- **Risks/Study notes:** Error stored on iterator object (not returned each call) requires disciplined checking; depth guard is high but finite.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_array.go`
- **Purpose/Integration:** Array parsing APIs (`ReadArray`, `ReadArrayCB`).
- **Key config/Dependencies:** Handles `null`, delimiters, depth tracking, callback-driven traversal.
- **Risks/Study notes:** Callback returning false stops traversal early; caller must ensure remaining input handling if needed.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_float.go`
- **Purpose/Integration:** Float and big-number parsing with fast path + validation fallback.
- **Key config/Dependencies:** `ReadFloat32/64`, `ReadBigFloat`, `ReadBigInt`, `readNumberAsString`, validation logic.
- **Risks/Study notes:** Complex fast paths are performance-critical and bug-prone; malformed number handling differs from naive strconv behavior intentionally.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_int.go`
- **Purpose/Integration:** Integer parsing with overflow checks and optimized digit loops.
- **Key config/Dependencies:** `ReadInt*/ReadUint*`, platform-width handling (`strconv.IntSize`), overflow constants and integer assertions.
- **Risks/Study notes:** Error message for invalid char uses transformed byte and can be confusing; strictness around decimal point rejects float->int coercion in parser layer.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_object.go`
- **Purpose/Integration:** Object field parsing and callback iteration, plus field-hash fast path support.
- **Key config/Dependencies:** `ReadObject`, `ReadObjectCB`, `ReadMapCB`, `readFieldHash`, case-sensitivity handling.
- **Risks/Study notes:** Hash-based dispatch depends on collision-free assumptions for selected field sets; collisions fall back in some paths elsewhere.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_skip.go`
- **Purpose/Integration:** Generic skip/capture primitives used across codecs and `Any`.
- **Key config/Dependencies:** `Skip`, `SkipAndReturnBytes`, capture state (`startCapture/stopCapture`), literal skippers.
- **Risks/Study notes:** Capture mode panics on misuse (`already/not in capture mode`); skip correctness is central to raw-message and lazy parsing.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_skip_sloppy.go`
- **Purpose/Integration:** Build-tagged fast “sloppy” skip implementation (`jsoniter_sloppy`) with reduced validation.
- **Key config/Dependencies:** Custom `skipNumber/Array/Object/String` and string-end finder.
- **Risks/Study notes:** Trades correctness guarantees for speed; malformed JSON may pass farther before error.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_skip_strict.go`
- **Purpose/Integration:** Default strict skip behavior when `jsoniter_sloppy` is not enabled.
- **Key config/Dependencies:** `trySkipNumber`, `trySkipString`, fallback to full parse (`ReadFloat64`, `ReadString`).
- **Risks/Study notes:** More robust validation, somewhat slower; strict/sloppy build selection can materially change failure modes.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/iter_str.go`
- **Purpose/Integration:** String parsing, escapes, unicode handling, and slice-based read optimization.
- **Key config/Dependencies:** `ReadString`, slow-path escape decoding, surrogate handling, `ReadStringAsSlice`, UTF helpers.
- **Risks/Study notes:** `ReadStringAsSlice` buffer is ephemeral; callers must copy if retaining.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/jsoniter.go`
- **Purpose/Integration:** Package-level documentation entrypoint.
- **Key config/Dependencies:** Describes compatibility goals and iterator API design.
- **Risks/Study notes:** No runtime logic; useful orientation for intended compatibility contract.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/pool.go`
- **Purpose/Integration:** Iterator/stream pooling interfaces and implementations for `frozenConfig`.
- **Key config/Dependencies:** `BorrowIterator/ReturnIterator`, `BorrowStream/ReturnStream`; uses `sync.Pool` from config.
- **Risks/Study notes:** Returned objects must not be reused by caller after return; state reset is partial and assumes disciplined lifecycle.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect.go`
- **Purpose/Integration:** Reflection-driven encoder/decoder orchestration and cache lookup.
- **Key config/Dependencies:** `ValDecoder/ValEncoder`, `ReadVal`, `WriteVal`, recursive type resolution with placeholders to break cycles.
- **Risks/Study notes:** Pointer requirements are strict for decode; mismatched nesting depth reports structural decode bugs.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_array.go`
- **Purpose/Integration:** Array type codecs.
- **Key config/Dependencies:** Fixed-length array decode/encode, empty-array specialized encoder, overflow element skipping beyond array length.
- **Risks/Study notes:** Extra JSON elements are skipped (not fatal) when target array is smaller; can hide payload mismatch.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_dynamic.go`
- **Purpose/Integration:** Dynamic interface handling (`interface{}` and non-empty interfaces).
- **Key config/Dependencies:** `dynamicEncoder`, `efaceDecoder`, `ifaceDecoder` with pointer-aware update semantics.
- **Risks/Study notes:** Decoding into nil non-empty interface errors by design; interface pointer behavior can be subtle.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_extension.go`
- **Purpose/Integration:** Extension SPI and global registration for custom codecs/field behavior.
- **Key config/Dependencies:** `Extension` interface, global maps (`typeDecoders/Encoders`, `fieldDecoders/Encoders`), struct descriptor/binding processing.
- **Risks/Study notes:** Uses package-level mutable globals (not per-config isolation), so registration order and test isolation matter.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_json_number.go`
- **Purpose/Integration:** Specialized handling for `encoding/json.Number` and jsoniter `Number`.
- **Key config/Dependencies:** `CastJsonNumber`, codecs that accept string/number/null forms and emit raw number text.
- **Risks/Study notes:** Empty number encodes as `"0"` semantic; consumers expecting null/empty distinction should verify behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_json_raw_message.go`
- **Purpose/Integration:** Specialized codecs for `json.RawMessage` and jsoniter `RawMessage`.
- **Key config/Dependencies:** Decodes by `SkipAndReturnBytes`; encodes raw bytes directly or `null`.
- **Risks/Study notes:** Raw encoding assumes bytes contain valid JSON unless `ValidateJsonRawMessage` extension is enabled in config.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_map.go`
- **Purpose/Integration:** Map key/value encode/decode, including key sorting mode.
- **Key config/Dependencies:** `decoderOfMap`, `encoderOfMap`, numeric key wrappers, text marshaler key support, sorted-key encoder using sub-stream and sort.
- **Risks/Study notes:** Sorting keys adds overhead and temporary allocations; unsupported key types produce lazy errors at runtime.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_marshaler.go`
- **Purpose/Integration:** Integrates Go `json.Marshaler`/`Unmarshaler` and `encoding.TextMarshaler` interfaces.
- **Key config/Dependencies:** Specialized encoders/decoders, pointer/reference wrappers, `createCheckIsEmpty`.
- **Risks/Study notes:** Custom marshalers bypass many built-in validations/optimizations; newline-trimming behavior for marshaled JSON is noteworthy.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_native.go`
- **Purpose/Integration:** Native primitive and `[]byte` (base64) codecs.
- **Key config/Dependencies:** Type/alias-aware dispatch by `reflect.Kind` + type name, per-primitive codecs, base64 dual-mode decode (string or array).
- **Risks/Study notes:** Alias type fallback recursively maps to base types; base64 codec behavior differs from plain byte-array JSON expectations in some APIs.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_optional.go`
- **Purpose/Integration:** Pointer/optional/reference wrappers for codecs.
- **Key config/Dependencies:** `OptionalDecoder/Encoder`, `dereference*`, `reference*` helpers; allocates pointed value when needed.
- **Risks/Study notes:** Pointer reuse vs allocation behavior affects mutation semantics and performance.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_slice.go`
- **Purpose/Integration:** Slice codecs with grow-on-decode behavior.
- **Key config/Dependencies:** Nil vs empty distinction, `UnsafeGrow`, element codec delegation.
- **Risks/Study notes:** Large arrays can trigger repeated growth/alloc; decode accepts `null` and sets slice nil explicitly.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_struct_decoder.go`
- **Purpose/Integration:** Struct decode engine, including generated fast decoders for 1..10 fields and general fallback.
- **Key config/Dependencies:** Field binding resolution, case-sensitivity handling, hash-based dispatch (`readFieldHash`), `DisallowUnknownFields`.
- **Risks/Study notes:** Very large/complex code path; field-name collisions and embedding/tag conflicts are critical review points for correctness.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/reflect_struct_encoder.go`
- **Purpose/Integration:** Struct encode engine with tag conflict resolution and `omitempty` support.
- **Key config/Dependencies:** `resolveConflictBinding`, `structFieldEncoder`, `string` tag mode wrappers, embedded pointer nil checks.
- **Risks/Study notes:** Conflict resolution rules are subtle and can differ from user expectations when embedding/tagging overlaps.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/stream.go`
- **Purpose/Integration:** Core JSON writer abstraction and buffering/flush mechanics.
- **Key config/Dependencies:** `Stream` struct, object/array/literal write primitives, indention handling, `Attachment` hook.
- **Risks/Study notes:** Error held on stream object; callers must check `Error`/`Flush` consistently.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/stream_float.go`
- **Purpose/Integration:** Float serialization, including lossy high-speed variants.
- **Key config/Dependencies:** `WriteFloat32/64`, `WriteFloat32Lossy/WriteFloat64Lossy`, `pow10` table.
- **Risks/Study notes:** NaN/Inf rejected; lossy mode intentionally reduces precision (~1e-6), impacting fidelity.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/stream_int.go`
- **Purpose/Integration:** Optimized integer serialization via precomputed 3-digit chunks.
- **Key config/Dependencies:** `digits` lookup table and `WriteInt*/WriteUint*` implementations.
- **Risks/Study notes:** Highly optimized arithmetic path is performance-focused and harder to audit; good candidate for benchmark/regression tests.

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/stream_str.go`
- **Purpose/Integration:** String serialization and escaping (normal and HTML-safe).
- **Key config/Dependencies:** `safeSet`, `htmlSafeSet`, `WriteString`, `WriteStringWithHTMLEscaped`, slow-path unicode handling.
- **Risks/Study notes:** Escaping behavior materially changes output/security profile (`<`, `>`, `&`, U+2028/U+2029 cases).

## `sources/virtualization-containers/buildah/vendor/github.com/json-iterator/go/test.sh`
- **Purpose/Integration:** Package-by-package coverage runner script.
- **Key config/Dependencies:** Loops `go list ./... | grep -v vendor`, runs `go test -coverprofile`, aggregates into `coverage.txt`.
- **Risks/Study notes:** Legacy script style; assumes GOPATH-era package layout and can be slow on large trees.

