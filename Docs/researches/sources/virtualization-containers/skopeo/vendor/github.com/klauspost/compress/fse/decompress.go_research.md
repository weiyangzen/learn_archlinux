# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/decompress.go

Source group: `group-037323-dc5a9a624752`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/README.md`
- **Purpose**: User-facing contract for the vendored FSE/tANS block codec (independent block compress/decompress, not a full stream format).
- **Important symbols/config**: Documents `Compress`, `Decompress`, `Scratch`, and expected non-fatal outcomes `ErrIncompressible` / `ErrUseRLE`.
- **Dependencies**: Conceptually positioned as entropy stage after dictionary/LZ stages (example given: Snappy); references zstd/FSE background.
- **Integration role**: Defines operational expectations for callers in the repo: caller must track block framing, sizes, and integrity separately.
- **Risks**: Explicitly states no built-in integrity checks; successful decode does not prove original data correctness.
- **Study notes**: Treat this package as a low-level primitive; call sites should pair with checksums and explicit size limits.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/bitreader.go`
- **Purpose**: Reverse bitstream reader for FSE decode path; reads from end toward start using terminal alignment bit.
- **Important symbols/config**: `bitReader{in,off,value,bitsRead}`, `init`, `getBits/getBitsFast`, `fill/fillFast/fillFastStart`, `finished`, `close`.
- **Dependencies**: Uses `highBits` (from `fse.go`), `encoding/binary` for fast 64-bit load, `io.ErrUnexpectedEOF` for over-read signaling.
- **Integration role**: Core primitive consumed by decoders in `decompress.go` (`decoder.init/next/nextFast`).
- **Risks**: Fast paths assume preconditions (`fillFast` requires bytes available, `getBitsFast` assumes caller ensured bits); malformed input can trip EOF/“corrupt stream” errors.
- **Study notes**: Understand the sentinel bit in last byte and `bitsRead` semantics first; most decode correctness hinges on these invariants.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/bitwriter.go`
- **Purpose**: Bit-level output writer for FSE encode path (LSB-first packing).
- **Important symbols/config**: `bitWriter{bitContainer,nBits,out}`, `bitMask16`, `addBits16*`, `flush`, `flush32`, `flushAlign`, `close`, `reset`.
- **Dependencies**: Only `fmt` (panic formatting); otherwise standalone utility used by compressor state machine.
- **Integration role**: Backing output engine for `cState.encode*` and `Scratch.compress` in `compress.go`.
- **Risks**: Several methods are “NC” (no capacity/safety checks) and rely on caller flush discipline; misuse can corrupt output. `flushAlign` uses `for i := range nbBytes` (requires modern Go semantics).
- **Study notes**: Distinguish when `encode` vs `encodeZero` is legal (`zeroBits` optimization path), and why `close` writes a final alignment marker bit.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/bytereader.go`
- **Purpose**: Minimal little-endian byte reader for header parsing with manual offset control.
- **Important symbols/config**: `byteReader{b,off}`, `init`, `advance`, `Uint32`, `unread`, `remain`.
- **Dependencies**: None beyond language primitives.
- **Integration role**: Used during decompress header parsing (`readNCount`) and as handoff to `bitReader` (`unread()` payload).
- **Risks**: No bounds checks by design; safety depends entirely on caller prevalidation.
- **Study notes**: This is performance-oriented plumbing; audit callers, not this type, for corruption defenses.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/compress.go`
- **Purpose**: Full block compression pipeline: histogram, normalization, table build, symbol encoding, header emission.
- **Important symbols/config**:
  - Entry: `Compress(in, scratch)`.
  - Outcomes: `<nil>`, `ErrIncompressible`, `ErrUseRLE`, internal errors.
  - Core internals: `cState`, `Scratch.compress`, `writeCount`, `buildCTable`, `normalizeCount`/`normalizeCount2`, `optimalTableLog`.
- **Dependencies**: Uses `Scratch` state/config from `fse.go`; depends on bitwriter and helper math (`highBits`, `tableStep`).
- **Integration role**: Produces FSE block format consumed by this package’s `Decompress`; intended as an entropy coding stage for higher-level compression stacks.
- **Risks**:
  - Compressibility heuristics may reject marginally compressible data.
  - Many “internal error” branches indicate sensitive invariants; malformed pre-filled histograms (`HistogramFinished`) can poison results.
  - Output buffer reuse (`s.Out`) can surprise callers if retained across scratch reuse.
- **Study notes**: Key mental model is dual interleaved encoder states (`c1/c2`) processing input backwards; table-log selection and normalization quality drive ratio/speed.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/decompress.go`
- **Purpose**: Full block decompression pipeline: read normalized counts, build decode table, run dual-state tANS decode.
- **Important symbols/config**:
  - Entry: `Decompress(b, scratch)`.
  - Header parser: `readNCount`.
  - Table construction: `allocDtable`, `buildDtable`.
  - Decode engine: `decompress`, `decoder{init,next,nextFast,finished,final}`.
  - Guardrails: `tablelogAbsoluteMax=15`, `DecompressLimit`.
- **Dependencies**: Uses `byteReader` + `bitReader`, `Scratch` config/state, and shared helpers (`highBits`, `tableStep`).
- **Integration role**: Consumer counterpart of `compress.go` format; returns raw decoded block to upstream callers.
- **Risks**:
  - By design, not all corruption is detectable; must be wrapped by external integrity checks.
  - Default `DecompressLimit` is large (near 2GB) unless caller tightens it.
  - Fast decode path (`nextFast`) valid only when `zeroBits` is false.
- **Study notes**: `readNCount` correctness is central; if studying failures, start with `remaining/threshold/bitCount` transitions and symbol-run decoding (`previous0` path).

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/fse/fse.go`
- **Purpose**: Package-level constants, errors, shared utilities, and `Scratch` lifecycle/configuration.
- **Important symbols/config**:
  - Limits: `maxMemoryUsage`, `maxTableLog`, `minTablelog`, `maxSymbolValue`.
  - API errors: `ErrIncompressible`, `ErrUseRLE`.
  - `Scratch` fields: reusable buffers/tables, `Out`, `DecompressLimit`, tuning knobs `MaxSymbolValue`, `TableLog`.
  - Helpers: `prepare`, `tableStep`, `highBits`, histogram APIs.
- **Dependencies**: Standard `errors`, `fmt`, `math/bits`.
- **Integration role**: Shared backbone for both encode/decode files; enforces defaults and reusable working-set behavior across blocks.
- **Risks**:
  - `Scratch` is mutable shared state; unsafe concurrent reuse without external synchronization.
  - Misconfigured `TableLog`/histogram hints can cause errors or suboptimal compression.
  - `prepare` zeroing behavior depends on `clearCount`/`maxCount` interplay; incorrect caller assumptions can leak stale histogram state.
- **Study notes**: Read `prepare` + histogram methods before touching performance tuning; most caller-facing behavior (allocation reuse and limits) is controlled here.

