# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-028142-0e3a562757f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/composition.go`

- **Purpose**: Core segment-level normalization engine. Manages canonical ordering, decomposition, optional recomposition, Hangul algorithmic handling, and stream-safe CGJ insertion.
- **Important symbols/config**:
  - `maxNonStarters=30`, `maxBufferSize=maxNonStarters+2`, `maxByteBufferSize=utf8.UTFMax*maxBufferSize`.
  - `streamSafe` + `ssState` (`ssSuccess`, `ssStarter`, `ssOverflow`) enforce Unicode stream-safe text constraints.
  - `GraphemeJoiner` (`U+034F`) inserted on overflow.
  - `reorderBuffer` stores rune metadata (`Properties`) plus UTF-8 bytes, then flushes normalized order.
  - Hangul constants and methods: `decomposeHangul`, `combineHangul`, `isHangul*`, `isJamoVT`.
- **Dependencies**:
  - `Properties`/`formInfo` from `forminfo.go`.
  - UTF-8 primitives from `unicode/utf8`.
  - Recomposition map via `combine` (built in `forminfo.go`).
  - Input abstraction from `input.go`.
- **Integration role**:
  - Used by iterator, append/normalize, and transform paths as the mutable working buffer.
  - `compose()` is used only for composing forms (NFC/NFKC), while decomposing forms use ordering/flush only.
- **Risks/edge cases**:
  - `insertUnsafe` assumes caller ensured capacity and segment correctness.
  - Panic if `streamSafe` state is not reset (`*ss > maxNonStarters`).
  - `compose()` explicitly warns it is for a single segment; alternating Hangul/non-Hangul handling is limited.
  - Relies on fixed-size internal buffers and `utf8.UTFMax` slot accounting (space-safe but subtle).
- **Study notes**:
  - Track how `nLeadingNonStarters`/`nTrailingNonStarters` in `Properties` drive `streamSafe`.
  - Follow `insertFlush` and `insertDecomposed` for boundary-triggered flush semantics.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/forminfo.go`

- **Purpose**: Defines per-rune normalization metadata (`Properties`) and per-form dispatch (`formInfo`), including packed trie/decomposition decoding logic.
- **Important symbols/config**:
  - `formTable` maps `NFC/NFD/NFKC/NFKD` to composing flag, compatibility flag, lookup function, and iterator strategy.
  - `qcInfo` bit packing controls quick-check and decomposition behavior.
  - `compInfo(v, sz)` decodes trie values into `Properties`, including decomposition header/CCC handling.
  - `buildRecompMap` + `combine(a,b)` provide recomposition pair lookup.
- **Dependencies**:
  - Data tables (`decomps`, `ccc`, `recompMapPacked`, `firstCCC*`, etc.) generated elsewhere.
  - `encoding/binary` for packed map decode.
  - `input` wrappers for byte/string trie access.
- **Integration role**:
  - Central metadata contract consumed by all normalization paths (`iter`, `normalize`, `composition`).
  - Quick checks (`isYesC`, `isYesD`, boundary predicates) gate fast paths and segmentation.
- **Risks/edge cases**:
  - Heavy reliance on encoded table invariants; incorrect table generation breaks normalization semantics.
  - `combine` panics if recomposition map not initialized by caller contract.
  - Special-case “starter with nLead” logic strips decomposition in `compInfo`; subtle correctness path.
- **Study notes**:
  - Keep the `qcInfo` bit meaning handy; many behaviors in other files are just interpretations of these bits.
  - Boundary behavior is intentionally unified across forms, not form-specific.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/input.go`

- **Purpose**: Lightweight abstraction for treating `string` and `[]byte` uniformly without duplicating normalization logic.
- **Important symbols/config**:
  - `input{str, bytes}` dual storage with mutually exclusive usage.
  - Methods for byte access/copy, ASCII/continuation skipping, trie lookup (`charinfoNFC/NFKC`), Hangul detection/decode.
- **Dependencies**:
  - `unicode/utf8`.
  - Trie globals `nfcData`, `nfkcData` and Hangul helpers in `composition.go`.
- **Integration role**:
  - Shared low-level adapter used by `reorderBuffer`, iterators, span checks, append/transform flows.
- **Risks/edge cases**:
  - `_byte` and slice ops assume valid indexing from callers.
  - `hangul` returns 0 unless exact 3-byte UTF-8 Hangul syllable sequence detected; malformed input falls through.
- **Study notes**:
  - This abstraction is a key performance simplifier; many fast paths branch once on `bytes==nil`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/iter.go`

- **Purpose**: Streaming segment iterator API (`Iter`) that yields normalized chunks while preserving boundary semantics.
- **Important symbols/config**:
  - `Iter` state: `reorderBuffer`, small temp `buf`, saved `info`, strategy function pointers (`next`, `asciiF`), source position, `multiSeg`.
  - Per-mode engines: `nextDecomposed` (NFD/NFKD), `nextComposed` (NFC/NFKC), plus helpers (`nextMulti*`, `nextHangul`, `nextCGJ*`).
  - `MaxSegmentSize` exported from internal buffer sizing.
- **Dependencies**:
  - `reorderBuffer`/`streamSafe` from `composition.go`.
  - `Properties`/form dispatch from `forminfo.go`.
  - UTF-8 utilities.
- **Integration role**:
  - Provides pull-based normalization for callers needing incremental processing and seekable iteration.
  - Encapsulates transitions between fast-copy, decomposition, reorder, recomposition, and CGJ overflow handling.
- **Risks/edge cases**:
  - Multiple complex control-flow branches (`goto doNorm`, mode switches) are correctness-sensitive.
  - Behavior with illegal UTF-8 is intentionally byte-preserving in places; tricky to reason about.
  - `Seek` requires caller to provide valid segment boundary.
- **Study notes**:
  - Compare `nextDecomposed` vs `nextComposed`: both detect stream-safe overflow, but only composed path runs recomposition.
  - `multiSegment()` decomposition handling is a special path worth targeted tests.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/normalize.go`

