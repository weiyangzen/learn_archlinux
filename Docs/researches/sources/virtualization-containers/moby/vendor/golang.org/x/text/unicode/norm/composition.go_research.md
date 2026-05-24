# Research: sources/virtualization-containers/moby/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-034345-1d93c59db210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `composition.go`
- **Purpose:** Core segment normalization engine: stream-safety enforcement (CGJ insertion), canonical reordering by CCC, decomposition insertion, and recomposition (including algorithmic Hangul handling).
- **Important symbols/config:**
  - `maxNonStarters=30`, `maxBufferSize=maxNonStarters+2`, `maxByteBufferSize=utf8.UTFMax*maxBufferSize`.
  - `streamSafe` + `ssState` (`ssSuccess`, `ssStarter`, `ssOverflow`) govern segment boundaries and overflow handling.
  - `reorderBuffer` stores per-rune `Properties` plus UTF-8 bytes and supports `insert*`, `flush*`, `compose`.
  - `GraphemeJoiner = "\u034F"` inserted on non-starter overflow.
  - Hangul constants (`hangulBase`, Jamo ranges/counts) and helpers (`decomposeHangul`, `combineHangul`).
- **Dependencies:** `unicode/utf8`; heavy use of `Properties`, `formInfo`, decomposition tables, and recomposition map (`combine`, `recompMapOnce.Do(buildRecompMap)`).
- **Integration role:** Called by iterator, append/transform, and streaming reader/writer paths to normalize one segment at a time; `reorderBuffer` is the shared mutable core across APIs.
- **Risks:** Stateful correctness is fragile (`streamSafe` must be reset appropriately; panics if misused), fixed-size buffer assumptions rely on Unicode invariants, and Hangul/non-Hangul compose-mode switching is subtle.
- **Study notes:** Track the segment lifecycle: `insert -> (reorder) -> compose? -> flush`; understand why starters with non-zero `nLead` are treated conservatively for stream-safety.

### `forminfo.go`
- **Purpose:** Defines normalization property model (`Properties`) and form dispatch (`formInfo` / `formTable`) over compact trie/decomposition encodings.
- **Important symbols/config:**
  - Packed metadata: `qcInfo`, header masks (`qcInfoMask`, `headerLenMask`, `headerFlagsMask`).
  - `formTable` maps `{NFC,NFD,NFKC,NFKD}` to composing/compatibility flags and lookup/iteration strategy.
  - `Properties` methods: boundary detection, quick-check predicates (`isYesC`, `isYesD`), CCC access, decomposition extraction.
  - `compInfo` decodes trie entries into runtime `Properties`.
  - Recomposition support via `buildRecompMap` and `combine(a,b)`.
- **Dependencies:** `encoding/binary`; generated tables (`decomps`, `ccc`, `firstCCC*`, packed recomposition data).
- **Integration role:** Central semantic layer used by all traversal/normalization code; isolates table encoding details from runtime algorithms.
- **Risks:** Bit-packing contracts are tight; mistakes in table generation or boundary decoding can silently corrupt normalization behavior.
- **Study notes:** Read top-of-file encoding comment alongside `compInfo`; that mapping explains most downstream branching behavior.

### `input.go`
- **Purpose:** Lightweight abstraction over `[]byte` vs `string` input without duplicating normalization logic.
- **Important symbols/config:**
  - `input{str,bytes}` union-like struct.
  - Dual-path helpers: `skipASCII`, `skipContinuationBytes`, `appendSlice`, `copySlice`.
  - Trie lookup bridges: `charinfoNFC`, `charinfoNFKC`.
  - Fast Hangul probe/decoder: `hangul(p)` guarded by `isHangul`/`isHangulString`.
- **Dependencies:** `unicode/utf8`, trie data (`nfcData`, `nfkcData`), Hangul helpers from `composition.go`.
- **Integration role:** Used pervasively by quick-span, iterator, append, and transform flows to keep code generic and allocation-light.
- **Risks:** Any divergence between string/byte branches can create inconsistent normalization results.
- **Study notes:** This file is performance plumbing; correctness depends on branch parity rather than complex algorithms.

### `iter.go`
- **Purpose:** Segment iterator API (`Iter`) that yields normalized chunks incrementally for each form.
- **Important symbols/config:**
  - `Iter` fields: `reorderBuffer`, scratch `buf`, saved `info`, strategy funcs (`next`, `asciiF`), position state, `multiSeg`.
  - Fast paths: `nextASCIIBytes`/`nextASCIIString`, `nextHangul`.
  - Form-specific engines: `nextDecomposed` (NFD/NFKD), `nextComposed` (NFC/NFKC), plus CGJ overflow handlers.
  - Multi-segment decomposition handling: `nextMulti`, `nextMultiNorm`.
