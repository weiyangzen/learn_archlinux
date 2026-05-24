# Research: sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/decompress.go

Source group: `group-033512-6fb7e7409dd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/README.md`
- **Purpose**: High-level usage and design notes for the vendored FSE (tANS) block entropy codec.
- **Important symbols/configuration**: Public API expectations around `Compress`, `Decompress`, `Scratch`, and normal-operation errors (`ErrIncompressible`, `ErrUseRLE`).
- **Dependencies**: Conceptual ties to zstd-style entropy coding; intended as entropy stage after non-entropy compressors.
- **Integration role**: Defines caller contract for block boundaries, error handling, checksum responsibility, and scratch-buffer reuse.
- **Risks**: Explicitly no integrity checks; successful decode does not guarantee original data correctness; misuse of reused `Scratch.Out` can corrupt caller logic.
- **Study notes**: Performance claims are per-core, per-block; stream format support was planned but not guaranteed in this snapshot.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/bitreader.go`
- **Purpose**: Reverse-direction bitstream reader used by decompression state machine.
- **Important symbols/configuration**: `bitReader` fields (`in`, `off`, `value`, `bitsRead`), `init`, `getBits/getBitsFast`, `fill/fillFast/fillFastStart`, `finished`, `close`.
- **Dependencies**: Uses `encoding/binary` for fast startup load; `io.ErrUnexpectedEOF` for over-read signaling; `highBits` helper from `fse.go`.
- **Integration role**: Feeds decoder states with variable-width bit pulls; enforces FSE end-mark alignment from final set bit.
- **Risks**: Correctness depends on caller respecting fast-path preconditions (`fillFast`, `getBitsFast`); malformed terminal byte (`0`) is hard error; over-read detected late at `close`.
- **Study notes**: Reverse reading + final alignment bit is central to FSE decoding; understand `bitsRead` semantics (free/consumed tracking) before modifying.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/bitwriter.go`
- **Purpose**: Bit accumulator and serializer for FSE encoder output.
- **Important symbols/configuration**: `bitWriter` (`bitContainer`, `nBits`, `out`), `bitMask16`, add methods (`addBits16NC`, `addBits16Clean`, `addBits16ZeroNC`), flush methods (`flush`, `flush32`, `flushAlign`), `close`, `reset`.
- **Dependencies**: Only `fmt` (panic formatting); otherwise self-contained bit packing.
- **Integration role**: Receives encoded state bits from `cState` in `compress.go`; writes alignment end mark used by `bitReader.init`.
- **Risks**: Many methods are “no-check” fast paths; wrong call ordering can overflow bit container assumptions; `flush` panics if `nBits > 64`.
- **Study notes**: `close` always appends a `1` end marker; this is required for decoder start alignment and stream termination logic.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/bytereader.go`
- **Purpose**: Minimal little-endian byte reader for header parsing.
- **Important symbols/configuration**: `byteReader` (`b`, `off`), `Uint32`, `advance`, `unread`, `remain`.
- **Dependencies**: None external; manual endian decode for speed/control.
- **Integration role**: Used by decompression `readNCount` to parse normalized counts and then hand remaining bytes to `bitReader`.
- **Risks**: No bounds checks by design; correctness relies entirely on surrounding validation in callers.
- **Study notes**: Small utility, but critical because header parsing errors can cascade into unsafe offsets and false corruption signals.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/compress.go`
- **Purpose**: Main FSE block encoder: histogram handling, normalization, table construction, bitstream emission.
- **Important symbols/configuration**:
  - Entry: `Compress(in, *Scratch)`.
  - Core types: `cState`, `symbolTransform`, `cTable`.
  - Pipeline: `countSimple` → `optimalTableLog` → `normalizeCount`/`normalizeCount2` → `writeCount` → `buildCTable` → `Scratch.compress`.
  - Tuning/behavior flags: `actualTableLog`, `zeroBits`, `symbolLen`, `maxCount`.
- **Dependencies**: Strong coupling to `Scratch` lifecycle in `fse.go` and `bitWriter`; shared constants like `minTablelog`, `maxTableLog`, `maxSymbolValue`.
- **Integration role**: Produces full encoded block format (count header + entropy payload) consumed by `decompress.go`.
- **Risks**:
  - Returns non-error “control errors” (`ErrIncompressible`, `ErrUseRLE`) that callers must treat as expected paths.
  - Uses many tight invariants (`remaining`, `position==0`, cumulative totals); subtle off-by-one changes can corrupt streams.
  - Fast-path branching by `zeroBits` and `tableLog` is performance-critical and easy to destabilize.
- **Study notes**: `writeCount/readNCount` symmetry is the highest-value review target; `normalizeCount2` handles corner distributions where primary normalization fails.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/decompress.go`
- **Purpose**: Full FSE block decoder: parse normalized counts, rebuild decode table, decode entropy bitstream.
- **Important symbols/configuration**:
  - Entry: `Decompress(b, *Scratch)`.
  - Header parser: `readNCount`.
  - Table builder: `buildDtable` with `decSymbol`.
  - Stream decoder: dual-state `decoder` (`s1`, `s2`) over `bitReader`.
  - Limits: `tablelogAbsoluteMax`, `DecompressLimit`.
- **Dependencies**: Uses `byteReader`, `bitReader`, and shared table-step/highBits math from package; relies on encoder-compatible header format.
- **Integration role**: Consumer side of vendored FSE block format; used where Moby needs compact entropy-coded blocks with bounded output.
- **Risks**:
  - Corrupt input is not guaranteed to fail early; package warns integrity must be external.
  - Complex boundary logic around `bitCount`, `off`, and final symbols is sensitive to malformed inputs.
  - Output growth controlled by `DecompressLimit`; misconfiguration risks memory pressure.
- **Study notes**: Dual-decoder interleaving is a key throughput optimization; `zeroBits` toggles safe vs fast symbol-step functions.

## `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/fse/fse.go`
- **Purpose**: Package-level constants, errors, core `Scratch` state, and common helpers.
- **Important symbols/configuration**:
  - Limits: `maxMemoryUsage`, `maxTableLog`, `minTablelog`, `maxSymbolValue`.
  - Errors: `ErrIncompressible`, `ErrUseRLE`.
  - Mutable runtime state: `Scratch` fields (`Out`, `DecompressLimit`, histogram/count tables, decode/encode tables, overrides `MaxSymbolValue`, `TableLog`).
  - Lifecycle: `prepare`, histogram APIs (`Histogram`, `HistogramFinished`), helpers `tableStep`, `highBits`.
- **Dependencies**: `math/bits` for `highBits`; shared by both compression and decompression modules.
- **Integration role**: Central contract surface for callers and all internal modules; controls memory reuse and safety limits.
- **Risks**:
  - Reuse semantics are subtle (`Out` aliasing across calls, delayed count clearing via `clearCount`/`maxCount`).
  - Override fields (`TableLog`, `MaxSymbolValue`) can force invalid or suboptimal behavior if misused.
- **Study notes**: `prepare` behavior is foundational for correctness/perf; understanding scratch reuse is necessary before integrating concurrent or pooled use.

