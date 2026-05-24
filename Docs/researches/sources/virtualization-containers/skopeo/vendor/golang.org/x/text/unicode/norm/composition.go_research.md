# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-037676-8721c831e0c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [composition.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/composition.go)
- **Purpose:** Core segment normalization engine: reordering by CCC, decomposition, optional recomposition, Hangul algorithmic handling, and stream-safe CGJ insertion.
- **Important symbols/config:** `maxNonStarters`/`maxBufferSize`/`maxByteBufferSize`; `streamSafe` with `ssSuccess|ssStarter|ssOverflow`; `reorderBuffer`; `insert*` paths; `compose`; `GraphemeJoiner`; Hangul constants and `decomposeHangul`/`combineHangul`.
- **Dependencies:** `unicode/utf8`; `Properties`/`formInfo`/table-backed decomposition metadata from other files.
- **Integration role:** Used by higher-level append/iter/transform paths to normalize one segment at a time while preserving boundaries and stream-safety.
- **Risks:** State misuse can panic (`streamSafe was not reset`); `insertUnsafe` requires caller-enforced capacity; composition is documented as single-segment only; Hangul and blocking logic are subtle and regression-prone.
- **Study notes:** Trace `insertFlush -> insertDecomposed/insertSingle -> insertOrdered -> doFlush -> compose`; then separately trace stream-safe overflow handling (`insertCGJ`).

## [forminfo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/forminfo.go)
- **Purpose:** Decodes trie/table normalization metadata into `Properties` and defines per-form dispatch behavior.
- **Important symbols/config:** `Properties` fields (`ccc`, `tccc`, `nLead`, `flags`, `index`); `qcInfo` bit layout; `formTable` mapping (`NFC/NFD/NFKC/NFKD`); `compInfo`; `combine` and `buildRecompMap`.
- **Dependencies:** `encoding/binary`; generated globals (`decomps`, `ccc`, `recompMapPacked`, threshold constants like `firstCCC`).
- **Integration role:** Central metadata adapter for all normalization code paths (`quickSpan`, iterators, reorder/composition).
- **Risks:** Dense bit-packing and threshold constants are tightly coupled to generated tables; `combine` panics if recomposition map is not initialized; 16-bit keying in recomposition assumes no collisions.
- **Study notes:** Start with `compInfo` decode branches (`v==0`, `v>=0x8000`, decomposition case), then map how `BoundaryBefore/After` and quick-check flags drive control flow elsewhere.

## [input.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/input.go)
- **Purpose:** Abstraction layer for reading either `string` or `[]byte` without duplicating higher-level logic.
- **Important symbols/config:** `input{str,bytes}`; `skipASCII`, `skipContinuationBytes`, `appendSlice`, `copySlice`; `charinfoNFC/NFKC`; `hangul`.
- **Dependencies:** `unicode/utf8`; trie access via `nfcData`/`nfkcData`; Hangul helpers from composition code.
- **Integration role:** Shared low-level source adapter used by iterators, quick spans, append paths, and decomposition/composition routines.
- **Risks:** Mixed string/byte paths must stay behaviorally identical; Hangul fast check depends on exact 3-byte UTF-8 sequence and rejects malformed cases.
- **Study notes:** Verify all call sites treat `size==0` consistently for malformed/incomplete UTF-8.

## [iter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/iter.go)
- **Purpose:** Stateful segment iterator API (`Iter`) that emits normalized chunks for a chosen form.
- **Important symbols/config:** `Iter` fields (`rb`, `info`, `p`, `next`, `multiSeg`); mode functions `nextDecomposed`/`nextComposed`; ASCII fast paths; `nextMulti`/`nextMultiNorm`; CGJ recovery paths.
- **Dependencies:** `fmt`, `unicode/utf8`; `reorderBuffer`, `formInfo.info`, stream-safe logic.
- **Integration role:** Streaming-friendly normalization primitive when callers need boundary-wise iteration or seeking.
- **Risks:** Complex state machine with function-pointer transitions; `Seek` requires caller to provide segment boundary; malformed UTF-8 and multi-segment decomposition handling are easy bug surfaces.
- **Study notes:** Follow state transitions of `i.next`; compare fast-path exit conditions vs fallback `doNorm*` paths for composed vs decomposed forms.

