# Research: sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/decompress_generic.go

Source group: `group-035302-4f3af8b6cbb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/.gitignore`
- **Purpose:** Excludes local fuzz artifact `huff0-fuzz.zip` from VCS.
- **Integration role:** Keeps vendor tree clean while allowing local fuzzing.
- **Risk:** Minimal; if fuzz outputs are renamed, they may accidentally be committed.
- **Study notes:** Check fuzz harness location to confirm this ignore still matches current artifact names.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/README.md`
- **Purpose:** User-facing contract for block-level Huff0 encode/decode APIs and expected error handling.
- **Important symbols/configuration:** `Compress1X`, `Compress4X`, `ReadTable`, `Decompress1X`, `Decompress4X`, `Scratch`, `ReusePolicy`, `ErrIncompressible`, `ErrUseRLE`, `ErrTooBig`.
- **Dependencies:** Positions Huff0 as entropy stage (often with zstd or after dictionary/LZ coders).
- **Integration role:** Defines operational expectations: caller tracks block boundaries, table reuse metadata, and integrity checks externally.
- **Risks:** Explicitly no integrity protection; successful decode does not prove original data validity.
- **Study notes:** Compare README guarantees against Podman call sites (especially checksum handling and table-reuse metadata persistence).

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/bitreader.go`
- **Purpose:** Reverse bitstream readers used by decoders; handles Huff0 end-mark alignment.
- **Important symbols/configuration:** `bitReaderBytes`, `bitReaderShifted`, `init`, `fillFast`, `fill`, `advance`, `remaining`, `close`; sentinel last-set-bit semantics.
- **Dependencies:** `internal/le` for little-endian loads; `io` errors for EOF signaling.
- **Integration role:** Core primitive for all 1X/4X decode loops (Go + asm paths).
- **Risks:** Delicate `bitsRead/off` invariants; malformed streams can trigger leftover-bit or unexpected EOF errors.
- **Study notes:** Track why two readers exist: byte-peek optimized path (`<=8` table log) vs shifted top-bit peek path (general path/asm compatibility).

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/bitwriter.go`
- **Purpose:** Bit packing for Huff0 encoder output with LSB-first byte order and final end mark.
- **Important symbols/configuration:** `bitWriter`, `addBits16Clean`, `encSymbol`, `encTwoSymbols`, `encFourSymbols`, `flush32`, `flushAlign`, `close`.
- **Dependencies:** Relies on prebuilt compression table entries (`cTableEntry`).
- **Integration role:** Low-level writer used by `compress1xDo` and indirectly by 4X segment compression.
- **Risks:** Callers must flush frequently enough; methods are intentionally “unsafe-fast” and assume valid bit widths.
- **Study notes:** Validate assumptions around max bits per batched symbol path when table log changes.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/compress.go`
- **Purpose:** Main compression control flow: histogram, table reuse policy, table build, block encoding (1X/4X).
- **Important symbols/configuration:** `Compress1X`, `Compress4X`, `compress`, `EstimateSizes`, `ReusePolicy*`, `WantLogLess`, `countSimple`, `buildCTable`, `setMaxHeight`.
- **Dependencies:** `math`, `runtime`, `sync`; shared `Scratch` state from `huff0.go`.
- **Integration role:** Produces encoded block + optional table header; decides when data is incompressible or should use RLE externally.
- **Risks:** Reuse-policy interactions can silently drop candidates; strict size gating may return `ErrIncompressible` despite valid encoding; `Scratch` reuse is stateful.
- **Study notes:** Follow table-generation pipeline (`huffSort` → tree build → height normalization) since it drives both ratio and compatibility.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/decompress.go`
- **Purpose:** Table parsing/building and Go decode engines, including specialized fast paths for small table logs.
- **Important symbols/configuration:** `ReadTable`, `Decoder`, `decompress1X8Bit`, `decompress4X8bit`, `ErrMaxDecodedSizeExceeded`, `dt.single` layout (`entry` packs nbits+symbol).
- **Dependencies:** `fse` for compressed table weights; `sync.Pool` for temporary 4x256 buffers.
- **Integration role:** Converts on-wire Huff0 table representation into decode tables and exposes stateless decoder instances for concurrency.
- **Risks:** Capacity-based output contract is easy to misuse; many corruption checks depend on precise offsets/remaining bits; no cryptographic integrity.
- **Study notes:** Key concept is split format: first table (possibly FSE-compressed), then raw Huff0 bitstreams; verify caller always knows exact destination size.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/decompress_amd64.go`
- **Purpose:** amd64-specific dispatch to assembly decode loops for high-throughput 1X/4X decode.
- **Important symbols/configuration:** `Decompress4X`, `Decompress1X`, asm entrypoints, `decompress4xContext`, `decompress1xContext`, `fallback8BitSize`, BMI2 branch via `cpuinfo.HasBMI2()`.
- **Dependencies:** `internal/cpuinfo`; build tags `amd64 && !appengine && !noasm && gc`.
- **Integration role:** Replaces generic hot loops while preserving same safety checks and tail decoding logic in Go.
- **Risks:** Go/asm context-struct layout coupling is fragile; any struct field/order change can corrupt decoding.
- **Study notes:** If debugging wrong output on amd64 only, compare behavior with `noasm` build to isolate asm vs logic issues.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/decompress_amd64.s`
- **Purpose:** Generated assembly implementing core decode loops for 1X/4X, including BMI2 variant.
- **Important symbols/configuration:** `decompress4x_main_loop_amd64`, `decompress4x_8b_main_loop_amd64`, `decompress1x_main_loop_amd64`, `decompress1x_main_loop_bmi2`, sentinel `-1` for max-size error.
- **Dependencies:** Assumes exact memory layout of Go context structs and bitreader fields.
- **Integration role:** Performance-critical inner loops that decode multiple symbols per iteration with reduced bounds-check overhead.
- **Risks:** Hard to audit/modify; regeneration required (`gen.go`) and manual edits are unsafe; subtle register/offset bugs can be catastrophic.
- **Study notes:** Treat as generated artifact; review corresponding generator and Go context definitions before any change.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/decompress_generic.go`
- **Purpose:** Portable fallback implementations of `Decoder.Decompress1X/4X` for non-asm targets.
- **Important symbols/configuration:** Build tags `!amd64 || appengine || !gc || noasm`; `use8BitTables` fast path; 4-stream interleaved decode with pooled buffers.
- **Dependencies:** `bitReaderShifted`, shared decode table in `Decoder`.
- **Integration role:** Functional baseline and behavioral reference for asm implementations.
- **Risks:** Still relies on strict output-capacity contract and exact block framing; overrun checks are correctness-critical.
- **Study notes:** Useful for understanding algorithm clearly before reading asm version.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/huff0/huff0.go`
- **Purpose:** Core package definitions: constants, errors, `Scratch` lifecycle, table serialization/estimation utilities.
- **Important symbols/configuration:** `BlockSizeMax`, `tableLogMax/minTablelog`, `ReusePolicy`, `Scratch.prepare`, `TransferCTable`, `cTable.write`, `estTableSize`, `estimateSize`, `highBit32`.
- **Dependencies:** `fse` for Huffman weight compression, `math/bits`, `sync.Pool`.
- **Integration role:** Shared state/config backbone connecting compression and decompression modules.
- **Risks:** `Scratch` is highly stateful; incorrect reuse of `Out`/tables can cause data races or overwritten outputs; table-log bounds must remain zstd-compatible.
- **Study notes:** Most integration bugs come from `Scratch` ownership and output-slice reuse, not from codec math itself.

