# Research: sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go

Source group: `group-033518-b8e82b3fe4b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/encoder_options.go`
- **Purpose:** Defines encoder option plumbing (`EOption`) and default/validated configuration for `Encoder`.
- **Important symbols/config:** `encoderOptions` fields (concurrency, level, window/block size, CRC, entropy toggles, dict, lowMem), `setDefault`, `encoder()` level→implementation switch, `With*` option validators.
- **Dependencies:** `runtime` (CPU/default concurrency), `math/bits` (dict size checks), dictionary loader (`loadDict`), multiple encoder concrete types (`fastEncoder`, `doubleFastEncoder`, etc.).
- **Integration role:** This is the central policy layer before actual block/frame encoding; it constrains runtime behavior and memory/ratio tradeoffs.
- **Risks/study notes:** Reset-time immutability checks (`resetOpt`) are easy to violate; window/block custom flags interact subtly; level selection implicitly modifies window/entropy defaults unless explicitly overridden.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/framedec.go`
- **Purpose:** Parses zstd frame headers and drives per-frame decode lifecycle.
- **Important symbols/config:** `frameDec` fields (`WindowSize`, `FrameContentSize`, `DictionaryID`, checksum flags/history), `reset`, `next`, `runDecoder`, `checkCRC`, `consumeCRC`.
- **Dependencies:** `byteBuffer` input abstraction, `blockDec`, `history`, internal `xxhash` for frame checksum, shared errors/constants (`ErrMagicMismatch`, `MinWindowSize`, etc.).
- **Integration role:** Boundary between stream bytes and block decoder; enforces format constraints, size caps, and checksum policy.
- **Risks/study notes:** Handles skippable frames and multiple size checks (window, decoded size, frame content); single-segment window derivation and low-mem allocation strategy are key for correctness/perf under hostile inputs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/frameenc.go`
- **Purpose:** Builds zstd frame headers and optional skippable padding frames.
- **Important symbols/config:** `frameHeader.appendTo`, FHD bit packing (checksum/single-segment/dict/FCS), `calcSkippableFrame`, `skippableFrame`.
- **Dependencies:** `encoding/binary`, `math`, `io.Reader` (random fill source for padding bytes).
- **Integration role:** Used by encoder output path to produce standards-compliant frame metadata and optional obfuscation/alignment padding.
- **Risks/study notes:** FCS encoding has threshold-specific rules (including +256 offset case on decode side); invalid `total` in skippable frame path returns errors/panics depending on helper.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_decoder.go`
- **Purpose:** Core FSE decode table parsing/transformation and decode-state primitives.
- **Important symbols/config:** `fseDecoder` scratch/table fields, `readNCount`, packed `decSymbol` bit layout accessors, `transform`, `setRLE`, `fseState.init`.
- **Dependencies:** Custom `byteReader`/`bitReader`, `baseOffset` tables, `encoding/binary` for state serialization.
- **Integration role:** Underpins sequence decoding (LL/ML/OF distributions) used by block decompression.
- **Risks/study notes:** `readNCount` bitstream logic is dense and corruption-sensitive; many explicit invariants (`remaining`, `gotTotal`, `bitCount`) gate malformed inputs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.go`
- **Purpose:** amd64 wrapper for assembly `buildDtable` implementation.
- **Important symbols/config:** `buildDtableAsmContext`, `buildDtable_asm` ABI, error code mapping constants.
- **Dependencies:** Architecture-specific assembly routine and shared `fseDecoder` storage.
- **Integration role:** Fast-path table construction on amd64 while preserving Go-level error semantics.
- **Risks/study notes:** Must stay synchronized with generator comments (`gen_fse.go`) and error contract; mismatch can silently corrupt decode setup.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.s`
- **Purpose:** Generated assembly for FSE decode table construction.
- **Important symbols/config:** Three phases: init low-probability symbols, spread symbols via `tableStep`, build final state table; nonzero return codes for specific corruption cases.
- **Dependencies:** Go asm calling convention and `fseDecoder` layout offsets.
- **Integration role:** Performance-critical replacement of generic `buildDtable`.
- **Risks/study notes:** Offset/layout coupling to Go struct fields is brittle; regenerate path (`gen_fse.go`) is authoritative, hand-edits are unsafe.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go`
- **Purpose:** Portable Go fallback for FSE decode table construction.
- **Important symbols/config:** `buildDtable` loop structure mirrors spec: init low-prob, spread symbols, compute `newState`/`nBits`.
- **Dependencies:** `tableStep`, `highBits`, `decSymbol` setters.
- **Integration role:** Correctness baseline for non-amd64/noasm builds.
- **Risks/study notes:** Explicit corruption checks (`position != 0`, `newState` bounds) are key references when validating asm behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_encoder.go`
- **Purpose:** Builds and applies FSE encoding tables, histogram normalization, and header serialization.
- **Important symbols/config:** `fseEncoder` state (`count`, `norm`, RLE/reuse flags), `buildCTable`, `normalizeCount`/`normalizeCount2`, `writeCount`, `approxSize`, `cState`.
- **Dependencies:** bit utilities (`highBit`), sequence symbol limits from zstd tables, bit writer.
- **Integration role:** Drives sequence entropy encoding (literal lengths, offsets, match lengths) in block encoder.
- **Risks/study notes:** Normalization corner cases are complex; reuse/predefined/RLE flags change output/header behavior and must stay coherent across blocks.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/fse_predefined.go`
- **Purpose:** Initializes predefined FSE distributions and corresponding transformed decode/encode tables.
- **Important symbols/config:** `fsePredef`, `fsePredefEnc`, `symbolTableX`, `initPredefined` with `sync.Once`, `fillBase`.
- **Dependencies:** Zstd spec default distributions and base/bit tables (`llBitsTable`, `mlBitsTable`).
- **Integration role:** Provides reusable static tables for faster encoding/decoding when predefined mode is chosen.
- **Risks/study notes:** Spec-linked constants are correctness-critical; decode and encode predefined tables must remain paired.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/hash.go`
- **Purpose:** Hash helper for match-finder paths.
- **Important symbols/config:** Prime constants for 3–8 byte hashing; `hashLen(u, length, mls)` dispatch.
- **Dependencies:** None beyond arithmetic.
- **Integration role:** Feeds encoder match table indexing with configurable match length sensitivity.
- **Risks/study notes:** Assumes `length < 32` and valid `mls`; fallback defaults to 4-byte hash.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/history.go`
- **Purpose:** Maintains cross-block decode history, offsets, and dictionary-linked decoder state.
- **Important symbols/config:** `history` buffer/window fields, `reset`, `setDict`, `append`, `ensureBlock`, `appendKeep`.
- **Dependencies:** `huff0` scratch pooling, sequence decoder structs, dictionary object.
- **Integration role:** Shared mutable state between frame/block decode operations.
- **Risks/study notes:** Buffer compaction rules (`windowSize`, `allocFrameBuffer`) and dictionary-owned Huffman scratch lifetime management are subtle.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.go`
- **Purpose:** Declares amd64 assembly `matchLen` fast path.
- **Important symbols/config:** Contract: `len(a) <= len(b)` and `len(a) > 0`.
- **Dependencies:** Assembly symbol in `matchlen_amd64.s`.
- **Integration role:** Hot primitive for encoder match extension.
- **Risks/study notes:** Precondition violations can cause invalid reads; call sites must enforce constraints.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.s`
- **Purpose:** Assembly implementation of common-prefix length.
- **Important symbols/config:** 8-byte compare loop with XOR + TZCNT/BSF, then 4/2/1 byte tail checks.
- **Dependencies:** GOAMD64 feature gating (`TZCNTQ` on v3).
- **Integration role:** Throughput-critical primitive in match-finding loops.
- **Risks/study notes:** Correctness depends on alignment-safe loads and prevalidated bounds from caller.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/matchlen_generic.go`
- **Purpose:** Portable Go `matchLen` fallback.
- **Important symbols/config:** 64-bit chunk XOR with `bits.TrailingZeros64`, byte tail loop.
- **Dependencies:** `internal/le` unaligned little-endian loads.
- **Integration role:** Non-asm equivalent for all architectures/builds.
- **Risks/study notes:** Simpler reference for validating asm behavior/perf regressions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/seqdec.go`
- **Purpose:** Core sequence decode and execution logic (LL/ML/offset + history/dict replay).
- **Important symbols/config:** `sequenceDecs`, `decodeSync`, `execute`, `next`, `adjustOffset`, prev-offset state handling.
- **Dependencies:** FSE decoder tables/states, `bitReader`, frame `history`, dictionary content.
- **Integration role:** Main block payload expansion engine after literals/tables are parsed.
- **Risks/study notes:** Offset-repeat rules are easy to break; multiple size/cap checks protect against corruption and oversized outputs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.go`
- **Purpose:** amd64 orchestration for asm sequence decode/execute paths.
- **Important symbols/config:** asm context structs (`decodeSyncAsmContext`, `decodeAsmContext`, `executeAsmContext`), CPU feature routing (`HasBMI2`), error code translation.
- **Dependencies:** `cpuinfo`, asm entry points, shared `sequenceDecs` state.
- **Integration role:** High-performance alternative to generic decode loops; integrates with same safety/error semantics.
- **Risks/study notes:** Safe mode is force-enabled for sync path due noted fuzz instability in unsafe copy mode; important signal for future optimization work.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.s`
- **Purpose:** Generated amd64 assembly implementing sequence decode and execute loops (normal/safe, BMI2/non-BMI2, sync/non-sync).
- **Important symbols/config:** Tight bitreader refill, FSE state updates, offset adjust logic, SSE copy kernels, explicit error return codes.
- **Dependencies:** Go struct memory layout and constants mirrored from Go wrappers.
- **Integration role:** Dominant performance path for decompression on amd64.
- **Risks/study notes:** Very high coupling to generator and struct offsets; any field layout/signature change requires regeneration and careful cross-check of error mapping.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/seqdec_generic.go`
- **Purpose:** Generic fallback for sequence decode/execute and no-asm decodeSync probe.
- **Important symbols/config:** `decodeSyncSimple` returns unsupported (`false,nil`), `decode` fills `seqVals`, `executeSimple` replays sequences against history.
- **Dependencies:** Shared FSE state and bitreader helpers from `seqdec.go`.
- **Integration role:** Functional baseline for non-amd64/noasm builds; also conceptual reference for asm paths.
- **Risks/study notes:** More explicit logic makes it best for understanding invariants and debugging architecture-specific issues.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/seqenc.go`
- **Purpose:** Sequence encoder helpers: coder reuse/swap and LL/ML/offset code mapping tables.
- **Important symbols/config:** `seqCoders.setPrev`, `llCodeTable`/`mlCodeTable`, `llBitsTable`/`mlBitsTable`, `llCode`/`mlCode`/`ofCode`.
- **Dependencies:** `bits.Len32` and shared symbol limits.
- **Integration role:** Converts raw sequence lengths/offsets into entropy-coded symbol domains and manages cross-block coder reuse.
- **Risks/study notes:** Reuse flags (`reUsed`) affect whether FSE tables can be referenced/written; code tables encode zstd format semantics and must stay spec-aligned.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/simple_go124.go`
- **Purpose:** Go 1.24+ convenience API with cached weak-referenced singleton encoder/decoder (`EncodeTo`, `DecodeTo`).
- **Important symbols/config:** `weak.Pointer` cache, `weakMu`, fixed options (1MiB window, low-mem, NumCPU concurrency, decoder max 1GiB).
- **Dependencies:** `weak` package, runtime finalizer for decoder close.
- **Integration role:** Fast easy-path API avoiding repeated constructor cost.
- **Risks/study notes:** Global lock can serialize high-concurrency callers; fixed safety/perf options may be unsuitable for all workloads.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/snappy.go`
- **Purpose:** Streaming Snappy-framed → zstd conversion without full materialized decompression/recompression pipeline.
- **Important symbols/config:** `SnappyConverter.Convert`, chunk type handling, `decodeSnappy`, `snappyCRC`, `snappyDecodedLen`.
- **Dependencies:** `internal/snapref` decode fallback, `huff0`, `blockEnc`, Snappy framing constants/CRC.
- **Integration role:** Interop/bridge utility for fast recompression workflows.
- **Risks/study notes:** Comments explicitly warn conversion may propagate faulty streams and not validate all CRC paths; chunk parsing has many corruption checks and size limits.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/zip.go`
- **Purpose:** Zip ecosystem adapters for zstd compression/decompression with pooling.
- **Important symbols/config:** method IDs (`93`, deprecated `20`), pooled reader/writer wrappers, forced decode concurrency 1 and default 128MiB max window.
- **Dependencies:** `sync.Pool`, `NewReader`/`NewWriter`, mutex-guarded pooled wrappers.
- **Integration role:** Plug-in points for registering zstd in zip libraries.
- **Risks/study notes:** Object pooling improves throughput but requires strict lifecycle (`Close`/EOF) to avoid reuse bugs; custom opts still force concurrency 1.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/klauspost/compress/zstd/zstd.go`
- **Purpose:** Package-level constants, debug switches, shared errors, and small utility wrappers.
- **Important symbols/config:** debug flags, `zstdMinMatch`, `fcsUnknown`, comprehensive error variables (`ErrMagicMismatch`, `ErrCRCMismatch`, etc.), `println`/`printf` gated logging.
- **Dependencies:** `internal/le` load helpers, standard `errors`/`log`/`math`.
- **Integration role:** Central definitions consumed across encoder/decoder/frame/block modules.
- **Risks/study notes:** Debug flags are compile-time constants (not runtime toggles); shared error semantics form part of external contract and internal control flow.

