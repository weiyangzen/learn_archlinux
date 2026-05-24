# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/decompress_generic.go

Source group: `group-037324-ad55ed89d6df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/.gitignore`
- **Purpose:** Excludes a local fuzz artifact (`/huff0-fuzz.zip`) from VCS.
- **Integration role:** Keeps fuzzing outputs from polluting vendored source history.
- **Risk:** If fuzz corpora are only kept in this ignored file, reproducibility depends on out-of-repo storage.
- **Study note:** Indicates fuzz testing exists for this package, even if harness files are not in this slice.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/README.md`
- **Purpose:** User-facing contract for Huff0 block compression/decompression APIs.
- **Important API symbols/config:** `Compress1X`, `Compress4X`, `ReadTable`, `Decompress1X`, `Decompress4X`, `Scratch`, `ReusePolicy`, and expected errors (`ErrIncompressible`, `ErrUseRLE`, `ErrTooBig`).
- **Dependencies:** Conceptual tie to zstd Huffman stage and optional composition after dictionary coders.
- **Integration role:** Defines block semantics: independent blocks, caller-managed framing, checksums, and table reuse signaling.
- **Risks:** No built-in integrity checks; successful decode does not guarantee original data validity.
- **Study note:** `Scratch.Out` reuse is a key lifecycle hazard if caller retains old output slices.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/bitreader.go`
- **Purpose:** Reverse bitstream readers used by decode hot paths.
- **Important symbols/config:** `bitReaderBytes` (byte-peek path), `bitReaderShifted` (bit-peek path), `init`, `fillFast`, `fill`, `advance`, `remaining`, `close`.
- **Dependencies:** `internal/le` for little-endian loads; `highBit32` for end-marker alignment.
- **Integration role:** Shared primitive under 1X/4X decode implementations (Go + asm-assisted wrappers).
- **Risks:** Strict assumptions on end marker and stream completeness; malformed input triggers EOF/corruption errors.
- **Study note:** `bitReaderBytes` vs `bitReaderShifted` exists to optimize different lookup strategies (`peekByteFast` vs `peekBitsFast`).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/bitwriter.go`
- **Purpose:** Bit-packing writer for Huffman code emission.
- **Important symbols/config:** `bitWriter`, `encSymbol`, `encTwoSymbols`, `encFourSymbols`, `flush32`, `flushAlign`, `close` (adds 1-bit end mark).
- **Dependencies:** Consumes `cTable`/`cTableEntry` produced by compressor table build.
- **Integration role:** Core encoder primitive used by `compress1xDo` and then `compress4X`.
- **Risks:** Callers must flush often enough; methods intentionally skip overflow checks for speed.
- **Study note:** Encodes from end of source backwards to match reverse-reading decoder model.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/compress.go`
- **Purpose:** Main compression pipeline and Huffman table construction.
- **Important symbols/config:** `Compress1X`, `Compress4X`, shared `compress(...)`, `EstimateSizes`, reuse policies, `WantLogLess`, `countSimple`, `buildCTable`, `huffSort`, `setMaxHeight`.
- **Dependencies:** `Scratch` state from `huff0.go`; `bitWriter`; math/runtime/sync for size limits and optional parallel path.
- **Integration role:** Produces table+payload block format and controls table reuse economics against previous block state.
- **Risks:** Many “normal” non-nil errors (`ErrIncompressible`, `ErrUseRLE`) must be handled upstream; reuse decisions are heuristic and can reject borderline blocks.
- **Study note:** `compress4Xp` exists but is compile-disabled (`if false`) in this file; main path is currently non-parallel 4-way splitting.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/decompress.go`
- **Purpose:** Table parsing and portable decode logic, especially optimized paths for tableLog `<= 8`.
- **Important symbols/config:** `ReadTable`, `Decoder`, `Decompress1X/4X` (Scratch wrappers), `decompress1X8Bit`, `decompress4X8bit`, `dEntrySingle.entry` packing (low bits = nBits, high byte = symbol).
- **Dependencies:** `fse.Decompress` for compressed table weights; bit readers; `sync.Pool` for temp `[4][256]byte` buffers.
- **Integration role:** Consumes encoder output format (optional jump table for 4X, end-marked reverse bitstreams), reconstructs decode table and emits bytes.
- **Risks:** Corruption checks are strong for bounds/shape, but no cryptographic integrity; caller must cap output (`MaxDecodedSize`) and know expected size for 4X.
- **Study note:** `matches` is a debug validator comparing coding/decoding table consistency.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/decompress_amd64.go`
- **Purpose:** amd64 specialization wiring to assembly decode loops.
- **Important symbols/config:** Build tag `amd64 && !appengine && !noasm && gc`; asm entrypoints (`decompress4x_main_loop_amd64`, `decompress4x_8b_main_loop_amd64`, `decompress1x_main_loop_amd64`, BMI2 variant), `fallback8BitSize = 800`.
- **Dependencies:** `internal/cpuinfo` for BMI2 dispatch; `bitReaderShifted`; shared decode table.
- **Integration role:** Replaces generic inner loops for performance while preserving same API behavior and error contracts.
- **Risks:** Architecture-specific correctness/perf coupling; wrong context layout would break asm interface.
- **Study note:** Uses Go fallback for small 8-bit-table outputs where asm overhead is not worthwhile.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/decompress_amd64.s`
- **Purpose:** Generated hot-loop assembly for 1X/4X decode on amd64.
- **Important symbols/config:** Context-struct field offsets are hardcoded; loops decode multiple symbols per iteration; `ctx.decoded = -1` sentinel for max-output overflow.
- **Dependencies:** Must match `decompress*_Context` structs and bitreader layout exactly.
- **Integration role:** Critical throughput engine used by `decompress_amd64.go`.
- **Risks:** High maintenance risk if Go struct definitions change; file is generated and should not be hand-edited.
- **Study note:** Contains both generic shift ops and BMI2-optimized (`SHLXQ/SHRXQ`) 1X path.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/decompress_generic.go`
- **Purpose:** Non-asm fallback for all unsupported build targets/configurations.
- **Important symbols/config:** Build tag `!amd64 || appengine || !gc || noasm`; `Decoder.Decompress4X` and `Decoder.Decompress1X` pure-Go implementations.
- **Dependencies:** `bitReaderShifted`, shared decode table, pooled temp buffers.
- **Integration role:** Functional baseline and portability path; mirrors asm-enabled behavior and corruption checks.
- **Risks:** Lower performance; still relies on caller-provided destination capacity correctness.
- **Study note:** 4X generic main loop decodes 2 symbols/stream/iteration (vs asm variants decoding more).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/huff0/huff0.go`
- **Purpose:** Package core types/constants/errors and scratch lifecycle management.
- **Important symbols/config:** `BlockSizeMax`, `tableLogMax/default/min`, `ReusePolicy*`, `Scratch` fields (`Out`, `OutTable`, `OutData`, `MaxDecodedSize`, table state), `prepare`, `TransferCTable`, `cTable.write`, `estimateSize`, `minSize`.
- **Dependencies:** `fse` package for table-weight compression; `math/bits` for bit utilities.
- **Integration role:** Central state container bridging compress/decompress flows and table reuse across blocks.
- **Risks:** `Scratch` is mutable and not concurrency-safe by design; incorrect reuse of `Out`/table state can corrupt higher-level framing logic.
- **Study note:** Table serialization chooses FSE-compressed weights when smaller, else nibble-packed raw weights, matching `ReadTable` dual parse path.

