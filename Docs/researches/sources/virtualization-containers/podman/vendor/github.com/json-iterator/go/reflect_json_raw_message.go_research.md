# Research: sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_json_raw_message.go

Source group: `group-035297-3f8bfb1851d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/.codecov.yml`
- **Purpose:** Codecov upload config; excludes noisy generated test output from coverage reports.
- **Key config:** `ignore: "output_tests/.*"`.
- **Integration/deps:** Used by CI coverage upload step (`.travis.yml` + `test.sh`).
- **Risks/study notes:** Hidden coverage gaps if real code ever lands under `output_tests/`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/.gitignore`
- **Purpose:** Keeps local/dev artifacts out of VCS.
- **Key config:** ignores `/vendor`, `/bug_test.go`, `/coverage.txt`, `/.idea`.
- **Integration/deps:** Aligns with old GOPATH/dep workflow and local coverage generation.
- **Risks/study notes:** Ignoring `/vendor` in upstream repo differs from this vendored copy in Podman.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/.travis.yml`
- **Purpose:** Legacy CI definition for tests + coverage.
- **Key config:** Go `1.8.x` and `1.x`, `go get -t -v ./...`, run `./test.sh`, upload via Codecov bash uploader.
- **Integration/deps:** Depends on network tools and Travis runtime.
- **Risks/study notes:** Historic pipeline; versions and uploader path are outdated by modern Go CI standards.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/Gopkg.lock`
- **Purpose:** Pinned dependency graph for `dep`.
- **Key symbols/config:** locks `modern-go/concurrent@1.0.0`, `modern-go/reflect2@1.0.1` with exact revisions.
- **Integration/deps:** Feeds reproducible builds for legacy dependency manager.
- **Risks/study notes:** Stale lock metadata; irrelevant in module-first toolchains unless explicitly used.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/Gopkg.toml`
- **Purpose:** `dep` manifest constraints/ignores.
- **Key config:** ignores test-only libs (`go-spew`, `gofuzz`, `testify`), constrains `reflect2` to `1.0.1`.
- **Integration/deps:** Governs `dep ensure` behavior (`build.sh`).
- **Risks/study notes:** Old dependency model; can diverge from module-based dependency expectations.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/LICENSE`
- **Purpose:** MIT license grant and disclaimer.
- **Key config/symbols:** permissive use/redistribution with warranty disclaimer.
- **Integration/deps:** Legal basis for vendoring into Podman.
- **Risks/study notes:** Must preserve notice when redistributed.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/README.md`
- **Purpose:** Project positioning, benchmarks, migration usage, contribution pointers.
- **Key symbols/config:** `ConfigCompatibleWithStandardLibrary`, drop-in replacement examples.
- **Integration/deps:** User-facing contract: API parity plus performance focus.
- **Risks/study notes:** Benchmark claims are workload-dependent and historical; not a guarantee for Podman paths.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/adapter.go`
- **Purpose:** `encoding/json` compatibility façade (`Marshal`, `Unmarshal`, `Decoder`, `Encoder`, `Valid`).
- **Key symbols/config:** `ConfigDefault`; adapter `Decoder.UseNumber`, `DisallowUnknownFields`; `RawMessage` alias.
- **Integration/deps:** Main bridge for callers expecting stdlib-style API.
- **Risks/study notes:** Behavior differs subtly from stdlib (e.g., `MarshalIndent` prefix unsupported, EOF handling nuances).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any.go`
- **Purpose:** Defines lazy/dynamic JSON node API (`Any`) and path traversal.
- **Key symbols/config:** `Any` interface, `Wrap*` helpers, `ReadAny`, `locatePath`, `directAnyCodec`/`anyCodec`.
- **Integration/deps:** Connects iterator parsing to reflective codec system.
- **Risks/study notes:** Some methods intentionally panic/return invalid for unsupported paths/types; `anyCodec.Decode` unimplemented.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_array.go`
- **Purpose:** `Any` implementations for arrays (lazy byte-backed and reflect-backed).
- **Key symbols/config:** `arrayLazyAny`, `arrayAny`, wildcard path via `int32('*')`, `Size`, `GetInterface`.
- **Integration/deps:** Uses iterator borrow/return pools and path locator helpers.
- **Risks/study notes:** `ToBool`/numeric conversions are fuzzy semantics, not strict JSON typing.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_bool.go`
- **Purpose:** Boolean `Any` concrete types.
- **Key symbols/config:** `trueAny`, `falseAny`, scalar conversions and stream writers.
- **Integration/deps:** Used by `ReadAny` and `Wrap`.
- **Risks/study notes:** Conversion behavior (`true`→1, `false`→0) is permissive and may surprise strict callers.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_float.go`
- **Purpose:** Float-backed `Any` implementation.
- **Key symbols/config:** `floatAny`, numeric conversion methods, `ToString` scientific formatting (`'E'`).
- **Integration/deps:** Works with stream numeric writers.
- **Risks/study notes:** `ToString` formatting may differ from input lexeme/canonical JSON style.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_int32.go`
- **Purpose:** int32-backed `Any`.
- **Key symbols/config:** `int32Any`, direct numeric casts, `WriteInt32`.
- **Integration/deps:** Created by `Wrap` for several signed integer kinds.
- **Risks/study notes:** Unsigned conversions of negative values follow Go casting semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_int64.go`
- **Purpose:** int64-backed `Any`.
- **Key symbols/config:** `int64Any`, conversion and serialization methods.
- **Integration/deps:** Used for `int64` and platform `int` on 64-bit.
- **Risks/study notes:** Downcasts (`ToInt32`) can truncate silently.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_invalid.go`
- **Purpose:** Sentinel `Any` for missing/invalid path or parse state.
- **Key symbols/config:** `invalidAny`, `newInvalidAny`, `MustBeValid` panic behavior.
- **Integration/deps:** Returned across path lookup failures.
- **Risks/study notes:** Easy to ignore errors because scalar conversions return zero values.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_nil.go`
- **Purpose:** Null `Any` representation.
- **Key symbols/config:** `nilAny` conversions to zero/empty, `WriteNil`.
- **Integration/deps:** Used by null parsing and `Wrap(nil)`.
- **Risks/study notes:** Distinguishing null vs absent still requires checking `ValueType`/path validity.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_number.go`
- **Purpose:** Lazy number `Any` backed by captured bytes.
- **Key symbols/config:** `numberLazyAny`, deferred parse via iterator methods, mutable `err`.
- **Integration/deps:** Coupled to iterator pool and numeric readers.
- **Risks/study notes:** Error state is set on conversion call; repeated conversions may overwrite/accumulate ambiguous state.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_object.go`
- **Purpose:** Object `Any` implementations (lazy JSON bytes, struct-backed, map-backed).
- **Key symbols/config:** `objectLazyAny`, `objectAny`, `mapAny`, wildcard `'*'` mapping behavior.
- **Integration/deps:** Path lookup + reflection + iterator map/object callbacks.
- **Risks/study notes:** Struct field access uses Go field names (not JSON tags) in reflect-backed `Get`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_str.go`
- **Purpose:** String-backed `Any` with fuzzy conversions.
- **Key symbols/config:** permissive parsers for int/uint/float from string prefixes.
- **Integration/deps:** Used by `Wrap(string)` and parsed string nodes.
- **Risks/study notes:** Non-strict parsing (`"123abc"`→123) can mask bad inputs; aligns with fuzzy mode table.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_uint32.go`
- **Purpose:** uint32-backed `Any`.
- **Key symbols/config:** `uint32Any`, numeric conversions, `WriteUint32`.
- **Integration/deps:** Used by `Wrap` for smaller unsigned types.
- **Risks/study notes:** Signed conversion methods may overflow/truncate.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/any_uint64.go`
- **Purpose:** uint64-backed `Any`.
- **Key symbols/config:** `uint64Any`, conversions and serialization.
- **Integration/deps:** Used for `uint64`, `uint`, `uintptr` (64-bit path).
- **Risks/study notes:** `ToInt64` may wrap for large values.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/build.sh`
- **Purpose:** Legacy dependency refresh script using GOPATH + `dep ensure -update`.
- **Key config:** creates symlinked GOPATH workspace under `/tmp/build-golang`, installs `dep`.
- **Integration/deps:** Works with `Gopkg.toml`/`Gopkg.lock`.
- **Risks/study notes:** Assumes old Go workflows and network; not aligned with module mode.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/config.go`
- **Purpose:** Core configuration model and frozen API implementation.
- **Key symbols/config:** `Config`, presets (`ConfigDefault`, `ConfigCompatibleWithStandardLibrary`, `ConfigFastest`), cache/pool setup, extension registration.
- **Integration/deps:** Central orchestration for marshal/unmarshal, iterator/stream pools, encoder/decoder caches.
- **Risks/study notes:** Some options trade correctness for speed (`MarshalFloatWith6Digits`, `ObjectFieldMustBeSimpleString`); `MarshalIndent` panics on unsupported prefix/non-space indent.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/fuzzy_mode_convert_table.md`
- **Purpose:** Documents coercion rules across JSON/source types to target primitives.
- **Key symbols/config:** table for bool/int/uint/float/string conversions.
- **Integration/deps:** Matches behavior in `any_*` conversions and fuzzy parsing logic.
- **Risks/study notes:** Clarifies non-standard semantics that can surprise strict JSON consumers.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter.go`
- **Purpose:** Base iterator type, tokenization, read dispatch, depth/error tracking.
- **Key symbols/config:** `ValueType`, `Iterator`, `WhatIsNext`, `nextToken`, `Read`, `maxDepth`.
- **Integration/deps:** Foundation for all decoders and `Any` lazy readers.
- **Risks/study notes:** Error stored on iterator state; misuse after error can propagate confusing failures.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_array.go`
- **Purpose:** Array traversal primitives.
- **Key symbols/config:** `ReadArray`, `ReadArrayCB`, depth checks, null handling.
- **Integration/deps:** Used by decoders and path/location helpers.
- **Risks/study notes:** Callback early-termination relies on caller correctness; malformed delimiters report errors late.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_float.go`
- **Purpose:** Numeric parsing for floats/big numbers and number lexeme extraction.
- **Key symbols/config:** fast paths (`readPositiveFloat32/64`), fallback validation, `ReadBigFloat`, `ReadBigInt`.
- **Integration/deps:** Used by generic reads and numeric codecs.
- **Risks/study notes:** Strictness is custom (e.g., float validation quirks); fallback paths affect performance.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_int.go`
- **Purpose:** Integer parsing with overflow checks and fast digit loops.
- **Key symbols/config:** `ReadInt*`/`ReadUint*`, `assertInteger`, overflow thresholds.
- **Integration/deps:** Backend for native numeric decoders and `Any` conversions.
- **Risks/study notes:** Error message for invalid char in `readUint32/64` uses transformed byte, reducing diagnostics quality.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_object.go`
- **Purpose:** Object field iteration and hashing for fast struct decode.
- **Key symbols/config:** `ReadObject`, `ReadObjectCB`, `ReadMapCB`, `readFieldHash`, `calcHash`.
- **Integration/deps:** Critical for specialized field-hash struct decoders.
- **Risks/study notes:** Hash-based path needs collision fallback logic elsewhere; case-sensitivity depends on config.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_skip.go`
- **Purpose:** Generic skipping/capture of next JSON value.
- **Key symbols/config:** `Skip`, `SkipAndReturnBytes`, capture state methods, literal skip helpers.
- **Integration/deps:** Used broadly by raw-message codecs and unknown-field handling.
- **Risks/study notes:** Capture mode panics on misuse (double start/stop), so control flow must remain balanced.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_skip_sloppy.go`
- **Purpose:** Build-tagged fast/sloppy skip implementation without full validation.
- **Key symbols/config:** `//+build jsoniter_sloppy`, custom `skipNumber/Array/Object/String`.
- **Integration/deps:** Replaces strict skipper when compiled with sloppy tag.
- **Risks/study notes:** Accepts more malformed input; security/correctness tradeoff for speed.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_skip_strict.go`
- **Purpose:** Default strict skip implementation with validation fallback.
- **Key symbols/config:** `//+build !jsoniter_sloppy`, `trySkipNumber`, `trySkipString`.
- **Integration/deps:** Default in normal builds; used by `Skip`.
- **Risks/study notes:** Complexity in fallback paths can create subtle differences vs full parse methods.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/iter_str.go`
- **Purpose:** String parsing, escape handling, unicode rune assembly.
- **Key symbols/config:** `ReadString`, `ReadStringAsSlice`, `readEscapedChar`, `appendRune`.
- **Integration/deps:** Used by object key readers and string codecs.
- **Risks/study notes:** Mixed fast/slow paths; buffer-backed slice from `ReadStringAsSlice` is ephemeral.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/jsoniter.go`
- **Purpose:** Package-level documentation and compatibility statement.
- **Key symbols/config:** explains API parity with `encoding/json` and iterator performance model.
- **Integration/deps:** Entry docs for consumers.
- **Risks/study notes:** High-level claims; exact parity depends on selected config/options.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/pool.go`
- **Purpose:** Iterator/stream pooling interfaces and `frozenConfig` implementations.
- **Key symbols/config:** `IteratorPool`, `StreamPool`, `Borrow*`/`Return*`.
- **Integration/deps:** Performance-critical object reuse for parse/encode hot paths.
- **Risks/study notes:** Caller must not retain pooled objects after return; state reset is partial by design.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect.go`
- **Purpose:** Core reflective encoder/decoder resolution, caching, and dispatch.
- **Key symbols/config:** `ValDecoder`, `ValEncoder`, `ctx`, `DecoderOf`, `EncoderOf`, placeholder codecs.
- **Integration/deps:** Central wiring for type-specific codecs and extensions.
- **Risks/study notes:** Heavy unsafe/reflect2 usage; unsupported types deferred to lazy error codecs.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_array.go`
- **Purpose:** Array codec implementations.
- **Key symbols/config:** `arrayDecoder`, `arrayEncoder`, `emptyArrayEncoder`.
- **Integration/deps:** Registered through generic type factory.
- **Risks/study notes:** Extra JSON array elements beyond fixed Go array length are skipped silently.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_dynamic.go`
- **Purpose:** Interface and dynamic value codec behavior.
- **Key symbols/config:** `dynamicEncoder`, `efaceDecoder`, `ifaceDecoder`.
- **Integration/deps:** Handles `interface{}` and non-empty interface decoding paths.
- **Risks/study notes:** Decoding into nil non-empty interface is error-prone; pointer/interface semantics are subtle.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_extension.go`
- **Purpose:** Extension SPI, type/field override registries, struct descriptor processing.
- **Key symbols/config:** `Extension`, `Binding`, global registries (`typeDecoders`, etc.), tag processing.
- **Integration/deps:** Core customization mechanism across decode/encode pipeline.
- **Risks/study notes:** Global mutable registries can introduce cross-package side effects and race concerns in misuse scenarios.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_json_number.go`
- **Purpose:** Codecs for `encoding/json.Number` and jsoniter `Number`.
- **Key symbols/config:** `jsonNumberCodec`, `jsoniterNumberCodec`, `CastJsonNumber`.
- **Integration/deps:** Hooks numeric-string preservation into generic reflection pipeline.
- **Risks/study notes:** Empty number encodes as `0`; may not match caller intent for missing vs zero.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_json_raw_message.go`
- **Purpose:** Raw-message pass-through codecs for stdlib/jsoniter raw message types.
- **Key symbols/config:** `jsonRawMessageCodec`, `jsoniterRawMessageCodec`, nil handling with `SkipAndReturnBytes`.
- **Integration/deps:** Supports delayed/partial decode workflows.
- **Risks/study notes:** Encoders write raw bytes directly; invalid raw payload can output invalid JSON unless validation config is enabled.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_map.go`
- **Purpose:** Map encode/decode, map-key codec selection, optional key sorting.
- **Key symbols/config:** `mapDecoder`, `mapEncoder`, `sortKeysMapEncoder`, numeric/dynamic map-key codecs.
- **Integration/deps:** Used when type kind is map; respects `SortMapKeys` config.
- **Risks/study notes:** Key sorting allocates and re-encodes keys (performance cost); unsupported key types become runtime errors.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_marshaler.go`
- **Purpose:** Integrates `json.Marshaler`/`Unmarshaler` and text marshal interfaces.
- **Key symbols/config:** `marshalerEncoder`, `unmarshalerDecoder`, reference wrappers.
- **Integration/deps:** High-priority codec path before native/struct handlers.
- **Risks/study notes:** User-provided marshalers can emit malformed JSON; newline trimming behavior is opinionated.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_native.go`
- **Purpose:** Native primitive and `[]byte` (base64) codecs.
- **Key symbols/config:** per-type codecs (`int64Codec`, `stringCodec`, etc.), `base64Codec`, `ptrSize`.
- **Integration/deps:** Main fast path for primitive decode/encode.
- **Risks/study notes:** `[]byte` accepts either base64 string or numeric array; mixed-format tolerance may hide schema issues.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_optional.go`
- **Purpose:** Pointer/optional/reference wrappers for codecs.
- **Key symbols/config:** `OptionalDecoder/Encoder`, `dereference*`, `reference*`.
- **Integration/deps:** Used for pointer fields, embedded pointers, and marshaler pointer adaptation.
- **Risks/study notes:** Allocation-on-demand semantics can differ from caller expectations about nil preservation.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_slice.go`
- **Purpose:** Slice codec implementations.
- **Key symbols/config:** `sliceDecoder`, `sliceEncoder`, nil vs empty array distinctions.
- **Integration/deps:** Standard kind-based codec path.
- **Risks/study notes:** Growth during decode can amplify allocations on very large arrays.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_struct_decoder.go`
- **Purpose:** Struct decoding engine, including specialized hash-switch decoders for small field counts.
- **Key symbols/config:** `generalStructDecoder`, `oneField...tenFieldsStructDecoder`, unknown-field mode.
- **Integration/deps:** Built from descriptors in `reflect_extension.go` and object hash reader.
- **Risks/study notes:** Large generated switch matrix increases maintenance complexity; collision handling falls back to general decoder only in certain paths.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/reflect_struct_encoder.go`
- **Purpose:** Struct encoding, tag conflict resolution, `omitempty` and string-mode encoding.
- **Key symbols/config:** `structEncoder`, `structFieldEncoder`, `resolveConflictBinding`.
- **Integration/deps:** Uses descriptors/extensions and field encoders.
- **Risks/study notes:** Embedded-field conflict rules are nuanced; behavior can differ from user intuition in deep embedding/tag collisions.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/stream.go`
- **Purpose:** Core output stream writer with internal buffer and JSON token writers.
- **Key symbols/config:** `Stream`, `Flush`, object/array write helpers, indentation handling.
- **Integration/deps:** Backing writer for all encoders and adapter `Encoder`.
- **Risks/study notes:** Error is sticky in stream state; direct `WriteRaw` can bypass escaping safety.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/stream_float.go`
- **Purpose:** Float serialization including lossy fast modes.
- **Key symbols/config:** `WriteFloat32/64`, `WriteFloat32Lossy/64Lossy`, `pow10`.
- **Integration/deps:** Activated via config extension (`MarshalFloatWith6Digits`).
- **Risks/study notes:** Lossy mode intentionally drops precision; NaN/Inf are rejected with error.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/stream_int.go`
- **Purpose:** High-performance integer serialization using precomputed digit table.
- **Key symbols/config:** `digits` lookup, `WriteUint*`/`WriteInt*`.
- **Integration/deps:** Used by native numeric encoders and float lossy helpers.
- **Risks/study notes:** Highly optimized arithmetic code is harder to audit for edge-case correctness.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/stream_str.go`
- **Purpose:** String serialization with optional HTML escaping.
- **Key symbols/config:** `htmlSafeSet`, `safeSet`, `WriteString`, `WriteStringWithHTMLEscaped`.
- **Integration/deps:** Hooked by default or via config extension.
- **Risks/study notes:** Different escaping modes affect security surface when embedding JSON in HTML/JS contexts.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/json-iterator/go/test.sh`
- **Purpose:** Aggregates per-package coverage into a single `coverage.txt`.
- **Key symbols/config:** loops `go list ./... | grep -v vendor`, `go test -coverpkg=github.com/json-iterator/go`.
- **Integration/deps:** Called by Travis; output consumed by Codecov upload.
- **Risks/study notes:** Legacy shell approach can double-count/over-aggregate coverage and depends on GOPATH-era package behavior.

