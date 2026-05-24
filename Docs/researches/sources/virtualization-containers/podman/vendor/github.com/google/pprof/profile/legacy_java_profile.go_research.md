# Research: sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/legacy_java_profile.go

Source group: `group-035277-10c877b35c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/encode.go`
- **Purpose:** Implements protobuf-field-level encode/decode plumbing for `Profile` and nested message types (`ValueType`, `Sample`, `Mapping`, `Location`, `Line`, `Function`, internal `label`), including pre/post transformation between exported fields and encoded index-based fields.
- **Important symbols/config:**
  - `(*Profile).preEncode()` builds `stringTable`, converts strings/references to numeric IDs (`typeX`, `locationIDX`, etc.), sorts label keys for deterministic output.
  - `(*Profile).encode()` writes proto fields in canonical tag order.
  - `profileDecoder` maps field numbers to decode handlers; enforces `string_table[0] == ""`.
  - `(*Profile).postDecode()` resolves IDs back to pointers/strings, reconstructs labels/num labels, handles kernel mapping suffix extraction (`[kernel.kallsyms]_...`).
  - Helpers: `addString`, `getString`, `padStringArray`.
- **Dependencies:** Uses low-level encode/decode helpers from `proto.go` (`encodeMessage`, `decodeInt64s`, etc.) and core structs from `profile.go`.
- **Integration role:** Core bridge between in-memory model and wire format; required by `ParseUncompressed`, `Write`, `Copy`, merge/compact workflows that rely on serialize/deserialize correctness.
- **Risks:**
  - Mutating temporary `*X` fields/state means encode path is concurrency-sensitive (mitigated by `encodeMu` in `profile.go`).
  - Label reconstruction has nuanced behavior for mixed string/numeric labels; malformed string-table indexes trigger `errMalformed`.
  - Decoder assumptions (e.g., `TimeNanos` concat check) can reject concatenated/odd inputs.
- **Study notes:** Understand the lifecycle: `preEncode -> marshal -> postDecode`; many invariants (IDs, table index 0 empty, map/pointer remapping) are enforced here, not in proto helpers.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/filter.go`
- **Purpose:** Provides sample/tag/frame filtering operations using regex or tag predicates.
- **Important symbols/config:**
  - `FilterSamplesByName(focus, ignore, hide, show)` filters samples by location-name matches, and can strip lines/locations.
  - `ShowFrom(showFrom)` truncates call stacks to start at highest matching frame.
  - `FilterTagsByName(show, hide)` removes label keys.
  - `FilterSamplesByTag(focus, ignore TagMatch)` generic sample predicate filter.
  - Helpers: `matchesName`, `matchedLines`, `unmatchedLines`, `lastMatchedLineIndex`, `focusedAndNotIgnored`.
- **Dependencies:** `regexp`; depends on `Location.Line.Function` and `Mapping.File` symbolization state.
- **Integration role:** Used by higher-level pprof query/CLI flows to focus views, hide runtime frames, and reduce dataset size before aggregation/reporting.
- **Risks:**
  - In-place mutation of `Location.Line` and `Sample.Location` affects all consumers of the same profile object.
  - `show` and `hide` can fully remove sample locations; samples may be dropped unexpectedly if filters are aggressive.
  - Behavior depends on existing symbol data; unsymbolized profiles match less.
- **Study notes:** Distinguish semantics: `focus/ignore` decide sample retention; `hide/show` rewrite location lines; `ShowFrom` keeps suffix from matching point.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/index.go`
- **Purpose:** Resolves user-provided sample index selectors (numeric or name) to concrete sample-type index.
- **Important symbols/config:**
  - `SampleIndexByName(sampleIndex string)`:
    - empty input: uses `DefaultSampleType` else last sample type;
    - numeric input: bounds-checked index;
    - string input: exact `Type` match with legacy `inuse_` prefix compatibility.
  - `sampleTypes()` builds list for errors/help text.