- **Dependencies:** `fmt`, `unicode/utf8`; `formInfo`, `Properties`, `reorderBuffer`, stream-safe logic, Hangul decomposition/composition.
- **Integration role:** Public incremental normalization primitive; drives boundary-aware processing without normalizing whole inputs at once.
- **Risks:** Complex state-machine transitions (`next` function swapping, `multiSeg`, overflow paths) are hard to reason about and regression-prone.
- **Study notes:** Follow one path end-to-end (ASCII fast path, then normalization fallback) to build mental model before reading all branches.

### `normalize.go`
- **Purpose:** High-level normalization APIs (`Bytes`, `String`, `Append*`, `IsNormal*`, boundary queries) plus segment decomposition helpers.
- **Important symbols/config:**
  - `Form` enum: `NFC`, `NFD`, `NFKC`, `NFKD`.
  - Quick-check first strategy: `quickSpan` used heavily to avoid full normalization work.
  - Merge/patch logic: `patchTail`, `decomposeToLastBoundary` for safe append with possibly incomplete/illegal UTF-8 tails.
  - Boundary scanners: `FirstBoundary`, `NextBoundary`, `LastBoundary`.
  - Core segment worker: `decomposeSegment`.
- **Dependencies:** `unicode/utf8`, `golang.org/x/text/transform`; relies on most internals (`formTable`, `reorderBuffer`, `streamSafe`, `Properties`).
- **Integration role:** Main external API surface and shared utility layer for transformer, reader/writer, and append semantics.
- **Risks:** Handling malformed UTF-8 and atEOF semantics is subtle; comment notes some behaviors are undefined for improperly normalized append targets.
- **Study notes:** `quickSpan` is the optimization keystone; understanding its `ok` and boundary behavior explains performance characteristics of all top-level methods.

### `readwriter.go`
- **Purpose:** Streaming I/O adapters implementing normalization on `io.Writer`/`io.Reader`.
- **Important symbols/config:**
  - `normWriter.Write`: chunked processing (`chunk=4000`), normalize into buffer, flush only up to `lastBoundary`.
  - `normWriter.Close`: flushes buffered tail.
  - `normReader.Read`: incremental input read, normalize into `outbuf`, return complete boundary-safe prefix.
- **Dependencies:** `io`; uses `doAppend`, `lastBoundary`, and `reorderBuffer` state.
- **Integration role:** Bridges normalization engine to streaming pipelines while preserving boundary correctness across call boundaries.
- **Risks:** Backpressure and partial-write/read correctness rely on precise buffer slicing; boundary miscalc would split combining sequences.
- **Study notes:** Both reader and writer depend on “normalize then cut at last safe boundary” pattern; this is the key invariant.

### `transform.go`
- **Purpose:** Implements `transform.Transformer` interface for normalization with short-src/dst signaling.
- **Important symbols/config:**
  - `Form.Transform`: quick-span shortcut first, fallback to internal `transform`.
  - `flushTransform`: ensures segment fully fits destination or reports short dst.
  - `errs` maps internal negative insert/decompose codes to `transform` errors.
  - Internal `transform`: alternating `decomposeSegment` and quick-span copy loops.
- **Dependencies:** `unicode/utf8`, `golang.org/x/text/transform`; reuses `reorderBuffer` and `quickSpan`.
- **Integration role:** Standard Go text-transform pipeline compatibility layer.
- **Risks:** Correct `ErrShortDst`/`ErrShortSrc` propagation is subtle; callers depend on these contracts for retry/progress.
- **Study notes:** Compare this flow to `Append` logic; both share segment decomposition but differ in destination-capacity error handling.

### `trie.go`
- **Purpose:** Sparse trie block lookup helper for normalization property tables.
- **Important symbols/config:**
  - `valueRange`, `sparseBlocks{values,offset}` encode compressed lookup ranges.
  - Global table wrappers: `nfcSparse`, `nfkcSparse`, and top-level tries `nfcData`, `nfkcData`.
  - `(*sparseBlocks).lookup`: binary search over value ranges with stride computation.
- **Dependencies:** Generated tables (`nfcSparseValues`, `nfcSparseOffset`, etc.) and constructors (`newNfcTrie`, `newNfkcTrie`).
- **Integration role:** Low-level property retrieval backend used by `input.charinfo*` and all higher normalization logic.
- **Risks:** Table/index integrity is critical; off-by-one or malformed ranges would globally corrupt rune property decoding.
- **Study notes:** This file is data-structure infrastructure; pair it with generated trie code to understand full lookup path.

