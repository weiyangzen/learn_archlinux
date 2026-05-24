# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/bytereader.go

Source group: `group-027719-f9fe865f1cbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/README.md`
**Purpose:** High-level contract for block-oriented FSE/tANS compression/decompression, expected performance, and caller responsibilities.  
**Important symbols/config:** Public API expectations: `Compress`, `Decompress`, `Scratch`; operational errors `ErrIncompressible`, `ErrUseRLE`; no built-in integrity checks.  
**Dependencies:** Conceptual dependency on zstd-style entropy coding and optional pairing with dictionary coders (e.g., Snappy/LZ stage before FSE).  
**Integration role:** Defines how vendored package should be used by upstream callers: block boundaries, checksum/integrity ownership, and scratch-buffer reuse behavior.  
**Risks:** Easy misuse if caller assumes successful decode implies integrity; scratch `Out` reuse can cause data aliasing bugs if not reset/nil’d before reuse.  
**Study notes:** Treat this as API behavior spec; code confirms reverse bitstream framing with explicit end marker and incompressible/RLE fast exits.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/bitreader.go`
**Purpose:** Reverse-direction bitstream reader used by decoder; last set bit in last byte encodes alignment/start.  
**Important symbols/config:** `bitReader.init`, `getBits/getBitsFast`, `fill/fillFast/fillFastStart`, `finished`, `close`.  
**Dependencies:** Uses `encoding/binary` for fast little-endian 64-bit preload; used by `decoder` in `decompress.go`.  
**Integration role:** Core low-level primitive for reading variable-width FSE state bits safely with mixed fast/slow fill paths.  
**Risks:** `getBits` returns `0` when `bitsRead >= 64` (silent-ish fallback); correctness depends on callers honoring “at least bits available” invariants. Over-read detected only at `close()` via `io.ErrUnexpectedEOF`.  
**Study notes:** Key invariant is `bitsRead` as “consumed bits inside `value`”; stream is read backwards, which matches FSE decoding order.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/bitwriter.go`
**Purpose:** Bit accumulator/writer for FSE encoder output, LSB-first byte order.  
**Important symbols/config:** `bitWriter` fields, `bitMask16`, `addBits16*` variants, `flush`, `flush32`, `flushAlign`, `close` end marker (`1` bit), `reset`.  
**Dependencies:** Used by `cState` and `Scratch.compress` in `compress.go`; no external deps except `fmt` for panic formatting.  
**Integration role:** Emits encoded state transitions and stream terminator consumed later by reverse `bitReader`.  
**Risks:** Multiple “NC” methods are unchecked and rely on caller flush discipline; invariant violations can panic (`nBits > 64`) or corrupt stream silently.  
**Study notes:** Performance-oriented manual byte appends avoid loops in hot path; `close()` alignment bit is critical for decoder initialization.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/bytereader.go`
**Purpose:** Minimal forward byte reader for decoding headers (`NCount`) with little-endian `Uint32` loads.  
**Important symbols/config:** `byteReader.init`, `advance`, `Uint32`, `unread`, `remain`.  
**Dependencies:** Used by `Scratch.readNCount` and as source slice for `bitReader.init` in decompression.  
**Integration role:** Separates header parsing cursor (`br`) from bitstream decoding cursor (`bits`).  
**Risks:** No bounds checks by design; safety must be enforced by callers before `Uint32`/advance.  
**Study notes:** Lightweight copy-by-value methods (`Uint32`, `remain`) are intentional for speed.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/compress.go`
**Purpose:** Main compression pipeline: histogram, normalization, header emit, CTable construction, dual-state entropy encoding.  
**Important symbols/config:**  
- Entry: `Compress(in, *Scratch)` with size guards and `ErrIncompressible`/`ErrUseRLE` decision logic.  
- State machine: `cState.init/encode/encodeZero/flush`.  
- Table building: `writeCount`, `buildCTable`, `allocCtable`, `symbolTransform`, `cTable`.  
- Statistics: `countSimple`, `minTableLog`, `optimalTableLog`, `normalizeCount`, `normalizeCount2`, `validateNorm`.  
**Dependencies:** Relies on `Scratch` config/constants from `fse.go`; uses `bitWriter`; header format consumed by `readNCount` in decompressor.  
**Integration role:** Produces self-contained compressed block format (NCount header + bitstream) expected by peer decoder implementation.  
**Risks:**  
- Compressibility heuristics may reject borderline data (`maxCount < len>>7`).  
- Many internal assumptions in normalization/spread paths; corruption-like internal errors propagate.  
- Output size check only at end (`len(out) >= len(in)` => incompressible), so compute work may be wasted for poor data.  
**Study notes:** Dual interleaved states (`c1`,`c2`) and reverse input traversal are central to throughput and decoder symmetry.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/decompress.go`
**Purpose:** Main decompression pipeline: parse normalized counts, build DTable, decode two interleaved FSE states into output.  
**Important symbols/config:**  
- Entry: `Decompress(b, *Scratch)`  
- Header parser: `readNCount` (`tablelogAbsoluteMax=15`, consistency checks on totals/remaining/bitCount).  
- Table builder: `allocDtable`, `buildDtable` with `decSymbol{newState,symbol,nbBits}`.  
- Decode engine: `decompress`, `decoder.init/next/nextFast/finished/final`.  
**Dependencies:** Uses `byteReader` for header and `bitReader` for payload; shares table-step and constants from `fse.go`; expects writer end-mark/alignment from `bitwriter.close`.  
**Integration role:** Consumer of compressed block format emitted by `compress.go`; enforces `DecompressLimit` as main anti-bomb control.  
**Risks:**  
- Explicitly not guaranteed to detect all corruption.  
- Large output possible unless `DecompressLimit` is set appropriately by caller.  
- Fast path depends on `zeroBits` correctness; mismatch would break decode invariants.  
**Study notes:** Final decode loop handles tail states carefully (`final()` ordering) to emit remaining symbols without extra bit reads.

## `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/fse/fse.go`
**Purpose:** Package-level constants, errors, shared helpers, and `Scratch` lifecycle/configuration.  
**Important symbols/config:**  
- Limits: `maxTableLog=12`, `minTablelog=5`, `maxSymbolValue=255`, default memory/table log settings.  
- Errors: `ErrIncompressible`, `ErrUseRLE`.  
- `Scratch` fields: reusable buffers/tables, `Out`, `DecompressLimit`, `MaxSymbolValue`, `TableLog`, histogram state.  
- Methods: `Histogram`, `HistogramFinished`, `prepare`, `tableStep`, `highBits`.  
**Dependencies:** Shared by both compression and decompression modules; uses `math/bits` for bit width logic.  
**Integration role:** Central state container enabling allocation reuse and caller-controlled tuning/limits across block operations.  
**Risks:**  
- `prepare` mutates defaults (`MaxSymbolValue`, `TableLog`, `DecompressLimit`) on the scratch object, so reuse across contexts must be intentional.  
- `HistogramFinished` trusts caller-provided metadata “at face value”; wrong values can destabilize compression decisions.  
**Study notes:** `tableStep` and `highBits` are core math primitives reused in both CTable and DTable construction paths; `Scratch` is the key API surface to study first.

