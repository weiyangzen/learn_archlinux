# Research: sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/decompress_generic.go

Source group: `group-033513-5774b7fea726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/.gitignore`
- **Purpose:** Excludes local fuzz corpus artifact `huff0-fuzz.zip` from version control.
- **Important symbols/configuration:** Single ignore rule for a zip file at package root.
- **Dependencies:** None.
- **Integration role:** Keeps test/fuzz byproducts out of vendored source snapshots.
- **Risks:** If fuzz inputs are only stored there, they are easy to lose unless preserved elsewhere.
- **Study notes:** Indicates this package has/had fuzzing workflow, useful when auditing robustness.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/README.md`
- **Purpose:** User-level contract for Huff0 block compression/decompression API in Go.
- **Important symbols/configuration:** `Compress1X`, `Compress4X`, `ReadTable`, `Decompress1X`, `Decompress4X`, `Scratch`, `ReusePolicy`, `ErrIncompressible`, `ErrUseRLE`, `ErrTooBig`.
- **Dependencies:** Conceptually tied to zstd Huff0 format and optional FSE-compressed table representation.
- **Integration role:** Explains how callers must manage block boundaries, table reuse metadata, and integrity checks externally.
- **Risks:** Explicitly warns decode success is not integrity proof; no built-in checksum/authentication.
- **Study notes:** Critical for understanding expected “normal” error returns and `Scratch.Out` reuse hazards.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/bitreader.go`
- **Purpose:** Reverse bitstream readers used by Huff0 decoders (`bitReaderBytes` and `bitReaderShifted`).
- **Important symbols/configuration:** `init`, `fillFastStart`, `fillFast`, `fill`, `peekByteFast`/`peekBitsFast`, `advance`, `remaining`, `finished`, `close`; end marker is highest set bit in final byte.
- **Dependencies:** `internal/le` for LE loads; `errors`, `fmt`, `io`.
- **Integration role:** Core primitive behind 1X/4X decoding loops in Go and asm paths.
- **Risks:** Boundary logic is delicate (`off` arithmetic, shift masks, `bitsRead` invariants); malformed input can trigger EOF/corruption paths.
- **Study notes:** `bitReaderShifted` supports variable-width top-bit peeks, enabling high-performance table lookup for `tableLog` up to 11.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/bitwriter.go`
- **Purpose:** Bit accumulator for Huff0 encoding, writing LSB-first bytes.
- **Important symbols/configuration:** `addBits16Clean`, `encSymbol`, `encTwoSymbols`, `encFourSymbols`, `flush32`, `flushAlign`, `close` (adds 1-bit end mark).
- **Dependencies:** Internal `cTable`/`cTableEntry`.
- **Integration role:** Used by compressor hot path (`compress1xDo`) to emit packed symbol codes and stream terminator.
- **Risks:** Methods are “unsafe by contract” (caller must flush often enough and ensure valid bit widths); misuse can silently corrupt output.
- **Study notes:** `encFourSymbols`/`encTwoSymbols` are micro-optimizations to reduce per-symbol overhead in tight loops.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/compress.go`
- **Purpose:** Main compression pipeline, table reuse policy handling, Huffman table construction, size estimation, and 1X/4X encoding.
- **Important symbols/configuration:** `Compress1X`, `Compress4X`, `compress`, `EstimateSizes`, `ReusePolicy*`, `WantLogLess`, `buildCTable`, `setMaxHeight`, `huffSort`, `countSimple`, `canUseTable`, `nodeElt`.
- **Dependencies:** `math`, `runtime`, `sync`, plus package internals (`bitWriter`, `Scratch`, tables).
- **Integration role:** Produces Huff0 blocks compatible with decoder; optionally prefixes serialized table and can reuse previous table state from `Scratch`.
- **Risks:** Many incompressible exits are expected behavior; callers must handle `ErrUseRLE`/`ErrIncompressible`. `compress4Xp` exists but main branch is disabled (`if false`) in current path.
- **Study notes:** `compress4X` writes a 6-byte jump table (3 little-endian 16-bit lengths); each segment output must fit `uint16`, otherwise block is rejected.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/decompress.go`
- **Purpose:** Table parsing and generic decode core, especially optimized paths for `tableLog <= 8`.
- **Important symbols/configuration:** `ReadTable`, `Decoder`, `dTable`/`dEntrySingle`, `Decompress1X`/`Decompress4X` on `Scratch` (deprecated wrappers), `decompress1X8Bit*`, `decompress4X8bit*`, `matches`.
- **Dependencies:** `github.com/klauspost/compress/fse`, `sync`, `io`, `errors`, `fmt`.
- **Integration role:** Reconstructs Huffman decode table from block header, then decodes compressed data streams (single or 4-way interleaved).
- **Risks:** Strict corruption checks can fail on malformed/truncated inputs; output-size caps enforced via `ErrMaxDecodedSizeExceeded`. No integrity/auth check beyond structural validity.
- **Study notes:** Decoder stores symbol+nbits packed in `uint16` entries; full-size table allocation avoids bounds checks in hot loops.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/decompress_amd64.go`
- **Purpose:** amd64-specialized dispatch and glue to assembly decode loops for 1X/4X.
- **Important symbols/configuration:** Build tags `amd64 && !appengine && !noasm && gc`; asm entry points (`decompress4x_main_loop_amd64`, `decompress4x_8b_main_loop_amd64`, `decompress1x_main_loop_amd64`, `decompress1x_main_loop_bmi2`); `fallback8BitSize=800`; `cpuinfo.HasBMI2()`.
- **Dependencies:** `internal/cpuinfo`, asm file, `bitReaderShifted`.
- **Integration role:** Chooses fastest decode path by architecture, tableLog, output size, and CPU features.
- **Risks:** ABI/struct-layout coupling with asm contexts is fragile; any field layout drift can break decoding.
- **Study notes:** Small 8-bit-table outputs intentionally use Go path because overhead can beat asm below threshold.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/decompress_amd64.s`
- **Purpose:** Generated amd64 assembly implementing hot loops for Huff0 decode (1X/4X, plus BMI2 variant).
- **Important symbols/configuration:** `decompress4x_main_loop_amd64`, `decompress4x_8b_main_loop_amd64`, `decompress1x_main_loop_amd64`, `decompress1x_main_loop_bmi2`; sentinel decoded value `-1` for max-size overflow.
- **Dependencies:** Must match Go context structs in `decompress_amd64.go`; generated by `gen.go`.
- **Integration role:** Performance-critical inner loops for high-throughput decompression in x86_64 builds.
- **Risks:** Hand/auto-generated low-level code is hard to audit; subtle register/offset errors would be catastrophic. Must not edit directly without regenerating.
- **Study notes:** Loops decode multiple symbols per iteration and coalesce writes for cache/memory efficiency.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/decompress_generic.go`
- **Purpose:** Portable fallback implementations of `Decoder.Decompress1X` and `Decoder.Decompress4X` when asm is unavailable.
- **Important symbols/configuration:** Build tags `!amd64 || appengine || !gc || noasm`; uses `use8BitTables` branch for small table logs.
- **Dependencies:** Package internals (`bitReaderShifted`, decode table, pooled buffers); `errors`, `fmt`.
- **Integration role:** Functional baseline across architectures/runtimes; behavior mirrors amd64 path semantics.
- **Risks:** Lower performance than asm; still relies on careful bounds/overrun checks to detect corruption.
- **Study notes:** 4X path interleaves streams in pairs and writes into four output quarters (`dstEvery`).

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/huff0/huff0.go`
- **Purpose:** Package-level definitions: constants, errors, `Scratch` state, preparation, table serialization/estimation helpers, and utility bit ops.
- **Important symbols/configuration:** `BlockSizeMax`, `tableLogMax=11`, `minTablelog=5`, errors (`ErrTooBig`, `ErrIncompressible`, etc.), `ReusePolicy`, `Scratch.prepare`, `TransferCTable`, `cTable.write`, `cTable.estTableSize`, `estimateSize`, `minSize`, `highBit32`.
- **Dependencies:** `fse` package for optional weight compression; `math`, `math/bits`, `sync`.
- **Integration role:** Shared state/config backbone for both compression and decompression paths; enforces block/table limits aligned with zstd Huffman constraints.
- **Risks:** `Scratch` is stateful and reused; concurrent or incorrect reuse can cause data races/corruption if caller mishandles `Out`/table lifetimes.
- **Study notes:** Table headers may be raw 4-bit packed weights or FSE-compressed weights; this dual format is central to `ReadTable` compatibility.

