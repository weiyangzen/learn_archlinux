# Research: sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go

Source group: `group-028908-6810e5c13ee8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/encoder_options.go`
- **Purpose:** Defines encoder option API (`EOption`) and `encoderOptions` state, including defaults and validation.
- **Important symbols/config:** `setDefault`, `encoder()`, `WithEncoder*` option funcs, `EncoderLevel` enum + `EncoderLevelFromString/FromZstd`; reset-time immutability checks via `o.resetOpt`.
- **Dependencies:** Uses internal encoder implementations (`fastEncoder`, `doubleFastEncoder`, `betterFastEncoder`, `bestFastEncoder`, dict variants), `runtime`, `math`, `bits`.
- **Integration role:** Central policy layer mapping user-facing options to concrete encoder behavior (window/block sizing, low-mem, entropy modes, dicts, concurrency).
- **Risks:** Misusing `ResetWithOptions` with immutable options causes runtime errors; raw dictionary size checks differ by architecture (`bits.UintSize`), and level changes can implicitly alter window/block defaults.
- **Study notes:** Track `customWindow/customBlockSize/customALEntropy` flags; they gate later auto-adjustments.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/framedec.go`
- **Purpose:** Parses zstd frame headers and drives per-frame decode lifecycle (window/dict/FCS/checksum handling).
- **Important symbols/config:** `frameDec.reset`, `next`, `runDecoder`, `checkCRC`, `consumeCRC`; constants `MinWindowSize`, `MaxWindowSize`, `frameMagic`, `skippableFrameMagic`.
- **Dependencies:** `byteBuffer`, `blockDec`, `history`, decoder options limits (`maxWindowSize`, `maxDecodedSize`, `limitToCap`), `xxhash`.
- **Integration role:** Entry point from stream bytes to validated frame metadata and block decode loop; enforces decoder safety limits.
- **Risks:** Tight size-limit logic (`FrameContentSize`, cap limits, max decoded size) is easy to regress; skippable-frame handling and single-segment window derivation are compatibility-sensitive.
- **Study notes:** Follow the exact order: magic/skippable scan → FHD → window/dict/FCS → checksum policy → history allocation strategy.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/frameenc.go`
- **Purpose:** Builds frame headers and optional skippable padding frames for encoded output.
- **Important symbols/config:** `frameHeader.appendTo`, `calcSkippableFrame`, `skippableFrame`, `maxHeaderSize`, `skippableFrameHeader`.
- **Dependencies:** `binary`, `bits`, `io`, `math`; shared `frameMagic`.
- **Integration role:** Encoder-side framing counterpart to `framedec.go`, including dict ID/FCS packing and alignment padding support.
- **Risks:** FCS encoding thresholds and 2-byte FCS offset behavior must match spec/decoder expectations; padding relies on external randomness reader correctness.
- **Study notes:** Validate `SingleSegment` interactions: when false, Window Descriptor is emitted; when true, small FCS handling changes.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_decoder.go`
- **Purpose:** Core FSE decode table representation and normalized-count parser.
- **Important symbols/config:** `fseDecoder` fields (`dt`, `norm`, `stateTable`, `actualTableLog`), `readNCount`, `transform`, `setRLE`, `decSymbol` bit-packed helpers.
- **Dependencies:** `byteReader`, `bitReader`, `baseOffset` tables from predefined/seq logic.
- **Integration role:** Supplies sequence/literal entropy decode machinery used by block/sequence decoders.
- **Risks:** `readNCount` bitstream math is corruption-sensitive; off-by-one around `remaining/threshold/bitCount` would break decode and security bounds.
- **Study notes:** `decSymbol` packs nbits/addbits/newState/baseline into one `uint64` for speed; this layout is critical across asm/generic paths.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.go`
- **Purpose:** Go wrapper for amd64 assembly FSE dtable builder.
- **Important symbols/config:** `buildDtableAsmContext`, `buildDtable_asm`, error code mapping (`errorCorruptedNormalizedCounter`, etc.).
- **Dependencies:** `fseDecoder`, generated asm in `fse_decoder_amd64.s`.
- **Integration role:** Architecture-optimized replacement for generic `buildDtable`.
- **Risks:** Must stay synchronized with generator/error-code contract; mismatches cause opaque decode failures.
- **Study notes:** Error params (`errParam1/2`) are out-of-band diagnostics written by asm.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.s`
- **Purpose:** Generated amd64 implementation of FSE decoding table construction.
- **Important symbols/config:** Implements init low-prob symbols, symbol spreading, decode-table build, returns numeric error codes.
- **Dependencies:** Struct layout offsets of `fseDecoder` and `buildDtableAsmContext`.
- **Integration role:** Hot-path performance primitive for entropy decoder initialization.
- **Risks:** Extremely layout-fragile; any Go struct field reorder/size change can silently corrupt behavior.
- **Study notes:** File is generated (`gen_fse.go`); edit generator, not assembly.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go`
- **Purpose:** Non-asm fallback for FSE dtable construction.
- **Important symbols/config:** `buildDtable` with three phases: low-prob init, symbol spread, state/newState build and checks.
- **Dependencies:** `tableStep`, `highBits`, `decSymbol` setters.
- **Integration role:** Correctness baseline for non-amd64 or `noasm` builds.
- **Risks:** Position cycle check (`position != 0`) and newState checks are integrity guards; removing them weakens corruption detection.
- **Study notes:** Good reference for understanding asm behavior and verifying generator output.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_encoder.go`
- **Purpose:** Builds and uses FSE compression tables; normalizes symbol histograms.
- **Important symbols/config:** `fseEncoder`, `buildCTable`, `normalizeCount/normalizeCount2`, `writeCount`, `approxSize`, `setBits`, `setRLE`.
- **Dependencies:** Shared FSE constants/tables, `highBit`, block/sequence encoders.
- **Integration role:** Produces entropy tables for sequence/literal encoding and decides reuse/predefined/rle strategies.
- **Risks:** Normalization corner cases are complex; mistakes can emit invalid tables or unstable compression ratios.
- **Study notes:** `reUsed/preDefined/useRLE` flags deeply affect table emission and reuse heuristics.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/fse_predefined.go`
- **Purpose:** Initializes predefined FSE decode/encode tables and symbol transforms per zstd spec.
- **Important symbols/config:** `fsePredef`, `fsePredefEnc`, `symbolTableX`, `initPredefined` guarded by `sync.Once`.
- **Dependencies:** `fseDecoder.buildDtable/transform`, `fseEncoder.buildCTable/setBits`, zstd default distributions.
- **Integration role:** Provides canonical default entropy tables for fast-path block coding.
- **Risks:** Hardcoded norms/bit tables must stay spec-aligned; a mismatch breaks interoperability.
- **Study notes:** Also constructs predefined encoders from predefined decoders, ensuring symmetry.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/hash.go`
- **Purpose:** Hash helper for match finding with variable minimum match length (3–8 bytes).
- **Important symbols/config:** `hashLen`, prime constants `prime3bytes`…`prime8bytes`.
- **Dependencies:** Used by encoder matchers.
- **Integration role:** Core primitive for dictionary/window lookup speed and match quality.
- **Risks:** Wrong bit shifts or primes degrade compression and may increase collisions.
- **Study notes:** Default path is 4-byte hash; function expects small `length` (<32).

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/history.go`
- **Purpose:** Manages decode history buffer/state across blocks and frames.
- **Important symbols/config:** `history` struct, `reset`, `setDict`, `append`, `appendKeep`, `ensureBlock`, `freeHuffDecoder`.
- **Dependencies:** `huff0` scratch pool, sequence decoders, dictionary structures.
- **Integration role:** Shared state container for LZ back-references, FSE/Huffman reuse, and dictionary offsets.
- **Risks:** Buffer compaction/window trimming logic is correctness-critical; subtle cap/len mistakes can corrupt matches.
- **Study notes:** `recentOffsets` reset to `{1,4,8}` per spec behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.go`
- **Purpose:** Declares asm `matchLen` fast path.
- **Important symbols/config:** `matchLen(a,b []byte) int` contract: `len(a) <= len(b)` and `len(a)>0`.
- **Dependencies:** Implemented in `matchlen_amd64.s`.
- **Integration role:** Performance primitive for encoder match extension.
- **Risks:** Caller must satisfy preconditions; no runtime checks here.
- **Study notes:** Build tags restrict to amd64 non-appengine non-noasm.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.s`
- **Purpose:** Assembly implementation of prefix match length.
- **Important symbols/config:** 8-byte compare loop + 4/2/1-byte tail; uses `TZCNT` on GOAMD64 v3 else `BSF`.
- **Dependencies:** Go ABI slice argument layout.
- **Integration role:** Replaces generic loop for faster match scanning.
- **Risks:** CPU-feature branching and bit-scan semantics must remain correct for zero/non-zero diff handling.
- **Study notes:** Adapted from S2 implementation.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/matchlen_generic.go`
- **Purpose:** Portable match-length implementation.
- **Important symbols/config:** `matchLen` uses 64-bit chunks + `bits.TrailingZeros64`, then byte tail.
- **Dependencies:** `internal/le` loaders.
- **Integration role:** Baseline/fallback for non-asm builds.
- **Risks:** Assumes `a` shortest; violating contract can read beyond `a`.
- **Study notes:** Good correctness reference for asm variants.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/seqdec.go`
- **Purpose:** High-level sequence decode and execution logic (literals/matches/offset updates).
- **Important symbols/config:** `seq`, `sequenceDec`, `sequenceDecs`, `initialize`, `decodeSync`, `execute`, `adjustOffset`, `bitMask`.
- **Dependencies:** FSE decoders/states, `bitReader`, history/dictionary state.
- **Integration role:** Core zstd block sequence interpretation path before output reconstruction.
- **Risks:** Offset-repeat rules (`litLen==0` exception) and overlap copy behavior are easy to break; numerous bounds checks prevent corrupt-frame crashes.
- **Study notes:** `decodeSync` has inlined fast path and fallback path; both must preserve identical semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.go`
- **Purpose:** Go wrappers selecting asm sequence decode/execute routines (BMI2, safe/unsafe variants).
- **Important symbols/config:** `decodeSyncAsmContext`, `decodeAsmContext`, `executeAsmContext`, error code constants, `decodeSyncSimple`, `decode`, `executeSimple`.
- **Dependencies:** CPU feature detection (`cpuinfo.HasBMI2`), asm entrypoints in `seqdec_amd64.s`, `sequenceDecs` state.
- **Integration role:** Performance-critical runtime dispatcher for sequence loops.
- **Risks:** Comment notes unsafe-copy fuzz crashes, forcing `useSafe=true`; this is a known risk area.
- **Study notes:** Different asm paths for `<=56` total bits optimize bit extraction.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.s`
- **Purpose:** Generated asm for sequence decode and execute loops (normal/safe + BMI2/non-BMI2 + sync variants).
- **Important symbols/config:** Implements bitreader refill, FSE state updates, repeat-offset adjustment, literal/match copy, and numeric error returns.
- **Dependencies:** Exact memory layout of `bitReader`, `sequenceDecs`, and context structs.
- **Integration role:** Main hot path for zstd decode throughput on amd64.
- **Risks:** Very high maintenance risk from struct offset drift; generated code must match Go wrappers and error code mapping exactly.
- **Study notes:** Generated from `gen.go`; behavior should be validated against `seqdec_generic.go`.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/seqdec_generic.go`
- **Purpose:** Portable sequence decode/execute implementation (no asm).
- **Important symbols/config:** `decodeSyncSimple` stub (`false,nil`), full `decode` and `executeSimple`.
- **Dependencies:** Shared `sequenceDecs` state, bitreader/FSE tables.
- **Integration role:** Fallback for unsupported architectures/build flags; also semantic reference.
- **Risks:** `decodeSyncSimple` unavailable in generic builds can change performance characteristics substantially.
- **Study notes:** Mirrors logic in `seqdec.go`/asm with explicit checks and simpler control flow.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/seqenc.go`
- **Purpose:** Sequence encoder utilities: coder swapping/reuse and symbol code mapping for LL/ML/OF.
- **Important symbols/config:** `seqCoders`, `setPrev`, `highBit`, `llCodeTable/mlCodeTable`, `llBitsTable/mlBitsTable`, `llCode/mlCode/ofCode`.
- **Dependencies:** `math/bits`, `fseEncoder`.
- **Integration role:** Bridges LZ sequence stats into entropy code symbols and supports table reuse strategy across blocks.
- **Risks:** Code tables are format-critical; any mismatch breaks decode compatibility.
- **Study notes:** `setPrev` toggles `reUsed` flags to influence whether new tables are emitted.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/simple_go124.go`
- **Purpose:** Go 1.24+ convenience API (`EncodeTo`/`DecodeTo`) with weakly-referenced shared encoder/decoder.
- **Important symbols/config:** `weak.Pointer`, `weakMu`, default options (CPU concurrency, window/memory limits, zero frames), decoder finalizer for `Close`.
- **Dependencies:** `weak` package, runtime finalizers, normal `NewWriter/NewReader`.
- **Integration role:** Lightweight helper API for one-shot encode/decode without explicit object lifecycle.
- **Risks:** Global lock and shared instances may be contention points; weak refs/finalizer timing can make lifecycle behavior non-obvious.
- **Study notes:** Decoder max memory is hard-capped at 1 GiB in this helper.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/snappy.go`
- **Purpose:** Streaming Snappy-to-zstd converter without full intermediate decompression.
- **Important symbols/config:** `SnappyConverter.Convert`, Snappy framing constants/chunk types, `decodeSnappy`, CRC helpers, `snappyDecodedLen`.
- **Dependencies:** Internal `blockEnc`, `huff0`, `snapref`, `crc32`, zstd frame/block encoder.
- **Integration role:** Interop bridge for fast recompression pipelines.
- **Risks:** Explicitly documented that faulty Snappy may produce faulty zstd without full detection; partial CRC handling and permissive conversion are intentional tradeoffs.
- **Study notes:** Handles compressed/uncompressed/identifier/skippable chunks; unskippable reserved chunk types fail.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/zip.go`
- **Purpose:** Zip integration wrappers with pooled zstd encoders/decoders.
- **Important symbols/config:** `ZipMethodWinZip=93`, deprecated `ZipMethodPKWare=20`, `ZipCompressor`, `ZipDecompressor`, pooled reader/writer structs.
- **Dependencies:** `sync.Pool`, `NewReader/NewWriter`, decoder options (forced concurrency 1, lowmem, max window defaults).
- **Integration role:** Provides plug-compatible constructors for Go zip libraries while reducing alloc churn.
- **Risks:** Pool reuse requires strict `Close` discipline; post-close reads/writes return explicit errors.
- **Study notes:** Default decompressor max window is 128 MiB unless overridden.

### `sources/virtualization-containers/containerd/vendor/github.com/klauspost/compress/zstd/zstd.go`
- **Purpose:** Package-level constants, debug toggles, shared errors, and small utility wrappers.
- **Important symbols/config:** debug flags (`debugEncoder/debugDecoder/...`), `zstdMinMatch`, `fcsUnknown`, exported error vars (`ErrMagicMismatch`, `ErrCRCMismatch`, etc.), `load32/load64` wrappers.
- **Dependencies:** `internal/le`, `log`, `math`, `bytes`.
- **Integration role:** Common definitions used across encoder/decoder/frame/sequence modules.
- **Risks:** Central error semantics influence all callers; changing error values/messages can be breaking for integrations relying on matching.
- **Study notes:** `println/printf` are gated by debug constants, so diagnostic paths are compiled in but normally silent.