- **Dependencies:** `strconv`, `strings`, `fmt`; `Profile.SampleType`/`DefaultSampleType`.
- **Integration role:** Normalizes CLI/API selection of which value column to analyze.
- **Risks:** Ambiguity if default type missing or stale; error messages depend on current sample-type order.
- **Study notes:** Legacy compatibility (`inuse_` stripping) is intentional for old pprof option names.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/legacy_java_profile.go`
- **Purpose:** Converts legacy Java profile formats (`heapz`, `contentionz`, Java `profilez` CPU) into modern `Profile`.
- **Important symbols/config:**
  - Regex parsers: `attributeRx`, `javaSampleRx`, `javaLocation*Rx`.
  - Entry points: `javaCPUProfile`, `parseJavaProfile`.
  - Parsing stages: `parseJavaHeader` -> `parseJavaSamples` -> `parseJavaLocations`.
  - Post-processing: `Aggregate(true,true,true,true,false,false)` strips raw addresses for better merge.
- **Dependencies:** `bytes`, `io`, `strconv`, `regexp`, `filepath`; uses shared helpers from `legacy_profile.go` (`parseCPUSamples`, `parseHexAddresses`, `scaleHeapSample`, remap methods).
- **Integration role:** Legacy-ingest path invoked by `parseLegacy` in `profile.go` when protobuf parse fails.
- **Risks:**
  - Parser is format-fragile and regex-driven; slight producer deviations may fail as `errUnrecognized`/malformed.
  - Heuristic function/file extraction from Java location lines can lose detail.
  - In contention mode, scaling by `Period` assumes header correctness.
- **Study notes:** Java profiles invert some sample fields versus other formats; code explicitly swaps values before conversion.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/legacy_profile.go`
- **Purpose:** Main legacy-format ingestion engine for multiple old profile text/binary formats (CPU/heap/contention/thread/go-count + maps).
- **Important symbols/config:**
  - Large regex set for each legacy grammar (`heapHeaderRE`, `threadStartRE`, `procMapsRE`, etc.).
  - Parsers: `parseCPU`, `cpuProfile`, `parseCPUSamples`, `parseHeap`, `parseContention`, `parseThread`, `parseGoCount`.
  - ID/mapping normalization: `remapLocationIDs`, `remapFunctionIDs`, `remapMappingIDs`.
  - Mapping parsing and cleanup: `ParseProcMaps`, `parseMappingEntry`, `isMemoryMapSentinel`, `removeLoggingInfo`.
  - Legacy frame pruning defaults: `addLegacyFrameInfo` with `allocRxStr`, `cpuProfilerRxStr`, `lockRxStr`.
- **Dependencies:** `bufio`, `bytes`, `math`, `regexp`, `strconv`; used by `parseLegacy` in `profile.go`.
- **Integration role:** Critical compatibility layer allowing old profiler outputs to enter the same `Profile` pipeline as proto profiles.
- **Risks:**
  - Heuristic address adjustments (`addr--`, duplicate-leaf cleanup, mapping fixes) can misattribute frames for unusual runtimes.
  - O(N*M) mapping remap may be expensive on large datasets.
  - Regex + scanner parsing can reject borderline-valid historical variants.
- **Study notes:** This file contains many correctness heuristics accumulated from real-world profile quirks; changing them can silently shift symbolization/aggregation results.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/merge.go`
- **Purpose:** Merges/compacts/normalizes profiles and aligns sample types for comparability.
- **Important symbols/config:**
  - `Merge(srcs)` with header compatibility checks and dedup via `profileMerger`.
  - `Compact()` is `Merge` of single profile for GC of unreferenced entities.
  - `Normalize(pb)` scales source values to base totals.
  - Keying/dedup strategy:
    - `sampleKey` includes mapped locations + sorted labels/numlabels/units.
    - `locationKey` normalizes by mapping start.
    - `mappingKey` normalizes by rounded size + offset + buildID/file.
    - `functionKey` by semantic identity fields.
  - Sample-type harmonization: `CompatibilizeSampleTypes`, `commonSampleTypes`.
- **Dependencies:** `encoding/binary`, `slices`, `sort`, `strconv`, `strings`; uses `Profile.ScaleN` from `profile.go`.
- **Integration role:** Central for diffing, aggregation across runs, and post-filter cleanup.
- **Risks:**
  - Dedup heuristics may collapse entries that are distinct in edge cases (e.g., sparse metadata).
  - Recursive re-merge to remove zero samples adds extra pass cost.
  - Compatibility is strict on sample/period types; callers must align first.
- **Study notes:** Merge behavior is associative with caveats (header combination and first-mapping handling); important for distributed/iterative merge pipelines.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/profile.go`
- **Purpose:** Defines core in-memory data model and top-level parse/serialize/validation/manipulation APIs.
- **Important symbols/config:**
  - Data model: `Profile`, `ValueType`, `Sample`, `Mapping`, `Location`, `Line`, `Function`.
  - Entry points: `Parse`, `ParseData`, `ParseUncompressed`; gzip auto-detection.
  - Legacy fallback: `parseLegacy` when protobuf parse fails with specific errors.
  - Serialization: `Write`, `WriteUncompressed`, `serialize` guarded by `encodeMu`.
  - Integrity/tools: `CheckValid`, `Aggregate`, `NumLabelUnits`, `Scale/ScaleN`, `Copy`, label setters/removers.
  - Mapping heuristics: `massageMappings`, `adjacent`, `Unsymbolizable`.