## [normalize.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/normalize.go)
- **Purpose:** Public normalization API surface (`Bytes`, `String`, `Append`, `IsNormal`, boundary/quick-span helpers) and core segment decomposition loop.
- **Important symbols/config:** `Form` enum; `quickSpan`; `decomposeSegment`; `patchTail`; `decomposeToLastBoundary`; `LastBoundary`/`NextBoundary`/`FirstBoundary`.
- **Dependencies:** `unicode/utf8`; `golang.org/x/text/transform`; internal `reorderBuffer`, `input`, `formTable`.
- **Integration role:** Main entry point used by consumers and by stream/transform wrappers; orchestrates quick-path passthrough and fallback normalization.
- **Risks:** Boundary logic around malformed/incomplete UTF-8 is intricate; comments note behavior mismatches/TODOs (`streamSafe` vs boundary semantics); appending to non-normalized output can yield undefined behavior.
- **Study notes:** Read call graph: `Bytes/String -> quickSpan -> doAppendInner -> decomposeSegment`; then boundary helpers and merge patching (`patchTail`).

## [readwriter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/readwriter.go)
- **Purpose:** `io.Writer`/`io.Reader` adapters that normalize incrementally across chunked I/O.
- **Important symbols/config:** `normWriter.Write/Close`; `normReader.Read`; fixed `chunk=4000`; boundary flushing via `lastBoundary`.
- **Dependencies:** `io`; internal `doAppend`, `lastBoundary`, `reorderBuffer`.
- **Integration role:** Bridges normalization into streaming pipelines without requiring whole-buffer materialization.
- **Risks:** Must call `Close` on writer to flush tail; boundary retention can delay output; reader/writer correctness depends on boundary detection under malformed UTF-8.
- **Study notes:** Validate partial-read/write behavior with segments crossing chunk boundaries and EOF handling.

## [transform.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/transform.go)
- **Purpose:** Implements `transform.Transformer` interface for normalization in transform chains.
- **Important symbols/config:** `Form.Transform`; internal `transform`; `flushTransform`; `errs` mapping; `MaxSegmentSize` contract in comments.
- **Dependencies:** `unicode/utf8`; `golang.org/x/text/transform`; core normalization helpers (`quickSpan`, `decomposeSegment`, `reorderBuffer`).
- **Integration role:** Standard adapter for composing normalization with other text transforms.
- **Risks:** Progress depends on destination capacity; short `dst`/`src` signaling must be handled correctly by callers; fallback path can be allocation/cpu heavy.
- **Study notes:** Inspect how initial quick-span copy and fallback `f.transform` interleave, especially `ErrShortDst` and `ErrShortSrc` transitions.

## [trie.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/golang.org/x/text/unicode/norm/trie.go)
- **Purpose:** Sparse trie block lookup support for normalization property tables.
- **Important symbols/config:** `valueRange`, `sparseBlocks`, globals `nfcSparse`/`nfkcSparse`, `nfcData`/`nfkcData`, `(*sparseBlocks).lookup`.
- **Dependencies:** Generated table arrays (`nfcSparseValues`, `nfcSparseOffset`, etc.) and generated trie constructors (`newNfcTrie`, `newNfkcTrie`).
- **Integration role:** Low-level property resolution backend used by `input.charinfo*` and therefore all normalization decisions.
- **Risks:** Correctness is tightly coupled to generated data layout (`header.value`, `header.lo`, offsets); invalid table generation would silently corrupt normalization behavior.
- **Study notes:** Confirm binary-search range lookup semantics and stride computation against generator output assumptions.

