# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-035070-3e3c450e1637`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `composition.go`
**Purpose**
Implements core normalization mechanics: stream-safe segmentation (CGJ insertion), per-segment reorder/decompose/compose buffering, and Hangul algorithmic decomposition/recomposition.

**Important symbols/config**
- `maxNonStarters=30`, `maxBufferSize`, `maxByteBufferSize`: enforce UAX15 stream-safe limits and bound internal buffers.
- `streamSafe` + `ssState` (`ssSuccess`, `ssStarter`, `ssOverflow`): tracks non-starter runs and boundary/overflow outcomes.
- `reorderBuffer`: central mutable state for rune properties + UTF-8 bytes, with flush hooks.
- `GraphemeJoiner = "\u034F"`: inserted on overflow.
- Hangul constants (`hangulBase`, `jamo*`, counts) and helpers (`decomposeHangul`, `combineHangul`).
- `compose()`: canonical recomposition using `combine` map + blocking rule.

**Dependencies**
- `unicode/utf8`.
- `Properties`, `formInfo`, `input`, recomposition map (`recompMapOnce`, `combine`) from sibling files.

**Integration role**
- Used by high-level APIs (`normalize.go`, `iter.go`, `transform.go`, `readwriter.go`) to normalize segments safely and consistently across NFC/NFD/NFKC/NFKD.

**Risks**
- Panics if `streamSafe` state is misused (`> maxNonStarters` without reset).
- Fixed-size internal arrays rely on upstream invariants; misuse of “unsafe” insert paths can overflow logically.
- Correctness depends on generated tables and nuanced CCC/blocking behavior.

**Study notes**
- Read `insertFlush`/`insertUnsafe` and `compose` together to understand full segment lifecycle.
- Hangul path bypasses tables; compare algorithmic branch vs table-based decomposition.

---

## `forminfo.go`
**Purpose**
Defines form-specific lookup plumbing and `Properties` decoding from compact trie/decomposition table encodings.

**Important symbols/config**
- `Properties`: per-rune normalization metadata (`ccc`, `tccc`, `nLead`, `flags`, `index`).
- `formInfo` + `formTable`: binds each form to composing/decomposing behavior and lookup functions.
- `qcInfo` bit packing (`combinesForward`, NFC/NFD quick-check bits, trailing non-starters).
- `compInfo(v, sz)`: key decoder of trie/decomposition encodings.
- `buildRecompMap` / `combine(a,b)`: recomposition map construction and lookup.

**Dependencies**
- `encoding/binary`.
- Generated tables/constants (`decomps`, `ccc`, `firstCCC*`, `recompMapPacked`, `nfcData`, `nfkcData`).

**Integration role**
- Supplies all other modules with canonical per-rune properties and form behavior switches.

**Risks**
- Heavy reliance on packed-table invariants; corruption/regeneration mismatch breaks correctness subtly.
- `combine` panics if caller forgets one-time map init.

**Study notes**
- Keep the top-of-file encoding comment nearby while reading `compInfo`.
- Boundary semantics intentionally unified across forms (important API design detail).

---

## `input.go`
**Purpose**
Provides a lightweight abstraction over `[]byte` vs `string` input without duplicating normalization logic.

**Important symbols/config**
- `input{str,bytes}` dual representation.
- `skipASCII`, `skipContinuationBytes`, slice copy/append helpers.
- `charinfoNFC` / `charinfoNFKC`: trie lookup dispatch.
- `hangul(p)` fast-path precheck + decode.

**Dependencies**
- `unicode/utf8`.
- `nfcData`/`nfkcData`, Hangul helpers from `composition.go`.

**Integration role**
- Used everywhere to keep core algorithms source-type agnostic and minimize branching duplication.

**Risks**
- Indexing assumes callers provide valid ranges.
- `hangul` correctness depends on precheck + exact 3-byte UTF-8 size constraint.

**Study notes**
- This file is performance plumbing; small branch choices here affect all normalization paths.

---

## `iter.go`
**Purpose**
Implements streaming segment iterator (`Iter`) that yields normalized chunks incrementally for each form.

**Important symbols/config**
- `Iter` fields: `rb`, `info`, `next` state machine function pointer, `multiSeg` handling.
- Entry points: `Init`, `InitString`, `Seek`, `Next`, `Done`, `Pos`.
- Stateful next functions: `nextComposed`, `nextDecomposed`, `nextMulti`, `nextMultiNorm`, `nextCGJ*`, `nextASCII*`, `nextHangul`.
- `MaxSegmentSize` exported from internal buffer bound.

**Dependencies**
- `fmt`, `unicode/utf8`.
- `reorderBuffer`, `Properties`, Hangul helpers, and form-specific lookup/quick-check behavior.

**Integration role**
- Exposes incremental normalization API; bridges low-level segment logic to consumer-facing iteration.