- **Dependencies:** `gzip`, `regexp`, `slices`, `time`, and helpers in other files (`proto.go`, `encode.go`, legacy parsers).
- **Integration role:** Public API surface of package; all higher-level consumers use this for loading, transforming, validating, and emitting profiles.
- **Risks:**
  - Many operations mutate in place; shared references across callers can lead to unintended side effects.
  - `ScaleN` drops all-zero samples, affecting counts/identity unless expected.
  - Mapping heuristics can alter ordering/IDs and influence merge/symbolization downstream.
- **Study notes:** `CheckValid` is strict and useful as a guardrail after custom transformations.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/proto.go`
- **Purpose:** Handwritten minimal protobuf encoder/decoder runtime used by profile messages (no generated code).
- **Important symbols/config:**
  - Interfaces: `message` (`decoder()`, `encode()`), `decoder` callback.
  - Encode path: `marshal`, varint helpers, packed repeated handling, `encodeMessage`.
  - Decode path: `unmarshal`, `decodeField`, `decodeMessage`, typed decoders (`decodeInt64s`, `decodeUint64s`, etc.).
  - `buffer` carries current field metadata and temp scratch (`tmp`, `tmpLines`).
- **Dependencies:** `errors`, `fmt`, `slices`; coupled with message impls in `encode.go`.
- **Integration role:** Serialization substrate for all read/write/copy operations in this package.
- **Risks:**
  - Limited protobuf feature set (no groups/message sets/has-bits); assumes schema behavior used by pprof.
  - Manual packed-field encode logic relies on in-place byte shuffling; correctness/perf sensitive.
  - Type mismatch and malformed varints fail hard; no recovery.
- **Study notes:** `decodeMessage` ignores unknown fields by design, preserving forward compatibility for extra fields.

## `sources/virtualization-containers/podman/vendor/github.com/google/pprof/profile/prune.go`
- **Purpose:** Removes uninteresting stack frames/segments from profiles via regex-based pruning.
- **Important symbols/config:**
  - Name simplification: `simplifyFunc` strips PPC leading dot and argument lists while preserving reserved names.
  - Pruning APIs:
    - `Prune(dropRx, keepRx)` removes matching nodes (and below).
    - `PruneFrom(dropRx)` removes only nodes below lowest matching node.
    - `RemoveUninteresting()` compiles and applies `DropFrames`/`KeepFrames`.
  - Cached regex decisions via `pruneCache` for performance.
- **Dependencies:** `regexp`, `slices`, `strings`; relies on `Profile.DropFrames/KeepFrames` (often populated by legacy parsers).
- **Integration role:** Cleanup stage before display/aggregation to suppress profiler/runtime artifacts.
- **Risks:**
  - Regex over-pruning can erase important user frames; stack direction logic is subtle.
  - Mutates `Location.Line` and `Sample.Location` in place, impacting downstream consumers.
  - Simplification heuristic may alter matching behavior for complex C++ signatures.
- **Study notes:** Understand stack traversal direction differences between `Prune` and `PruneFrom`; they intentionally produce different retained prefixes/suffixes.

