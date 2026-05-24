# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/composition.go

Source group: `group-029181-2cd7a0f4bcd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/composition.go`
- **Purpose:** Core normalization engine for segment-local decomposition/reordering/recomposition, including stream-safe handling (inserting CGJ after long non-starter runs) and algorithmic Hangul decomposition/composition.
- **Important symbols/configuration:** `maxNonStarters=30`, `GraphemeJoiner`, `streamSafe` (`first/next/backwards`), `reorderBuffer` (fixed rune/byte staging arrays), `insert*` family, `compose`, `combineHangul`, Hangul/Jamo constants.
- **Dependencies:** Uses `Properties`/`formInfo` from `forminfo.go`, `input` abstraction from `input.go`, UTF-8 helpers, and `combine`/recomposition map built in `forminfo.go`.
- **Integration role:** Called by segment scanners in `normalize.go`/`iter.go`/`transform.go`; provides canonical ordering and composition semantics used by NFC/NFKC and decomposition behavior used by NFD/NFKD.
- **Risks:** Heavy invariant dependence (must reset `streamSafe` correctly or panic); fixed-size buffers assume upstream segment limits; subtle boundary behavior for starters with non-zero `nLead` (notably Jamo and compatibility cases); correctness sensitive to CCC ordering and blocking logic.
- **Study notes:** Trace one segment end-to-end (`insertFlush` → `insertOrdered` → `compose` → `flushCopy`) and separately trace overflow path (`ssOverflow` → `insertCGJ`).

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/forminfo.go`
- **Purpose:** Defines normalization metadata model (`Properties`) and form dispatch (`formInfo` table for NFC/NFD/NFKC/NFKD), plus packed data decoding from generated tables.
- **Important symbols/configuration:** `Properties` fields (`ccc`, `tccc`, `nLead`, `flags`, `index`), `qcInfo` bit layout, `BoundaryBefore/After`, `Decomposition`, `compInfo`, `formTable`, `combine`/`buildRecompMap`.
- **Dependencies:** Reads generated global tables (`decomps`, `ccc`, recomposition packed data, trie lookups); exposes APIs consumed by all scanning/composition code.
- **Integration role:** Single source of truth for per-rune normalization properties and quick-check flags used by `quickSpan`, iterators, and reorder/composition logic.
- **Risks:** Bit-packed formats are brittle; off-by-one/index interpretation errors would silently corrupt normalization; `combine` panics if map initialization contract is violated.
- **Study notes:** Keep the top-of-file encoding comment next to `compInfo` when reviewing changes; this is the decoding spec.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/input.go`
- **Purpose:** Unified byte/string input adapter to avoid duplicate normalization logic.
- **Important symbols/configuration:** `input{str,bytes}`, `setBytes/setString`, `_byte`, ASCII/continuation skippers, slice copy/append helpers, `charinfoNFC/NFKC`, `hangul`.
- **Dependencies:** Delegates rune property lookup to trie globals (`nfcData`, `nfkcData`) and Hangul checks from `composition.go`.
- **Integration role:** Used everywhere normalization scans input (`iter`, `normalize`, segment decomposition) while preserving efficient no-copy fast paths for `[]byte`.
- **Risks:** Dual-representation branching must stay consistent; malformed UTF-8 handling depends on callers respecting `size==0` conventions.
- **Study notes:** Verify all callers treat `size==0` as incomplete/illegal rune and advance safely.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/iter.go`
- **Purpose:** Streaming segment iterator API (`Iter`) that yields normalized chunks for a selected form.
- **Important symbols/configuration:** `Iter` fields (`rb`, `info`, `next`, `asciiF`, `multiSeg`), `Next`, `Seek`, form-specific state machines (`nextDecomposed`, `nextComposed`, `nextMulti*`, `nextCGJ*`, `doNorm*`).
- **Dependencies:** Uses `reorderBuffer` and `streamSafe` from `composition.go`, form lookup from `forminfo.go`, and input adapters.
- **Integration role:** Public incremental consumer interface; packages normalization into boundary-safe chunk iteration, including multi-segment decompositions and Hangul fast path.
- **Risks:** Complex control flow (`goto doNorm`, mode switching) is easy to regress; incorrect `ss` state transitions can break stream-safe guarantees; mixed ASCII/non-ASCII and malformed UTF-8 edges are sensitive.
- **Study notes:** Build tests around boundaries where quick path flips to normalization path, especially `multiSegment` and `ssOverflow`.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/normalize.go`
- **Purpose:** Main public API for one-shot normalization and boundary/span operations (`Bytes`, `String`, `Append`, `IsNormal`, boundary helpers).
- **Important symbols/configuration:** `Form` enum, `quickSpan` integration, `decomposeSegment`, `patchTail`, `doAppend/doAppendInner`, boundary APIs (`First/Next/LastBoundary`).
- **Dependencies:** Central orchestrator using `formTable`, `reorderBuffer`, `streamSafe`, `input`, and transform errors from `golang.org/x/text/transform`.
- **Integration role:** Entry point for most callers; combines quick-check fast path with segment decomposition/flush pipeline and merge logic for append/read-write streaming scenarios.
- **Risks:** Merge-with-existing-output path (`patchTail`, `decomposeToLastBoundary`) is subtle and malformed-UTF-8 sensitive; behavior around incomplete runes differs by `atEOF`.
- **Study notes:** Focus on `quickSpan` contract (`ok` meaning and boundary conservatism) since many APIs rely on it for correctness/performance.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/readwriter.go`
- **Purpose:** `io.Writer`/`io.Reader` adapters that normalize stream data across chunk boundaries.
- **Important symbols/configuration:** `normWriter.Write/Close`, `normReader.Read`, chunk size constant `4000`, `lastBoundary` usage to retain incomplete segment suffix.
- **Dependencies:** Uses `doAppend` pipeline and boundary detection from `normalize.go`, with `reorderBuffer` state persistence.
- **Integration role:** Bridges normalization into standard Go I/O while preserving boundary correctness across arbitrary read/write splits.
- **Risks:** Boundary retention logic is correctness-critical; if `lastBoundary` behavior changes, streaming outputs can become unstable; buffering can grow with adversarial input until boundary found.
- **Study notes:** Validate with tests where combining marks span chunk edges and where input ends with incomplete UTF-8.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/transform.go`
- **Purpose:** Implements `transform.Transformer` interface for normalization with short-src/short-dst semantics.
- **Important symbols/configuration:** `Form.Transform`, internal `transform`, `flushTransform`, error mapping via `errs`, `MaxSegmentSize` contract.
- **Dependencies:** Uses `quickSpan`, `decomposeSegment`, `reorderBuffer`, and `golang.org/x/text/transform` errors.
- **Integration role:** Standard adapter for transform pipelines (e.g., chained text transforms) with incremental progress guarantees.
- **Risks:** Destination sizing behavior is nuanced; callers must handle `ErrShortDst`/`ErrShortSrc` correctly; partial quick-span plus slow path transitions can be tricky.
- **Study notes:** Verify progress guarantees by checking cases where `len(dst) < len(src)` and non-normal data appears near chunk end.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/trie.go`
- **Purpose:** Sparse trie lookup support for generated normalization data tables.
- **Important symbols/configuration:** `valueRange`, `sparseBlocks`, globals `nfcSparse`/`nfkcSparse`, trie roots `nfcData`/`nfkcData`, `(*sparseBlocks).lookup` binary search.
- **Dependencies:** Relies on generated arrays (`nfcSparseValues`, offsets, trie constructors).
- **Integration role:** Low-level data access layer feeding all `charinfo`/`Properties` derivation; performance-critical for every rune lookup.
- **Risks:** Any mismatch between generated offsets/ranges and lookup logic causes widespread silent property errors; binary-search/range arithmetic must stay exact.
- **Study notes:** Treat this as generated-data-coupled infrastructure; changes should be validated with full normalization conformance tests.

