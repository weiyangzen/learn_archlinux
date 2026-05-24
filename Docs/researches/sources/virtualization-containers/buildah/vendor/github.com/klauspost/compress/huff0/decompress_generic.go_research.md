# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/decompress_generic.go

Source group: `group-027720-3d0b7c5e7fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/.gitignore`
- **Purpose:** Excludes local fuzz artifact `huff0-fuzz.zip` from version control.
- **Configuration signal:** Indicates fuzzing is/was part of maintenance workflow.
- **Integration role:** Repo hygiene only; no runtime impact.
- **Risk:** Fuzz corpus/results are not preserved in git by default, so reproducing historical fuzz findings may require separate artifact storage.
- **Study notes:** If auditing robustness, look for external fuzz harnesses/corpora not tracked here.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/README.md`
- **Purpose:** Defines API contract and operational model for Huff0 block compression/decompression.
- **Important symbols/config:** `Compress1X`, `Compress4X`, `Decompress1X`, `Decompress4X`, `ReadTable`, `Scratch`, `ReusePolicy`, `Decoder`; normal-return errors include `ErrIncompressible`, `ErrUseRLE`, `ErrTooBig`.
- **Dependencies/context:** Positions Huff0 as entropy stage (often after dictionary/LZ stage) and explicitly references zstd integration.
- **Integration role:** Caller must manage block framing, table-reuse signaling, checksums/integrity, and expected decoded size.
- **Risk:** Successful decode does **not** imply data integrity; table-reuse metadata is out-of-band and must be tracked correctly by caller.
- **Study notes:** Treat `Scratch` lifecycle and `Out` reuse rules as critical to avoid accidental buffer aliasing/data overwrite.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/bitreader.go`
- **Purpose:** Reverse-direction bitstream readers used by decompression paths.
- **Important symbols/config:** `bitReaderBytes` (byte-peek path), `bitReaderShifted` (bit-peek path), `init`, `fillFast`, `fill`, `advance`, `remaining`, `finished`, `close`.
- **Dependencies:** `internal/le` for little-endian loads; `highBit32` for end-bit alignment.
- **Integration role:** Core primitive for all decode loops (generic and asm-assisted wrappers).
- **Risk:** Stream correctness depends on final alignment bit and strict `close()` checks; subtle off/by-shift logic can misdecode silently if caller skips close/error handling.
- **Study notes:** Reader consumes from end toward start; last non-zero bit in final byte anchors stream start.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/bitwriter.go`
- **Purpose:** Bit-level writer for Huff0 encoding output.
- **Important symbols/config:** `bitWriter`, `addBits16Clean`, `encSymbol`, `encTwoSymbols`, `encFourSymbols`, `flush32`, `flushAlign`, `close` (writes terminal alignment bit).
- **Dependencies:** Uses `cTable` entries (`val`, `nBits`) from compressor table construction.
- **Integration role:** Used by `compress1xDo` and indirectly by `Compress1X/4X`.
- **Risk:** Methods assume caller flush discipline; overflow prevention is caller-managed (`flush32` before packing more bits).
- **Study notes:** Encoding is LSB-first at byte level; end marker is mandatory for reverse reader alignment.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/compress.go`
- **Purpose:** Main compression orchestration, table reuse decisions, table construction, and 1X/4X block encoding.
- **Important symbols/config:** `Compress1X`, `Compress4X`, `compress`, `EstimateSizes`, `countSimple`, `buildCTable`, `huffSort`, `setMaxHeight`, `ReusePolicy*`, `WantLogLess`, `ErrIncompressible`/`ErrUseRLE`.
- **Dependencies:** `bitWriter`; scratch state from `huff0.go`; optional parallel helper `compress4Xp`; math/runtime/sync.
- **Integration role:** Produces output that may include table header + data, and emits whether previous table was reused (`reUsed`).
- **Risk:** Many legitimate non-nil error outcomes are control-flow (not fatal bugs); incorrect caller handling can regress compression pipeline behavior. Table-reuse policies strongly affect ratio/compatibility expectations.
- **Study notes:** Huffman tree uses packed `nodeElt` and height normalization; this is the densest correctness surface for encoder logic.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/decompress.go`
- **Purpose:** Table parsing and Go decode implementations (especially tablelog `<=8` fast paths), plus stateless `Decoder`.
- **Important symbols/config:** `ReadTable`, `Decoder`, `Decompress1X/4X`, `decompress1X8Bit*`, `decompress4X8bit*`, `dEntrySingle.entry` layout (`nbits` + symbol), `MaxDecodedSize` enforcement.
- **Dependencies:** `fse` package for compressed Huffman-weight decoding; bit readers; `sync.Pool` temp buffers.
- **Integration role:** Converts encoded table representation into full decode table and executes block decode with corruption guards.
- **Risk:** Requires exact framing and destination capacity contract; many corruption checks are structural, not cryptographic integrity checks.
- **Study notes:** Decode table is expanded to full size for branch reduction; 4X path interleaves streams and writes strided outputs.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/decompress_amd64.go`
- **Purpose:** amd64 specialization glue selecting assembly main loops for `Decoder.Decompress1X/4X`.
- **Important symbols/config:** Build tag `amd64 && !appengine && !noasm && gc`; `decompress4xContext`, `decompress1xContext`; `fallback8BitSize`; BMI2 path selection via `cpuinfo.HasBMI2()`.
- **Dependencies:** Generated asm entry points in `decompress_amd64.s`; `bitReaderShifted`; decode table.
- **Integration role:** High-performance hot path on supported amd64 builds, with Go remainder decoding for tail data.
- **Risk:** Architecture/build-tag divergence can cause behavior/perf differences between platforms; asm and Go paths must stay semantically aligned.
- **Study notes:** 8-bit-table workloads can intentionally fall back to Go for small outputs due to overhead tradeoff.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/decompress_amd64.s`
- **Purpose:** Generated assembly implementing main decode loops for amd64 (`Decompress1X`, `Decompress4X`, plus 8-bit variant and BMI2 variant).
- **Important symbols/config:** `decompress4x_main_loop_amd64`, `decompress4x_8b_main_loop_amd64`, `decompress1x_main_loop_amd64`, `decompress1x_main_loop_bmi2`; sentinel `-1` decoded count for max-size error.
- **Dependencies:** Context struct field offsets from Go code; table-entry packing assumptions.
- **Integration role:** Core throughput engine for amd64 decode.
- **Risk:** Hand-tuned/generated asm is brittle to struct layout changes; correctness depends on generator and tight coupling with Go-side context definitions.
- **Study notes:** File is generated (`gen.go`), so fixes should target generator, not manual asm edits.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/decompress_generic.go`
- **Purpose:** Portable non-asm implementation of `Decoder.Decompress1X/4X`.
- **Important symbols/config:** Build tag `!amd64 || appengine || !gc || noasm`; uses `use8BitTables` gate and `decompress*8bit` helpers.
- **Dependencies:** `bitReaderShifted`, decode tables, pooled temp buffers.
- **Integration role:** Functional fallback across unsupported architectures/toolchains or explicit `noasm`.
- **Risk:** Different loop structure vs asm path means perf and edge-case regressions can hide if tests don’t cover both build variants.
- **Study notes:** Shares the same framing/stride logic as amd64 path; good reference for understanding semantics without assembly.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/huff0/huff0.go`
- **Purpose:** Package-level definitions: limits/errors, `Scratch` state, prep/reset logic, table serialization/estimation helpers.
- **Important symbols/config:** `BlockSizeMax`, `tableLogMax/default/min`, `ReusePolicy*`, `Scratch` fields (`Out`, `OutTable`, `OutData`, `MaxDecodedSize`, `TableLog`, `Reuse`, `WantLogLess`), `prepare`, `TransferCTable`, `cTable.write`, `estTableSize`, `estimateSize`, `minSize`, `highBit32`.
- **Dependencies:** `fse` for table-weight compression; math/bits/sync.
- **Integration role:** Shared state/config backbone used by both compress and decompress paths.
- **Risk:** `Scratch` is stateful and reusable for performance; misuse across concurrent/independent operations can cause subtle behavior coupling.
- **Study notes:** Table header encoding chooses between FSE-compressed weights and raw 4-bit packed weights; this is key to wire-format compatibility.

