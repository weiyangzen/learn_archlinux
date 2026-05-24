# Research: sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/bytereader.go

Source group: `group-035301-d703f73ea1f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/README.md`
- **Purpose:** Defines package scope: block-level Finite State Entropy (tANS) codec for byte symbols, intended as entropy stage (often after LZ-style preprocessing), not a full compressor pipeline.
- **Important API/behavior contract:** `Compress`/`Decompress` operate on independent blocks; caller must manage framing, sizes, and checksums.
- **Operational outcomes:** `Compress` may return non-fatal control errors (`ErrIncompressible`, `ErrUseRLE`) as normal path decisions.
- **Configuration/usage guidance:** Reusable `Scratch` reduces allocations; `Scratch.Out` reuse is explicit and can clobber previous output if not detached.
- **Integration role:** This vendored package is a low-level entropy primitive likely used by higher-level codecs in Podman’s dependency tree.
- **Risks/study notes:** No integrity guarantees on successful decode; study with that assumption first (external checksum required).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/bitreader.go`
- **Purpose:** Reverse-direction bitstream reader used by FSE decoding; last set bit in final byte marks stream end/alignment.
- **Important symbols:** `bitReader{in,off,value,bitsRead}`, `init`, `getBits/getBitsFast`, `fill/fillFast/fillFastStart`, `finished`, `close`.
- **Dependencies:** Uses `highBits` (from `fse.go`), `binary.LittleEndian` for fast 8-byte load, `io.ErrUnexpectedEOF` for over-read detection.
- **Integration role:** Core primitive for decoder state transitions in `decompress.go` (`decoder.init/next/nextFast`).
- **Risks:** `fillFast` assumes >=4 unread bytes and relies on caller loop invariants; misuse can panic. Corruption checks are partial (`v==0`, `bitsRead>64`), not full semantic validation.
- **Study notes:** Trace `init` bit alignment math (`8 - highBits(lastByte)`) to understand stream tail marker semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/bitwriter.go`
- **Purpose:** LSB-first bit accumulator and byte emitter for compressed payload and terminal alignment marker.
- **Important symbols:** `bitWriter{bitContainer,nBits,out}`, `addBits16*`, `flush`, `flush32`, `flushAlign`, `close`, `reset`, `bitMask16`.
- **Dependencies:** Called from `compress.go` (`cState.encode*`, stream finalization). `close()` adds a single `1` end mark consumed by `bitReader.init`.
- **Integration role:** Encodes FSE state outputs into compact stream compatible with reverse reader.
- **Risks:** `addBits16Clean` assumes caller already masked value; violations silently corrupt stream. `flush` panics if `nBits>64` (internal invariant break).
- **Study notes:** Compare `encode` vs `encodeZero` call sites to see why zero-bit symbols need specialized bit insertion.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/bytereader.go`
- **Purpose:** Minimal little-endian byte reader for header parsing without per-read bounds checks.
- **Important symbols:** `byteReader{b,off}`, `Uint32`, `advance`, `unread`, `remain`.
- **Dependencies:** Used in `readNCount` (`decompress.go`) and scratch setup (`fse.go`).
- **Integration role:** Drives normalized-count header decode before bit-level payload decode begins.
- **Risks:** Explicitly unsafe if caller fails boundary guards; safety depends on higher-level checks in `readNCount`.
- **Study notes:** Keep in mind `Uint32` assumes at least 4 bytes readable at current offset.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/compress.go`
- **Purpose:** Full compression path: histogram -> normalization -> header write -> table build -> dual-state entropy encode.
- **Important symbols/config:** `Compress`, `Scratch.compress`, `writeCount`, `buildCTable`, `normalizeCount`/`normalizeCount2`, `optimalTableLog`, `cState`, `symbolTransform`, `cTable`.
- **Dependencies:** Uses shared config/constants from `fse.go`; bit emission via `bitwriter`; header format paired with `readNCount` in `decompress.go`.
- **Integration role:** Produces wire-compatible block format consumed by this package’s decoder; returns policy errors for non-beneficial compression.
- **Risks:** Several correctness-critical invariants (`position==0`, cumulative totals, `remaining` logic). Header coding (`writeCount`) is tightly coupled to decoder parser; drift breaks compatibility.
- **Study notes:** Best learning path is roundtrip on one block while inspecting `norm[]`, `symbolTT[]`, and final state flush order (`c2` then `c1`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/decompress.go`
- **Purpose:** Full decode path: read normalized counts -> build decode table -> decode interleaved two-state bitstream.
- **Important symbols/config:** `Decompress`, `readNCount`, `buildDtable`, `decompress`, `decoder{init,next,nextFast,finished,final}`, `decSymbol`.
- **Dependencies:** Consumes format written by `writeCount` and compressor state flush; uses `bitReader`/`byteReader`; `DecompressLimit` from `Scratch`.
- **Integration role:** Restores original symbol stream for callers that handle outer framing/integrity.
- **Risks:** Designed to detect many corruption cases but not all; successful decode is not authenticity/integrity proof. Output growth controlled by `DecompressLimit`, but caller must set sensible limits for untrusted data.
- **Study notes:** Focus on `zeroBits` branch choice (`nextFast` vs `next`) and final-symbol termination logic (`finished` + `final`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/fse/fse.go`
- **Purpose:** Package-level constants, public errors, `Scratch` lifecycle/configuration, shared helpers.
- **Important symbols/config:** `maxTableLog/minTablelog/maxSymbolValue`, `ErrIncompressible`, `ErrUseRLE`, `Scratch` fields (`Out`, `DecompressLimit`, `TableLog`, `MaxSymbolValue`), `prepare`, `tableStep`, `highBits`.
- **Dependencies:** Used by both compression and decompression files as the shared state container and parameter source.
- **Integration role:** Central contract surface for embedding this codec in higher layers (reuse buffers, pre-seed histogram, cap decompression).
- **Risks:** `HistogramFinished` trusts caller-provided metadata “at face value”; bad values can poison compression behavior. `prepare` mutates defaults (stateful object reuse), so callers must manage scratch ownership carefully.
- **Study notes:** Understand `Scratch` reuse semantics first; most performance and safety behavior stems from how callers manage this struct.

