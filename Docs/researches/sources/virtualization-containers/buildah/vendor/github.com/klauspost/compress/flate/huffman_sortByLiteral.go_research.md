# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go

Source group: `group-027718-1956f731de64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/deflate.go`
- **Purpose:** Main DEFLATE compressor implementation (`Writer` + internal `compressor`) across compression modes (store, Huffman-only, fast LZ, advanced lazy matching).
- **Important symbols/config:** Compression level constants (`NoCompression`, `DefaultCompression`, `HuffmanOnly`), window/hash constants (`windowSize`, `hashBits`, `maxMatchLength`), `compressionLevel` tuning table for levels 7–9.
- **Core mechanics:** Mode-selected `fill`/`step` function pointers, token buffering, window sliding (`fillDeflate`), block emission (`writeBlock`, `writeBlockSkip`, stored/Huffman/dynamic decisions), flush/close/reset lifecycle.
- **Dependencies:** `huffmanBitWriter`, `tokens`, `fastEnc` levels (`level1..6`), match/hash helpers, `internal/le`.
- **Integration role:** Entry point for API (`NewWriter`, `NewWriterDict`, `NewWriterWindow`), coordinating all encoder backends and output framing.
- **Risks/study notes:** Highly stateful logic (`sync`, `byteAvailable`, `blockStart`, `hashOffset` rebasing) is error-prone; window/hash rebasing and lazy-match heuristics are key areas for subtle regressions.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/dict_decoder.go`
- **Purpose:** Sliding history buffer for LZ77 decompression output.
- **Important symbols/config:** `dictDecoder` fields (`hist`, `wrPos`, `rdPos`, `full`), copy APIs (`writeCopy`, `tryWriteCopy`), flush API (`readFlush`).
- **Core mechanics:** Supports literal writes and backward-copy semantics including overlapping copies (required by LZ77 repeat expansion).
- **Dependencies:** Used by inflate path; relies on caller maintaining documented invariants.
- **Integration role:** Central output-history engine consumed by Huffman/stored block decoders in `inflate`.
- **Risks/study notes:** Minimal internal validation for performance; invalid `dist/length` from caller can corrupt state or panic.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/fast_encoder.go`
- **Purpose:** Shared framework and primitives for fast encoders used by compression levels 1–6.
- **Important symbols/config:** `fastEnc` interface, `newFastEnc(level)`, hash/table constants (`tableBits`, `bTableBits`, `maxMatchOffset`, `bufferReset`), hash primes.
- **Core mechanics:** History retention (`fastGen.hist`, `cur`, `addBlock`), match-length helpers (`matchlen`, `matchlenLong`), reset/wrap handling.
- **Dependencies:** `internal/le` for unaligned loads; `matchLen` helper; specialized level files implement `Encode`.
- **Integration role:** Plugged by `deflate.go` for fast compression modes and custom-window mode.
- **Risks/study notes:** Offset rebasing must stay consistent with table contents; wraparound/compaction paths contain panic guards and are critical for correctness.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/huffman_bit_writer.go`
- **Purpose:** Bitstream writer for DEFLATE block encoding, including fixed/dynamic/stored block selection and Huffman-table reuse.
- **Important symbols/config:** `huffmanBitWriter`, frequency arrays, `lastHeader`/`lastHuffMan` reuse state, `logNewTablePenalty`, size estimators (`dynamicSize`, `fixedSize`, `storedSize`).
- **Core mechanics:** Generates code-length RLE (`generateCodegen`), writes headers (`writeDynamicHeader`, `writeFixedHeader`, `writeStoredHeader`), writes tokens with inlined bit packing.
- **Dependencies:** `huffmanEncoder` (`huffman_code.go`), token histograms (`token.go`), `internal/le` for fast byte stores.
- **Integration role:** Compression output backend used by all writer modes (fast, lazy, Huffman-only, stateless).
- **Risks/study notes:** Stateful reuse/EOB handling is subtle; wrong `lastHeader` transitions can break stream validity; many micro-optimizations reduce readability.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/huffman_code.go`
- **Purpose:** Huffman code construction for fixed and dynamic trees, plus histogram helpers.
- **Important symbols/config:** `hcode`, `huffmanEncoder`, fixed encoders (`fixedLiteralEncoding`, `fixedOffsetEncoding`), `literalCount`, `maxBitsLimit`.
- **Core mechanics:** Frequency compaction, bounded-length tree shaping (`bitCounts`), canonical code assignment (`assignEncodingAndSize`), bit-length estimations.
- **Dependencies:** Custom sort helpers (`sortByFreq`, `sortByLiteral`), `math/bits`.
- **Integration role:** Used by compressor bit writer to build block-specific literal/offset/codegen trees.
- **Risks/study notes:** Tree-construction invariants are complex and guarded with panics; tie-breaking and canonical ordering are crucial for deterministic and valid streams.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/huffman_sortByFreq.go`
- **Purpose:** Specialized sort of `literalNode` by `(freq, literal)` for Huffman building.
- **Important symbols/config:** Introsort-style pipeline (`quickSortByFreq`, `doPivotByFreq`, heap/insertion fallbacks).
- **Dependencies:** Works with shared `literalNode`; uses `heapSort`/`maxDepth` from sibling sort code.
- **Integration role:** Performance-critical helper used during dynamic Huffman generation.
- **Risks/study notes:** Comparator tie logic must remain consistent with canonical generation assumptions.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go`
- **Purpose:** Specialized sort of `literalNode` by literal value.
- **Important symbols/config:** Introsort + heap + insertion, `maxDepth`, `medianOfThree`.
- **Dependencies:** Used by Huffman encoder assignment phase.
- **Integration role:** Ensures canonical code assignment order after bit-length grouping.
- **Risks/study notes:** Any comparator/partition bug can create invalid canonical tables.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/inflate.go`
- **Purpose:** Core DEFLATE decompressor state machine (`Read`, `WriteTo`, block parsing, Huffman setup).
- **Important symbols/config:** `decompressor`, `huffmanDecoder` chunk/link tables, block modes (`stored`, `fixed`, `dynamic`), `WithDict`, `WithPartialBlock`.
- **Core mechanics:** Parses block headers, dynamic Huffman metadata (`readHuffman`), drives copy/literal decoding via step functions, maintains bit buffer (`b`, `nb`).
- **Dependencies:** `dictDecoder`, generated Huffman decode functions (`inflate_gen.go`), `bufio`, `compress/flate` error aliases.
- **Integration role:** Public read APIs (`NewReader`, `NewReaderDict`, reset support).
- **Risks/study notes:** Bit-level correctness and state transitions are delicate; corruption checks rely on many boundary validations.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/inflate_gen.go`
- **Purpose:** Generated, type-specialized Huffman block decoders for different reader concrete types.
- **Important symbols/config:** `huffmanBytesBuffer`, `huffmanBytesReader`, `huffmanBufioReader`, `huffmanStringsReader`, `huffmanGenericReader`, dispatcher `huffmanBlockDecoder`.
- **Core mechanics:** Inlines symbol decoding and bit refill loops to reduce interface overhead and branch cost.
- **Dependencies:** Shares `decompressor` state, `dictDecoder`, Huffman tables from `inflate.go`.
- **Integration role:** Hot-path decode implementation selected at runtime by reader type.
- **Risks/study notes:** Large duplicated generated logic; fixes must be applied via generator to avoid drift.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level1.go`
- **Purpose:** Fast encoder for level 1 (speed-first).
- **Important symbols/config:** `fastEncL1`, single hash table (`tableSize`), aggressive skipping (`skipLog=5`).
- **Core mechanics:** Finds 4-byte seeds, extends matches, backward extension, emits literals/matches; minimal candidate depth.
- **Dependencies:** `fastGen`, `matchlenLong`, `token` emit helpers.
- **Integration role:** Selected by `newFastEnc(1)` for low CPU overhead mode.
- **Risks/study notes:** Simpler matching may miss opportunities; correctness depends on offset/window guard checks.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level2.go`
- **Purpose:** Fast encoder for level 2 with larger table and better cross-block matching than level 1.
- **Important symbols/config:** `fastEncL2`, big hash table (`bTableBits=17`), denser intermediate indexing.
- **Core mechanics:** Similar seed/extend loop, with additional hash updates between matches for better future hits.
- **Dependencies:** `fastGen`, token emit/match helpers.
- **Integration role:** `newFastEnc(2)` balance point between speed and ratio.
- **Risks/study notes:** More state updates increase complexity and cache cost; still heuristic-driven, not exhaustive.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level3.go`
- **Purpose:** Fast encoder for level 3 using two candidates per hash entry.
- **Important symbols/config:** `fastEncL3`, `tableEntryPrev` table stores current+previous offset.
- **Core mechanics:** Candidate competition (choose longer of two), plus periodic in-between indexing.
- **Dependencies:** `fastGen`, `matchLen` helpers.
- **Integration role:** Improves ratio over L1/L2 with moderate additional search.
- **Risks/study notes:** Dual-candidate logic and rebasing paths are easy to break when tuning.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level4.go`
- **Purpose:** Fast encoder for level 4 combining short-hash and long-hash tables.
- **Important symbols/config:** `fastEncL4`, `table` (short hash) + `bTable` (hash7 long hash).
- **Core mechanics:** Tries long candidate first, then short; optionally peeks at next position for better choice.
- **Dependencies:** `fastGen`, hash helpers `hashLen`/`hash7`.
- **Integration role:** Mid/high fast mode with stronger match quality.
- **Risks/study notes:** Multi-table consistency and candidate arbitration are key correctness/perf sensitivities.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level5.go`
- **Purpose:** Fast encoder for level 5 with richer candidate history and optional custom-window variant.
- **Important symbols/config:** `fastEncL5` + `fastEncL5Window`; `tableEntryPrev` long table; custom `maxOffset`.
- **Core mechanics:** Multi-candidate matching, end-of-match refinement, backward extension, dense in-between indexing.
- **Dependencies:** `fastGen`, token helpers, custom matchlen/addBlock/reset implementations for `fastEncL5Window`.
- **Integration role:** Default fast core (`level 5` and `DefaultCompression` path) and engine for `NewWriterWindow`.
- **Risks/study notes:** Most complex fast path; custom-window mode alters safety bounds and needs careful offset invariants.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/level6.go`
- **Purpose:** Fast encoder for level 6, highest fast-mode quality before switching to advanced lazy modes (7–9).
- **Important symbols/config:** `fastEncL6`, repeat-distance heuristic (`repeat`), dual tables with prev/current long candidates.
- **Core mechanics:** Wider candidate checks (including repeat), end-of-match improvements, heavier hash maintenance.
- **Dependencies:** `fastGen`, match helpers, token emit.
- **Integration role:** `newFastEnc(6)` best compression among fast encoders.
- **Risks/study notes:** Heuristic complexity raises regression risk and branch/cpu cost; correctness still depends on strict offset guards.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/matchlen_generic.go`
- **Purpose:** Generic byte-match length primitive.
- **Important symbols/config:** `matchLen(a,b)` with 8-byte XOR chunks + `bits.TrailingZeros64`.
- **Dependencies:** `internal/le`.
- **Integration role:** Shared hot-path primitive for encoder match extension.
- **Risks/study notes:** Assumes `a` is shorter; caller contract violations can cause out-of-bounds.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/regmask_amd64.go`
- **Purpose:** amd64-specific shift masks to normalize variable-shift behavior.
- **Important symbols/config:** `reg*SizeMask*` constants (e.g., `regSizeMaskUint32=31`).
- **Dependencies:** Used in bit-manipulation code paths (inflate/hash calculations).
- **Integration role:** Prevents incorrect shifts due to x86 shift-count modulo semantics.
- **Risks/study notes:** Architecture-specific assumptions; guarded by build tags.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/regmask_other.go`
- **Purpose:** Non-amd64 fallback masks (effectively no modulo reduction).
- **Important symbols/config:** `reg*SizeMask*` as all-ones equivalents for target widths.
- **Dependencies:** Same call sites as amd64 variant.
- **Integration role:** Keeps shared shift expressions portable across architectures.
- **Risks/study notes:** Build-tag split must stay aligned with amd64 behavior expectations.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/stateless.go`
- **Purpose:** Stateless compression API that emits independent DEFLATE blocks without persistent encoder state.
- **Important symbols/config:** `StatelessDeflate`, `NewStatelessWriter`, block/dict limits (`maxStatelessBlock`, `maxStatelessDict`), pools (`bitWriterPool`, `tokensPool`).
- **Core mechanics:** Optional dictionary prepend (truncated to 8KB), per-block tokenization via `statelessEnc`, then stored/Huff/dynamic block choice.
- **Dependencies:** `huffmanBitWriter`, `tokens`, `internal/le`, `sync.Pool`.
- **Integration role:** Useful for one-shot or segmented streams where cross-write state retention is undesirable.
- **Risks/study notes:** Compression ratio depends strongly on write chunking; dictionary concatenation allocates; caller must manage EOF (`Close` or `eof=true`).

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/flate/token.go`
- **Purpose:** Token model and histograms for compressor intermediate representation.
- **Important symbols/config:** Packed `token` layout, code tables (`lengthCodes`, `offsetCodes`, `offsetCodes14`), `tokens` struct hist arrays and buffer.
- **Core mechanics:** Adds literals/matches/EOB (`AddLiteral`, `AddMatch`, `AddMatchLong`, `AddEOB`), histogram maintenance, entropy estimate (`EstimatedBits`), varint serialization helpers.
- **Dependencies:** Used by all encoders and by `huffmanBitWriter`; references length/offset extra-bit tables.
- **Integration role:** Central bridge between LZ matchers and Huffman block writer.
- **Risks/study notes:** Correct token packing and histogram consistency are critical; `n` is `uint16` sized to block limits, so assumptions on max block size must hold.

