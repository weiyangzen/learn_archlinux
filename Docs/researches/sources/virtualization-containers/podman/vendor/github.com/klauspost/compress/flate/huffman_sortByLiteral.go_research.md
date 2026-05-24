# Research: sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go

Source group: `group-035300-526c0fa74b0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/deflate.go`
- **Purpose:** Core DEFLATE writer/compressor pipeline: level selection, buffering/window management, match finding, block emission, writer lifecycle (`Write/Flush/Close/Reset`).
- **Important symbols/config:** Compression levels (`NoCompression`, `BestSpeed`, `BestCompression`, `DefaultCompression`, `HuffmanOnly`), window/hash constants, `compressionLevel` table for levels 7–9, `compressor` + `advancedState`, APIs (`NewWriter`, `NewWriterDict`, `NewWriterWindow`).
- **Dependencies:** Uses `huffmanBitWriter`, `huffmanEncoder`, `tokens`, `fastEnc` implementations (`level1`–`level6`), and LE helpers (`internal/le`).
- **Integration role:** Main entry point used by callers of `flate.Writer`; dispatches to store-only, Huffman-only, fast LZ+Huffman, or lazy-match advanced mode.
- **Risks/study notes:** Heavy stateful logic (window shift, hash offset rebasing, lazy matching) is bug-prone around boundaries/flush; `sync` and `byteAvailable` handling affects stream correctness. Study block selection heuristics (`writeBlockSkip`, `storeFast`) and hash table reset paths.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/dict_decoder.go`
- **Purpose:** Sliding-window dictionary for inflate-side LZ77 replay.
- **Important symbols/config:** `dictDecoder` fields (`hist`, `wrPos`, `rdPos`, `full`), write primitives (`writeByte`, `writeSlice/writeMark`, `writeCopy`, `tryWriteCopy`), `readFlush`.
- **Dependencies:** Used by `decompressor` in `inflate.go` and generated Huffman decode paths.
- **Integration role:** Owns output history and enables backward copy semantics (including overlapping copies for RLE-like expansion).
- **Risks/study notes:** Methods assume caller-maintained invariants; invalid `dist/length` can panic/corrupt state. `tryWriteCopy` is a fast-path that silently returns 0 when constraints fail.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/fast_encoder.go`
- **Purpose:** Shared infrastructure for fast compression levels 1–6.
- **Important symbols/config:** `fastEnc` interface, `newFastEnc(level)`, hash/table constants (`tableBits`, `bTableBits`, `maxMatchOffset`, `bufferReset`), hash helpers (`hashLen/hash7`), `fastGen` history and reset logic.
- **Dependencies:** `internal/le`, per-level encoders (`level1..6`), `matchLen` helper.
- **Integration role:** Provides common history management, match-length routines, and hash primitives consumed by each fast level algorithm.
- **Risks/study notes:** Offset rebasing (`bufferReset`) is critical for long-running streams; bad assumptions on `cur/hist` can break match distance validity.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/huffman_bit_writer.go`
- **Purpose:** Bit-level DEFLATE block writer: stored/fixed/dynamic Huffman emission, token serialization, and table reuse heuristics.
- **Important symbols/config:** Length/offset extra-bit tables, `huffmanBitWriter` state (`bits/nbits/nbytes`, encoders, histograms), methods (`writeBlock`, `writeBlockDynamic`, `writeBlockHuff`, `writeStoredHeader`, `writeTokens`), reuse controls (`lastHeader`, `lastHuffMan`, `logNewTablePenalty`).
- **Dependencies:** `huffmanEncoder` (`huffman_code.go`), `tokens` (`token.go`), LE store helpers.
- **Integration role:** Final encoding stage for all compressor modes; converts tokenized literals/matches into RFC1951-compliant bitstream.
- **Risks/study notes:** Subtle state machine around deferred EOB and header reuse; mistakes can create malformed streams. Performance depends on inlined hot loops and buffer flush thresholds.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/huffman_code.go`
- **Purpose:** Huffman code construction and fixed-table generation.
- **Important symbols/config:** `hcode`, `huffmanEncoder`, fixed encoders (`fixedLiteralEncoding`, `fixedOffsetEncoding`), `generate`, `bitCounts`, `assignEncodingAndSize`, histogram helpers.
- **Dependencies:** Custom sorters (`sortByFreq`, `sortByLiteral`), `math/bits`.
- **Integration role:** Produces canonical Huffman codes for dynamic blocks and provides bit-length estimators used in block decision logic.
- **Risks/study notes:** Tree completeness checks are correctness-critical; special handling for tiny symbol sets (<=2) and degenerate trees should be preserved in any refactor.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/huffman_sortByFreq.go`
- **Purpose:** Frequency+literal tie-break sorter for Huffman node preparation.
- **Important symbols/config:** Introsort-style pipeline (`quickSortByFreq`, pivoting, insertion sort fallback).
- **Dependencies:** `literalNode` from `huffman_code.go`, `heapSort`/`maxDepth` from literal sorter file.
- **Integration role:** Ensures stable canonical ordering input for Huffman tree construction by frequency.
- **Risks/study notes:** Comparator precedence is compact and easy to misread; tie-break behavior (literal order) affects deterministic code assignment.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/huffman_sortByLiteral.go`
- **Purpose:** Literal-order sorter used during canonical Huffman code assignment.
- **Important symbols/config:** Introsort + heapsort + insertion sort (`sortByLiteral`, `doPivot`, `heapSort`, `maxDepth`).
- **Dependencies:** `literalNode`.
- **Integration role:** Final per-bit-length ordering step before assigning canonical code values.
- **Risks/study notes:** Shared sorting utilities are performance-sensitive and low-level; off-by-one/pivot bugs would cascade into invalid encodings.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/inflate.go`
- **Purpose:** Main DEFLATE decompressor implementation and public reader APIs.
- **Important symbols/config:** `decompressor` state machine (`step`, `nextBlock`, `copyData`, Huffman decode paths), `huffmanDecoder` table builder, options (`WithPartialBlock`, `WithDict`), `Resetter` support.
- **Dependencies:** `dictDecoder`, generated block decoders (`inflate_gen.go`), stdlib `compress/flate` error aliases.
- **Integration role:** Runtime decode engine for `NewReader/NewReaderDict`; handles block parsing, dynamic Huffman tree reading, and output flushing.
- **Risks/study notes:** Bit-buffer correctness (`b/nb`) and Huffman table completeness checks are central. Corruption handling is explicit and should be preserved for safety/interoperability.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/inflate_gen.go`
- **Purpose:** Generated specialized Huffman block decode routines for concrete reader types (`bytes.Buffer`, `bytes.Reader`, `bufio.Reader`, `strings.Reader`, generic).
- **Important symbols/config:** Per-reader functions (`huffmanBytesBuffer`, etc.), shared state transitions (`stateInit/stateDict`), `huffmanBlockDecoder` dispatcher.
- **Dependencies:** `decompressor`/`dictDecoder`/Huffman tables from `inflate.go`.
- **Integration role:** Hot-path decode specialization to reduce interface overhead and improve inlining/perf.
- **Risks/study notes:** Generated duplication means bug fixes must target generator workflow; manual edits are overwritten. Keep behavior parity across all variants.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level1.go`
- **Purpose:** Fast encoder level 1 (speed-prioritized, simple match search).
- **Important symbols/config:** `fastEncL1`, 5-byte hashing, skip heuristics, match extension/backtracking, token emission.
- **Dependencies:** `fastGen`, `tokens`, `matchLen`, LE load helpers.
- **Integration role:** Selected by `newFastEnc(1)` for fastest compression mode with lower ratio.
- **Risks/study notes:** Aggressive skipping may miss matches; boundary logic around `sLimit`/`nextEmit` and short input fast-fail impacts correctness/perf.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level2.go`
- **Purpose:** Fast encoder level 2 with broader table and better cross-block match reuse than level 1.
- **Important symbols/config:** `fastEncL2`, large hash table (`bTableBits`), periodic hash updates in matched regions.
- **Dependencies:** Same as level1 via `fastGen`.
- **Integration role:** `newFastEnc(2)` compromise: modest slowdown for improved ratio.
- **Risks/study notes:** More aggressive table maintenance increases complexity; stale offset rebasing bugs would affect long streams.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level3.go`
- **Purpose:** Fast encoder level 3 with dual-candidate lookup (`Cur` + `Prev`) per hash entry.
- **Important symbols/config:** `fastEncL3`, `tableEntryPrev`, longest-of-two candidate selection.
- **Dependencies:** `fastGen`, token API.
- **Integration role:** Improves match quality over level2 while keeping fast-path characteristics.
- **Risks/study notes:** Candidate validity checks around max offset are subtle; wrong tie decisions mostly hurt ratio but can also risk invalid distance if bounds regress.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level4.go`
- **Purpose:** Fast encoder level 4 using short+long hash tables to balance quick 4-byte and longer-context matches.
- **Important symbols/config:** `fastEncL4`, `table` + `bTable`, `hashLen(4)` + `hash7`.
- **Dependencies:** `fastGen`, match helpers.
- **Integration role:** Middle fast level with stronger match discovery and still bounded complexity.
- **Risks/study notes:** Two-table coherence and candidate switching logic are easy regression points; periodic reindex loops are perf-critical.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level5.go`
- **Purpose:** Fast encoder level 5 with dual long candidates and match-improvement heuristics; also provides custom-window variant.
- **Important symbols/config:** `fastEncL5`, `fastEncL5Window`, long-candidate comparison, end-of-match recheck, custom `maxOffset`.
- **Dependencies:** `fastGen`, tokens, hash/match helpers.
- **Integration role:** Default fast profile (`DefaultCompression` maps to level 5 in this fork) and backing for `NewWriterWindow`.
- **Risks/study notes:** Most complex fast path; custom-window path duplicates logic and has separate reset/addBlock/matchlen methods, so divergence risk is high.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/level6.go`
- **Purpose:** Fast encoder level 6 with additional repeat-distance heuristics and denser long-hash indexing.
- **Important symbols/config:** `fastEncL6`, `repeat` distance reuse, extended candidate checks.
- **Dependencies:** `fastGen` and shared token/hash machinery.
- **Integration role:** Highest “fast” level before advanced lazy mode (levels 7–9).
- **Risks/study notes:** Heuristic-heavy path can be brittle for corner inputs; verify distance bounds whenever repeat logic is touched.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/matchlen_generic.go`
- **Purpose:** Generic byte-prefix match-length primitive.
- **Important symbols/config:** `matchLen(a,b)` with 8-byte XOR+`TrailingZeros64` fast path then byte tail scan.
- **Dependencies:** `internal/le`, `math/bits`.
- **Integration role:** Fundamental primitive used by both fast and advanced match search paths.
- **Risks/study notes:** Assumes caller passes `a` as shortest slice; violating this can panic/out-of-bounds in callers.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/regmask_amd64.go`
- **Purpose:** amd64-specific shift masks exploiting x86 shift semantics (`mod register size`).
- **Important symbols/config:** `reg*SizeMask*` constants set to bit-width-1 masks.
- **Dependencies:** Used in bit-buffer and hash shift operations across encode/decode code.
- **Integration role:** Prevents incorrect variable-shift behavior and helps branchless codegen on amd64.
- **Risks/study notes:** Architecture-specific assumptions; mismatch with other builds would cause silent bit math bugs.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/regmask_other.go`
- **Purpose:** Non-amd64 fallback shift masks.
- **Important symbols/config:** masks are all-ones for relevant widths (no mod-shift workaround needed).
- **Dependencies:** Same callsites as amd64 file, selected by build tags.
- **Integration role:** Keeps shared code portable across non-amd64 architectures.
- **Risks/study notes:** Build-tag split must remain aligned with asm/CPU assumptions elsewhere.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/stateless.go`
- **Purpose:** Stateless compression API/writer that does not retain inter-write compressor state.
- **Important symbols/config:** `NewStatelessWriter`, `StatelessDeflate`, pools (`bitWriterPool`, `tokensPool`), block/dict limits (`maxStatelessBlock`, `maxStatelessDict`), `statelessEnc`.
- **Dependencies:** Reuses `huffmanBitWriter`, `tokens`, LE helpers; separate small hash encoder path.
- **Integration role:** Useful for low-state or one-shot block compression scenarios; emits valid DEFLATE with optional dictionary context.
- **Risks/study notes:** Compression ratio depends strongly on write size; dictionary truncation (8KB) is intentional and should be understood by callers.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/flate/token.go`
- **Purpose:** Token model for literals/matches, histograms, entropy estimates, and serialization helpers.
- **Important symbols/config:** Token bit layout (`lengthShift`, `typeMask`), `tokens` struct histograms, code tables (`lengthCodes`, `offsetCodes`), APIs (`AddLiteral`, `AddMatch`, `AddMatchLong`, `AddEOB`, `EstimatedBits`).
- **Dependencies:** Consumed by encoders and `huffmanBitWriter`; uses extra-bit tables from Huffman writer code.
- **Integration role:** Central intermediate representation between LZ match finders and final Huffman bitstream writer.
- **Risks/study notes:** `n` bound and histogram consistency are critical; `EstimatedBits` is heuristic and influences block-mode decisions, so tuning can shift speed/ratio behavior.