- **Purpose**: Public normalization API (`Bytes`, `String`, `Append`, `IsNormal`, boundary queries) and core shared algorithms (`quickSpan`, `decomposeSegment`, boundary backtracking).
- **Important symbols/config**:
  - `Form` enum (`NFC`, `NFD`, `NFKC`, `NFKD`).
  - Fast-path strategy: `quickSpan` first, then `reorderBuffer` fallback.
  - Boundary helpers: `FirstBoundary`, `NextBoundary`, `LastBoundary`, `decomposeToLastBoundary`.
  - Merge repair logic: `patchTail` for illegal UTF-8 continuation cases.
- **Dependencies**:
  - `transform` package error contracts (`ErrShortDst`, `ErrShortSrc`, `ErrEndOfSpan`).
  - All internal primitives: `input`, `formInfo`, `reorderBuffer`, stream-safe logic.
- **Integration role**:
  - Main entry point for most consumers; also backing logic for read/write wrappers and transformer interface.
- **Risks/edge cases**:
  - Undefined behavior note when appending to not-correctly-normalized strings in overflow scenarios.
  - Boundary detection with malformed UTF-8 is defensive but non-trivial.
  - `quickSpan` intentionally may not return maximal span.
- **Study notes**:
  - `decomposeSegment` is the central “consume one normalization segment” routine reused across APIs.
  - Understand `atEOF` behavior; it materially changes handling of incomplete UTF-8 tails.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/readwriter.go`

- **Purpose**: `io.Reader`/`io.WriteCloser` adapters that normalize streams incrementally across chunk boundaries.
- **Important symbols/config**:
  - `normWriter.Write`: normalizes in `chunk=4000` pieces, flushes only up to `lastBoundary`, retains tail.
  - `normWriter.Close`: forces buffered tail write.
  - `normReader.Read`: reads chunks, normalizes to `outbuf`, exposes only complete boundary prefix unless EOF.
- **Dependencies**:
  - `io` package.
  - `doAppend`, `lastBoundary`, `reorderBuffer`.
- **Integration role**:
  - Bridges normalization with standard stream I/O while preserving cross-write/read normalization correctness.
- **Risks/edge cases**:
  - Buffer growth management depends on repeated boundary extraction; malformed/incomplete UTF-8 tails can defer output.
  - `Close` must be called on writer to flush pending boundary-fragment bytes.
- **Study notes**:
  - Boundary-aware buffering is the key design; normalization cannot be safely emitted byte-for-byte per input chunk.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/transform.go`

- **Purpose**: Implements `transform.Transformer` interface for normalization pipelines.
- **Important symbols/config**:
  - `Form.Transform` uses capped quick-span pass then falls back to internal `transform`.
  - `flushTransform` enforces full-segment fit into `dst`.
  - Error mapping via `errs` with internal negative insert/decompose codes.
- **Dependencies**:
  - `golang.org/x/text/transform`.
  - `reorderBuffer`, `decomposeSegment`, `quickSpan`.
- **Integration role**:
  - Plug-in normalization stage for transform chains; aligns behavior with other API paths.
- **Risks/edge cases**:
  - Progress depends on caller handling `ErrShortDst`/`ErrShortSrc` correctly.
  - Internal loop mixes segment decomposition and quick-span copying; off-by-one mistakes would be severe (code appears defensive).
- **Study notes**:
  - This path is optimized for partial buffers and repeated calls; compare semantics with `Append` for streaming behavior.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/text/unicode/norm/trie.go`

- **Purpose**: Trie/sparse-block lookup substrate for normalization property tables (NFC and NFKC variants).
- **Important symbols/config**:
  - `valueRange` encodes compact range + arithmetic stride.
  - `sparseBlocks.lookup` performs binary search over ranges in a block, returning expanded value or 0.
  - Globals: `nfcSparse`, `nfkcSparse`, `nfcData`, `nfkcData`.
- **Dependencies**:
  - Generated arrays (`nfcSparseValues`, offsets, trie constructors `newNfcTrie/newNfkcTrie`).
- **Integration role**:
  - Fundamental data lookup layer behind `charinfoNFC/NFKC` and thus all normalization decisions.
- **Risks/edge cases**:
  - Correctness depends entirely on generated table structure and sorted ranges.
  - Returning 0 for misses is semantically meaningful (default/inert-like path), so generation errors can silently skew behavior.
- **Study notes**:
  - This is performance-critical infrastructure; most algorithm complexity elsewhere assumes these lookups are cheap and stable.

