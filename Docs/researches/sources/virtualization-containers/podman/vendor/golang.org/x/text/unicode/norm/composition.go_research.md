# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-035899-d62457943475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/composition.go`
- **Purpose:** Core segment buffer and normalization mechanics: canonical ordering, decomposition insertion, optional recomposition, stream-safe CGJ insertion, and Hangul algorithmic decompose/recompose.
- **Important symbols/config:** `maxNonStarters=30`, `maxBufferSize`, `maxByteBufferSize`, `streamSafe` (`ssSuccess`, `ssStarter`, `ssOverflow`), `GraphemeJoiner`, `reorderBuffer` (`rune[]`, `byte[]`, `nrune`, `nbyte`, `flushF`), Hangul constants (`hangulBase`, `jamo*`).
- **Dependencies:** `Properties`/`formInfo` from `forminfo.go`, `input` abstraction from `input.go`, UTF-8 encode/decode, recomposition map (`recompMapOnce`, `buildRecompMap`, `combine`) defined across package.
- **Integration role:** Used by iterators and API paths (`Append`, `Transform`, readers/writers) as the mutable normalization engine; all segment-level normalization funnels through this buffer.
- **Risks:** `insertUnsafe` requires caller-enforced capacity/segment safety; panic if `streamSafe` not reset correctly; subtle ordering/blocking logic in `compose`/`combineHangul`; comment notes compose should handle only one segment.
- **Study notes:** Trace `insertFlush` → `insertDecomposed`/`insertSingle` → `insertOrdered` → `compose` → `flushCopy`; stream-safe policy intentionally treats some “starters” with nonzero `nLead` as non-starters to avoid overflow edge cases.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/forminfo.go`
- **Purpose:** Decodes trie/table payload into runtime `Properties`, defines per-form dispatch (`NFC/NFD/NFKC/NFKD`), and exposes boundary/quick-check metadata helpers.
- **Important symbols/config:** `Properties` fields (`ccc`, `tccc`, `nLead`, `flags`, `index`), `qcInfo` bit packing, `formTable` wiring, `compInfo` parser, `combine` and `buildRecompMap`.
- **Dependencies:** Generated tables/sentinels (`decomps`, `ccc`, `firstCCC`, `firstMulti`, etc.) and tries (`nfcData`, `nfkcData`) from package-generated sources.
- **Integration role:** Every normalization decision (quick span, boundaries, decomposition presence, CCC values, recomposition eligibility) depends on these decoded properties.
- **Risks:** Correctness tightly coupled to packed table format invariants; `combine` panics if recomposition map not pre-built; special “starter with nLead” rewrite in `compInfo` is subtle and easy to regress.
- **Study notes:** Key mental model is two value formats (`v>=0x8000` no decomposition vs index into `decomps`); qc bits drive both fast-path skipping and compose/decompose decisions.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/input.go`
- **Purpose:** Unifies string/byte input handling to avoid duplicating normalization logic for `[]byte` and `string`.
- **Important symbols/config:** `input{str,bytes}`, setters (`setBytes`, `setString`), ASCII/continuation scanners, slice copy/append helpers, trie lookups (`charinfoNFC/NFKC`), Hangul probe (`hangul`).
- **Dependencies:** UTF-8 helpers and trie accessors (`nfcData`, `nfkcData`); Hangul range predicates from `composition.go`.
- **Integration role:** Plumbing layer used by iterators, append/transform paths, and buffer insertion to keep one normalization algorithm for both source types.
- **Risks:** Branch-on-storage pattern is pervasive; any divergence between string and byte branches can create inconsistent behavior; `hangul` guards on exact 3-byte decode to reject malformed sequences.
- **Study notes:** Useful for performance study: this file isolates data-source polymorphism without interfaces/allocations.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/iter.go`
- **Purpose:** Segment iterator API (`Iter`) that emits normalized chunks incrementally for chosen form.
- **Important symbols/config:** `Iter` state (`p`, `info`, `next`, `asciiF`, `multiSeg`), dispatch funcs (`nextDecomposed`, `nextComposed`, `nextMulti`, `nextMultiNorm`, `nextCGJ*`, `nextHangul`), `MaxSegmentSize`.
- **Dependencies:** `reorderBuffer`, `Properties`, `formInfo.nextMain`, stream-safe state transitions, Hangul decomposition path.
- **Integration role:** Public incremental consumption path; reuses same normalization core as full-buffer APIs but with per-segment output and `Seek` support.
- **Risks:** Complex state machine transitions (`next` func pointer switching); `goto doNorm` branches make control flow dense; handling of illegal UTF-8 and multi-segment decompositions is correctness-sensitive.
- **Study notes:** Compare fast path in `nextComposed`/`nextDecomposed` (quick copy) vs fallback `doNorm*` (buffered reorder/compose) to understand performance profile.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/normalize.go`
- **Purpose:** Main public normalization APIs (`Bytes`, `String`, `Append`, `IsNormal`, boundary queries, span methods) and shared normalization pipeline helpers.
- **Important symbols/config:** `Form` enum, `quickSpan` fast path, `decomposeSegment`, `doAppend`/`doAppendInner`, boundary methods (`FirstBoundary`, `NextBoundary`, `LastBoundary`), `patchTail`.
- **Dependencies:** `formTable`, `reorderBuffer`, `input`, `transform` package errors, UTF-8 parsing utilities.
- **Integration role:** Central orchestration layer connecting per-form metadata and segment engine to user-facing APIs and streaming compatibility behavior.
- **Risks:** `quickSpan` boundary semantics with `atEOF` are subtle; comments acknowledge mismatch questions (`streamSafe` vs `BoundaryBefore`); behavior with malformed UTF-8 is defensive but complex (`patchTail`, `lastRuneStart` logic).
- **Study notes:** `quickSpan` is the key optimization gate; most high-level APIs first attempt span/copy before invoking full decomposition/recomposition.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/readwriter.go`
- **Purpose:** Streaming `io.Writer` and `io.Reader` wrappers that normalize across chunk boundaries.
- **Important symbols/config:** `normWriter`/`normReader`, fixed `chunk=4000`, boundary-based flush (`lastBoundary`) to keep incomplete segments buffered.
- **Dependencies:** `doAppend` pipeline and `lastBoundary` from `normalize.go`; `io` interfaces.
- **Integration role:** Adapts normalization core for incremental I/O without requiring callers to buffer full input.
- **Risks:** Throughput and latency depend on boundary frequency; partial UTF-8 and open segments require careful carryover; write/read loops must preserve buffered tail correctly.
- **Study notes:** Writer flushes only complete-prefix boundaries; Reader mirrors this by exposing only up to `lastBoundary` unless EOF.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/transform.go`
- **Purpose:** Implements `transform.Transformer` interface for normalization in transform pipelines.
- **Important symbols/config:** `Transform`, internal `transform`, `flushTransform`, error mapping via `errs` (`ErrShortDst`, `ErrShortSrc`), quick-span precheck before full segment work.
- **Dependencies:** `golang.org/x/text/transform`, `reorderBuffer`/`decomposeSegment`/`quickSpan`.
- **Integration role:** Enables composition with other `transform`-based text processing components while preserving normalization semantics.
- **Risks:** Destination-size coupling can force partial progress; correctness depends on exact `nDst/nSrc` accounting around quick-span and fallback loops.
- **Study notes:** It intentionally caps source considered by `len(dst)` in front path to guarantee bounded writes, then falls back to segment decomposition when needed.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/unicode/norm/trie.go`
- **Purpose:** Lookup helper for sparse trie blocks that back NFC/NFKC property retrieval.
- **Important symbols/config:** `valueRange`, `sparseBlocks{values,offset}`, globals `nfcSparse`, `nfkcSparse`, trie roots `nfcData`, `nfkcData`, `lookup` binary search and stride math.
- **Dependencies:** Generated arrays (`nfcSparseValues`, `nfcSparseOffset`, etc.) and trie constructors (`newNfcTrie`, `newNfkcTrie`) from generated package files.
- **Integration role:** Low-level data-access foundation for `charinfoNFC/NFKC` and therefore all property decoding in normalization.
- **Risks:** Any mismatch between packed table format and `lookup` interpretation breaks normalization globally; zero return used as “no mapping/default” sentinel.
- **Study notes:** The lookup mixes table index indirection plus per-range stride interpolation; this is a compact-data/perf tradeoff typical of generated Unicode tries.

