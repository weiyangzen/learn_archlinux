# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go

Source group: `group-037322-50ee95a9299d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/deflate.go`
- **Purpose:** Core DEFLATE compressor orchestration: writer API, level selection, block flushing, match search for high levels, and block emission strategy.
- **Important symbols/config:** Compression constants (`NoCompression`, `BestCompression`, `HuffmanOnly`), window/hash constants (`windowSize`, `hashBits`), `compressionLevel` tuning table (`levels`), `compressor` state machine (`fill`, `step`), advanced state (`advancedState`), and public constructors (`NewWriter`, `NewWriterDict`, `NewWriterWindow`).
- **Dependencies:** `huffmanBitWriter`, `huffmanEncoder`, `tokens`, fast encoders (`fastEncL1..L6`), hash helpers (`bulkHash4`, `matchLen`), internal little-endian helpers (`internal/le`).
- **Integration role:** Entry point for all compression paths; delegates to fast encoders (levels 1–6), lazy/chain matcher (7–9), pure Huffman path, or stored-block path.
- **Risks:** Very stateful logic (`index`, `hashOffset`, `blockStart`, `sync`, `byteAvailable`) is easy to regress; wrong reset/flush behavior can break stream compatibility; aggressive unsafe-style array copies and pointer tricks are performance-sensitive.
- **Study notes:** Track lifecycle: `init` → repeated `write` (`fill`/`step`) → `Flush`/`Close`; compare `storeFast` vs `deflateLazy`; inspect `writeBlockDynamic` usage and table reuse behavior.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/dict_decoder.go`
- **Purpose:** Sliding-window dictionary for decompression-side LZ77 output reconstruction.
- **Important symbols/config:** `dictDecoder` fields (`hist`, `wrPos`, `rdPos`, `full`), copy APIs (`writeCopy`, `tryWriteCopy`), flush/read boundary (`readFlush`), and low-level write APIs (`writeSlice`, `writeMark`, `writeByte`).
- **Dependencies:** Used by inflater (`inflate.go`, `inflate_gen.go`) only; no external package dependencies.
- **Integration role:** Owns output history for backward references and exposes readable chunks to caller.
- **Risks:** Minimal safety checks by design; caller must enforce invariants (`dist <= histSize`, available space bounds), otherwise corruption/panics possible.
- **Study notes:** `tryWriteCopy` is fast path for in-range non-wrap copies; `writeCopy` handles wraparound and overlap semantics required by RFC LZ77 behavior.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/fast_encoder.go`
- **Purpose:** Shared primitives and factory for fast compression levels (1–6), including history management, hash functions, and match-length helpers.
- **Important symbols/config:** `fastEnc` interface, `newFastEnc`, table sizing constants (`tableBits`, `bTableBits`, `maxMatchOffset`), `fastGen` (`hist`, `cur`) with `addBlock`/`Reset`.
- **Dependencies:** Little-endian loads via `internal/le`; used by `level1.go`…`level6.go` and custom-window `fastEncL5Window`.
- **Integration role:** Supplies reusable mechanics for per-level encoders while keeping level-specific heuristics in separate files.
- **Risks:** Offset rebasing during `Reset`/buffer compaction is critical; incorrect handling causes out-of-window matches or degraded compression.
- **Study notes:** Understand `cur` as logical stream offset base; level files largely differ in candidate selection and hash-table richness.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/huffman_bit_writer.go`
- **Purpose:** Bit-level DEFLATE block writer: stored/fixed/dynamic Huffman headers, token encoding, table generation/reuse, and buffered output.
- **Important symbols/config:** `huffmanBitWriter`, header constants (`offsetCodeCount`, `endBlockMarker`, `bufferFlushSize`), tables (`lengthExtraBits`, `offsetExtraBits`, `offsetCombined`), core methods (`writeBlock`, `writeBlockDynamic`, `writeBlockHuff`, `writeStoredHeader`, `writeTokens`).
- **Dependencies:** `huffmanEncoder`/`hcode` (`huffman_code.go`), `tokens` (`token.go`), internal `le` for fast stores.
- **Integration role:** Final compression stage after tokenization; chooses cheapest block encoding and handles Huffman table reuse across blocks.
- **Risks:** Bit packing and deferred EOB bookkeeping (`lastHeader`, `lastHuffMan`) are subtle; mistakes break stream validity. Heuristics (`logNewTablePenalty`) affect ratio/speed tradeoff.
- **Study notes:** Read decision flow in `writeBlockDynamic` (reuse vs new table vs fixed vs stored); inspect how `extraBitSize` and entropy estimates drive block-type choice.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/huffman_code.go`
- **Purpose:** Huffman code construction and frequency utilities for DEFLATE literal/length/distance alphabets.
- **Important symbols/config:** `hcode`, `huffmanEncoder`, fixed tables (`fixedLiteralEncoding`, `fixedOffsetEncoding`), generation pipeline (`generate` → `bitCounts` → `assignEncodingAndSize`), histogram helpers.
- **Dependencies:** Sorting helpers (`huffman_sortByFreq.go`, `huffman_sortByLiteral.go`), math/bits.
- **Integration role:** Shared by compression writer for dynamic/fixed coding and entropy estimation.
- **Risks:** Tree-completeness constraints and max-bit limits are correctness-critical; special-case handling for tiny alphabets avoids malformed trees.
- **Study notes:** `bitCounts` is the nontrivial package-merge style depth allocator; `canReuseBits` is central for table-reuse decision logic.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/huffman_sortByFreq.go`
- **Purpose:** Custom high-performance sort of `literalNode` by `(freq, literal)` for Huffman tree building.
- **Important symbols/config:** IntroSort-like flow (`quickSortByFreq` + `heapSort` fallback), pivot logic (`doPivotByFreq`), insertion pass for small partitions.
- **Dependencies:** `literalNode` from `huffman_code.go`; `heapSort`/`maxDepth` from sibling sort file.
- **Integration role:** Deterministic ordering for Huffman construction with frequency-first ordering.
- **Risks:** Comparator correctness for ties is critical to stable code assignment behavior; partition logic is complex and easy to break.
- **Study notes:** Comparator is not simple `<freq`; literal tie-breaks are embedded in many conditions.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go`
- **Purpose:** Sort helper for ordering nodes by literal value during canonical code assignment.
- **Important symbols/config:** `sortByLiteral`, quicksort/heap/insertion primitives, `maxDepth`, `medianOfThree`.
- **Dependencies:** Shared `literalNode`.
- **Integration role:** Used after bit-length assignment so canonical codes are emitted in literal order per RFC behavior.
- **Risks:** If literal ordering breaks, generated canonical codebook may become invalid/incompatible.
- **Study notes:** Pairs with `assignEncodingAndSize`; frequency sort determines lengths, literal sort determines final code numbering.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/inflate.go`
- **Purpose:** Main DEFLATE decompressor state machine, Huffman table decode/build, block dispatch, Reader API, reset/options support.
- **Important symbols/config:** `decompressor` struct, block step enum, flush modes, `huffmanDecoder` (`chunks` + `links` lookup model), block handlers (`nextBlock`, `dataBlock`, `readHuffman`, `huffSym`), constructors (`NewReader*`).
- **Dependencies:** `dictDecoder`, generated Huffman decode methods (`inflate_gen.go`), stdlib `bufio`, `compress/flate` types for compatibility aliases.
- **Integration role:** Public read path for decompression; manages streaming semantics, dictionary, and corruption detection.
- **Risks:** Bit-buffer handling (`b`, `nb`, `roffset`) is delicate; malformed input handling must avoid overread and return precise corruption/EOF errors.
- **Study notes:** Follow block lifecycle: parse BFINAL/BTYPE, setup trees, decode Huffman/stored block, flush dictionary via `toRead`.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/inflate_gen.go`
- **Purpose:** Generated, specialized Huffman block decoders optimized for concrete reader types (`bytes.Buffer`, `bytes.Reader`, `bufio.Reader`, `strings.Reader`, generic).
- **Important symbols/config:** `huffman*Reader` methods and `huffmanBlockDecoder` dispatcher.
- **Dependencies:** Same decompressor fields and helpers as `inflate.go`; generated from `gen_inflate.go`.
- **Integration role:** Hot path decode implementation to reduce interface overhead and improve inlining/register reuse.
- **Risks:** Generated duplication is large; manual edits are unsafe and overwritten. Divergence from base invariants would cause subtle corruption bugs.
- **Study notes:** Logic mirrors generic RFC decoding; key optimization is local-register copies of `b`/`nb` and concrete `ReadByte` paths.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level1.go`
- **Purpose:** Fast compressor level 1 implementation with minimal-match search and aggressive speed bias.
- **Important symbols/config:** `fastEncL1`, single hash table, skip strategy (`skipLog`, `doEvery`), match emit path with limited heuristics.
- **Dependencies:** `fastGen`, token APIs (`AddMatchLong`, literal writes), `le` loads.
- **Integration role:** Selected by `newFastEnc(1)` in `deflate.init`.
- **Risks:** Extremely heuristic path; small logic changes can heavily impact ratio/speed and token histogram quality.
- **Study notes:** Good baseline for understanding all fast levels; later levels mainly add richer candidate search and history usage.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level2.go`
- **Purpose:** Level 2 fast encoder; similar to L1 but with larger table and stronger cross-block matching.
- **Important symbols/config:** `fastEncL2`, `bTableBits` table, periodic in-between hash storage.
- **Dependencies:** `fastGen`, token/hashing helpers.
- **Integration role:** Chosen by `newFastEnc(2)`; middle point between raw speed and better ratio.
- **Risks:** Larger table increases memory pressure; candidate tracking logic is still performance-critical and branch-heavy.
- **Study notes:** Compare with L1 on candidate selection and post-match table updates.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level3.go`
- **Purpose:** Level 3 fast encoder that tracks two candidates per hash entry (`Cur`/`Prev`).
- **Important symbols/config:** `fastEncL3`, `tableEntryPrev`, dual-candidate length comparison.
- **Dependencies:** `fastGen`, token helpers.
- **Integration role:** Enhances match quality with limited extra cost relative to L2.
- **Risks:** Candidate rebasing/reset complexity doubles; wrong min-offset checks can admit invalid matches.
- **Study notes:** Candidate arbitration (`Cur` vs `Prev`) is the defining improvement.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level4.go`
- **Purpose:** Level 4 encoder combining short-hash and long-hash tables for better match discovery.
- **Important symbols/config:** `fastEncL4`, `table` + `bTable`, `hashLen(...,4)` and `hash7` dual lookup.
- **Dependencies:** `fastGen`, token helpers.
- **Integration role:** Transition toward higher-ratio fast modes using multi-table heuristics.
- **Risks:** More complex candidate replacement and post-match indexing; table coherence directly impacts match quality.
- **Study notes:** Distinctive pattern: short candidate for quick hits, long candidate for better matches.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level5.go`
- **Purpose:** Level 5 encoder with two-level candidate memory plus optional custom-window variant.
- **Important symbols/config:** `fastEncL5`, `fastEncL5Window`, dual tables with `tableEntryPrev`, end-of-match recheck heuristic, custom `maxOffset`.
- **Dependencies:** `fastGen` path and custom-window methods (`Reset`, `addBlock`, `matchlen*`).
- **Integration role:** Default fast mode used for `DefaultCompression` (mapped to level 5) and `NewWriterWindow` path.
- **Risks:** Most complex fast path; custom-window mode must preserve DEFLATE distance semantics while changing match horizon.
- **Study notes:** Key file for practical tuning: contains both standard and custom-window behavior.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/level6.go`
- **Purpose:** Highest fast encoder level with repeat-distance heuristics and denser in-between indexing.
- **Important symbols/config:** `fastEncL6`, `repeat` offset reuse, expanded candidate checks around short/long hashes.
- **Dependencies:** `fastGen`, token helpers.
- **Integration role:** Selected by `newFastEnc(6)`; fastest-path maximum ratio among fast encoders before switching to advanced lazy levels 7–9.
- **Risks:** Heuristic interactions are sensitive; increased compute can regress speed if branch prediction/locality changes.
- **Study notes:** Adds repeat-match bias not present in lower fast levels.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/matchlen_generic.go`
- **Purpose:** Generic byte-match-length primitive (longest common prefix) used by match finders.
- **Important symbols/config:** `matchLen` uses 8-byte XOR blocks + `bits.TrailingZeros64` fallback to byte loop.
- **Dependencies:** `internal/le`, `math/bits`.
- **Integration role:** Core micro-primitive called heavily by both fast and advanced encoders.
- **Risks:** Assumes caller passes shortest slice as first arg; misuse can panic/out-of-bounds.
- **Study notes:** Hot function; architecture-specific variants may exist in other files/build tags.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/regmask_amd64.go`
- **Purpose:** Shift-mask constants tuned for amd64 shift semantics (variable shift counts are modulo register width).
- **Important symbols/config:** `reg*SizeMask*` values (7/15/31/63).
- **Dependencies:** Used in bit operations across encode/decode paths.
- **Integration role:** Prevents undefined/incorrect behavior when variable shift counts are used in tight loops.
- **Risks:** Wrong constants can silently corrupt bitstream parsing/writing on amd64.
- **Study notes:** Companion to `regmask_other.go` via build tags.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/regmask_other.go`
- **Purpose:** Non-amd64 shift-mask constants; effectively all-ones masks.
- **Important symbols/config:** Same symbol set as amd64 file, different values due to non-modulo shift behavior expectations.
- **Dependencies:** Selected by `//go:build !amd64`.
- **Integration role:** Portability layer for shared bit-manipulation code.
- **Risks:** Architecture mismatch/build tag mistakes can create subtle cross-platform decode errors.
- **Study notes:** Verify this file is compiled for target arch when debugging platform-specific bit issues.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/stateless.go`
- **Purpose:** Stateless compression API and implementation (no persistent encoder state across writes), with pooling to reduce allocations.
- **Important symbols/config:** `StatelessDeflate`, `NewStatelessWriter`, pools (`bitWriterPool`, `tokensPool`), limits (`maxStatelessBlock`, `maxStatelessDict`), local encoder `statelessEnc`.
- **Dependencies:** `huffmanBitWriter`, `tokens`, `matchLen`, `internal/le`, `sync.Pool`.
- **Integration role:** Alternative API for simple chunked compression workloads where state retention is undesirable.
- **Risks:** Compression ratio depends heavily on caller chunk size; dictionary truncation and block boundary choices affect output efficiency.
- **Study notes:** Useful for ephemeral/parallel workloads; note that it still emits valid stream framing and EOF handling.

## `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/flate/token.go`
- **Purpose:** Token representation/histograms for literals and matches, plus entropy estimation and serialization helpers.
- **Important symbols/config:** Token bit layout constants, mapping tables (`lengthCodes`, `offsetCodes`), `token`/`tokens` types, mutators (`AddLiteral`, `AddMatch`, `AddMatchLong`, `AddEOB`), estimator (`EstimatedBits`), `offsetCode`.
- **Dependencies:** Used throughout compression path and Huffman writer.
- **Integration role:** Bridge between match-finding stages and Huffman block writer; accumulates symbol frequencies needed for dynamic coding decisions.
- **Risks:** Bitfield packing must align with writer decode expectations; histogram updates must stay consistent with emitted tokens.
- **Study notes:** `EstimatedBits` is heuristic-only (Shannon-style + extras) and drives reuse/new-table tradeoffs indirectly.