**Risks**
- Complex state transitions (`next` function swapping) are error-prone.
- Multi-segment decomposition handling is subtle; incorrect transitions can duplicate/drop bytes.
- Illegal UTF-8 fallback behavior must remain consistent with other APIs.

**Study notes**
- Trace one NFC and one NFD path end-to-end through `Next()`.
- Focus on transitions into `doNorm*` labels; these mark quick-path to slow-path fallbacks.

---

## `normalize.go`
**Purpose**
Defines main public normalization APIs (`Bytes`, `String`, `Append*`, `IsNormal*`, boundary/span queries) and shared segment decomposition pipeline.

**Important symbols/config**
- `Form` enum: `NFC`, `NFD`, `NFKC`, `NFKD`.
- Fast path: `quickSpan`.
- Slow path core: `decomposeSegment`, `doAppend`, `doAppendInner`.
- Boundary APIs: `FirstBoundary`, `NextBoundary`, `LastBoundary`, `QuickSpan`, `Span*`.
- Merge/ill-formed UTF-8 handling: `patchTail`, `decomposeToLastBoundary`.

**Dependencies**
- `unicode/utf8`, `golang.org/x/text/transform`.
- Core internals from `composition.go`, `forminfo.go`, `input.go`.

**Integration role**
- Central orchestration layer; most external callers interact through this file’s methods.

**Risks**
- Boundary semantics under `atEOF` and ill-formed UTF-8 are nuanced and easy to regress.
- Comments explicitly note undefined behavior when appending to non-normalized strings in overflow scenarios.
- Performance/correctness balance depends on `quickSpan` being conservative but effective.

**Study notes**
- Understand `quickSpan` contract first, then `decomposeSegment`.
- `patchTail` is a key edge-case fix for malformed UTF-8 + segment merging.

---

## `readwriter.go`
**Purpose**
Adapts normalization to `io.Writer`/`io.Reader` with buffering across chunk boundaries.

**Important symbols/config**
- `normWriter.Write`: normalizes chunked input (`chunk=4000`), flushes only up to `lastBoundary`.
- `normWriter.Close`: flushes remainder.
- `normReader.Read`: refills input buffer, normalizes, exposes only complete-boundary prefix unless EOF.
- Constructors: `Form.Writer`, `Form.Reader`.

**Dependencies**
- `io`.
- `doAppend`, `lastBoundary`, `reorderBuffer`.

**Integration role**
- Stream-safe integration point for pipelines where data arrives in arbitrary chunk sizes.

**Risks**
- Boundary detection failure (`-1`) defers output, increasing buffering.
- Correctness depends on stable `lastBoundary` under malformed/partial UTF-8.
- No explicit synchronization; not safe for concurrent use without external locking.

**Study notes**
- Compare read vs write buffering strategy; both rely on same boundary primitive but opposite data flow.

---

## `transform.go`
**Purpose**
Implements `transform.Transformer` interface for normalization with short dst/src signaling.

**Important symbols/config**
- `Form.Transform`: quick-span first, then fallback to internal `transform`.
- `flushTransform`: requires full segment fit in `dst`; otherwise signals short destination.
- `errs` maps internal negative insert codes to `transform` errors.
- `Form.transform`: iterative segment normalization + quick-span copying.

**Dependencies**
- `unicode/utf8`, `golang.org/x/text/transform`.
- `reorderBuffer`, `decomposeSegment`, `quickSpan`.

**Integration role**
- Standard transformer adapter for chaining with other `x/text/transform` components.

**Risks**
- Progress guarantees depend on caller respecting buffer sizing guidance (`MaxSegmentSize`).
- Error signaling (`ErrShortDst` vs `ErrShortSrc`) is subtle and compatibility-sensitive.

**Study notes**
- Follow `nDst`/`nSrc` accounting carefully; correctness here is mostly offset bookkeeping.

---

## `trie.go`
**Purpose**
Holds sparse trie block lookup structures used by NFC/NFKC property lookup tables.

**Important symbols/config**
- `valueRange`, `sparseBlocks`.
- Globals `nfcSparse`, `nfkcSparse`, `nfcData`, `nfkcData`.
- `(*sparseBlocks).lookup`: binary search over ranges and stride-based value reconstruction.

**Dependencies**
- Generated arrays (`nfcSparseValues`, `nfcSparseOffset`, `nfkcSparseValues`, `nfkcSparseOffset`) and constructors (`newNfcTrie`, `newNfkcTrie`).

**Integration role**
- Low-level property retrieval backbone for `lookupInfoNFC/NFKC` and all normalization decisions.

**Risks**
- Generated data/schema mismatch would silently corrupt normalization properties.
- Lookup assumes correctly ordered non-overlapping ranges.

**Study notes**
- Treat as data-structure kernel; real behavior is best understood alongside generated trie code/tables.

