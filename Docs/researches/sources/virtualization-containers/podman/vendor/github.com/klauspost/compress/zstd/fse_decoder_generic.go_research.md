# Research: sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go

Source group: `group-035307-b12732680c06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/encoder_options.go`
- Purpose: defines encoder option plumbing (`EOption`), default option state, compression levels, and option-to-encoder selection.
- Important symbols/config: `encoderOptions`, `setDefault`, `encoder()`, `With*` option functions, `EncoderLevel` enum + parsing helpers.
- Dependencies: `runtime` (`GOMAXPROCS`), `math` for buffer reset bounds, `math/bits` for dict size checks, `loadDict`/`dict` and concrete encoder types.
- Integration role: central configuration entry point used by `NewWriter`/reset paths; enforces invariants (window/block power-of-two, reset-time immutability for specific options).
- Risks/study notes: many options are reset-sensitive (`resetOpt` guard); `WithEncoderLevel` mutates defaults (window/block/all-lit entropy) unless custom overrides were set.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/framedec.go`
- Purpose: parses zstd frame headers, handles skippable frames, validates limits, and drives block decode + frame CRC verification.
- Important symbols/config: `frameDec`, `reset`, `next`, `runDecoder`, `checkCRC`, `WindowSize/FrameContentSize/DictionaryID/SingleSegment`.
- Dependencies: `xxhash` digest for frame checksum, `byteBuffer`/`blockDec`/`history`, decoder limits from `decoderOptions`.
- Integration role: first-stage decoder state machine before sequence/literal decode; sets history allocation policy based on window and low-mem mode.
- Risks/study notes: strict size checks can raise `ErrDecoderSizeExceeded`/`ErrFrameSizeExceeded`; contains unconditional `println` paths (not gated by debug) that can leak noisy logs.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/frameenc.go`
- Purpose: builds frame headers and optional skippable padding frames on encode.
- Important symbols/config: `frameHeader.appendTo`, `calcSkippableFrame`, `skippableFrame`, `maxHeaderSize`, `skippableFrameHeader`.
- Dependencies: `encoding/binary`, `math/bits` for window descriptor log encoding, `io.Reader` for random padding fill.
- Integration role: produces wire-format frame prolog/aux frames used by encoder output pipeline.
- Risks/study notes: caller must provide valid `WindowSize`/`ContentSize`; `calcSkippableFrame` panics on invalid args and `skippableFrame` enforces uint32 payload bounds.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_decoder.go`
- Purpose: core FSE decode-table/state logic: parses normalized counts and builds symbol/state tables.
- Important symbols/config: `fseDecoder`, `readNCount`, `buildDtable` contract, `decSymbol` packed layout, `transform`, `fseState.init`.
- Dependencies: internal bit/byte readers (`byteReader`, `bitReader`), base-offset tables for LL/ML/OF transforms.
- Integration role: used by sequence decoders for literals-length/match-length/offset streams.
- Risks/study notes: many corruption checks (`remaining`, `bitCount`, totals); packed `decSymbol` bitfields are performance-critical and easy to break if layout changes.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.go`
- Purpose: amd64 wrapper dispatching `buildDtable` to assembly implementation.
- Important symbols/config: `buildDtableAsmContext`, `buildDtable_asm`, asm error code mapping constants.
- Dependencies: generated assembly routine and exact struct-field ABI alignment.
- Integration role: fast-path for FSE table construction on amd64 when asm enabled.
- Risks/study notes: Go and asm must stay in sync (context layout + error codes); mismatches surface as confusing table-build errors.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.s`
- Purpose: generated assembly implementation of FSE `buildDtable`.
- Important symbols/config: phases are init low-prob symbols, spread symbols, build decoding table; returns encoded error codes.
- Dependencies: assumes `fseDecoder` field offsets and `buildDtableAsmContext` ABI.
- Integration role: performance substitute for generic `buildDtable`.
- Risks/study notes: generated artifact (`DO NOT EDIT`); any field offset drift in Go structs can silently corrupt decode behavior.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go`
- Purpose: portable Go implementation of FSE decode table build.
- Important symbols/config: `buildDtable` with three phases (init, spread, build), checks for `position==0`, `newState` bounds.
- Dependencies: shared `fseDecoder`/`decSymbol` helpers.
- Integration role: fallback when asm is unavailable.
- Risks/study notes: correctness reference for asm variants; useful baseline when debugging arch-specific issues.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_encoder.go`
- Purpose: FSE encoding-table creation, normalization, header writing, and state machine setup for sequence encoding.
- Important symbols/config: `fseEncoder`, `normalizeCount/normalizeCount2`, `buildCTable`, `writeCount`, `approxSize`, `cState`.
- Dependencies: shared symbol tables/constants (`maxMatchLengthSymbol`, `highBit`), bit writer infrastructure.
- Integration role: drives LL/ML/OF entropy coding in compressor block pipeline.
- Risks/study notes: normalization has corner-case fallback; `preDefined`/`reUsed` flags alter behavior and can bypass header writes.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/fse_predefined.go`
- Purpose: initializes predefined zstd FSE tables and matching encoder tables once.
- Important symbols/config: `fsePredef`, `fsePredefEnc`, `symbolTableX`, `initPredefined` with `sync.Once`.
- Dependencies: format-defined distributions, `fillBase`, decoder/encoder table builders.
- Integration role: fast/default table reuse path for both decode and encode.
- Risks/study notes: hardcoded distribution vectors must match zstd spec; initialization panics on inconsistencies (intentional fail-fast).

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/hash.go`
- Purpose: hash primitive used for match finding with variable minimum-match lengths.
- Important symbols/config: prime constants for 3..8-byte hashing, `hashLen(u, length, mls)`.
- Dependencies: none beyond integer ops.
- Integration role: hot path in encoders’ match tables/chains.
- Risks/study notes: requires `length < 32` and `mls` semantics; wrong constant/shift tuning hurts compression ratio and speed.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/history.go`
- Purpose: frame/block history buffer and decoder-side state carry-over (huffman tree, offsets, sequence decoders, dictionary).
- Important symbols/config: `history.reset`, `setDict`, `append`, `ensureBlock`, `appendKeep`.
- Dependencies: `huff0` scratch pooling and sequence decoder structs.
- Integration role: shared state between blocks and across frame decode loop.
- Risks/study notes: append/discard logic is window-bound and subtle; dictionary-attached Huffman scratch must not be returned to pool incorrectly.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.go`
- Purpose: declares amd64 asm `matchLen` entry point.
- Important symbols/config: contract `len(a) <= len(b)` and `len(a) > 0`.
- Dependencies: `matchlen_amd64.s`.
- Integration role: optimized common-prefix length for encoder match extension.
- Risks/study notes: caller must satisfy preconditions; no safety checks inside declaration boundary.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.s`
- Purpose: assembly implementation of prefix match length (8-byte chunks then tail 4/2/1).
- Important symbols/config: `TZCNTQ` vs `BSFQ` path (`GOAMD64_v3`), byte-count derivation from trailing-zero bits.
- Dependencies: ABI of Go slice arguments and amd64 instruction availability.
- Integration role: speed-critical helper for compressor.
- Risks/study notes: generated/low-level logic is sensitive to bounds assumptions from caller.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/matchlen_generic.go`
- Purpose: portable Go `matchLen` fallback using 64-bit little-endian loads.
- Important symbols/config: chunked XOR + `bits.TrailingZeros64`, tail byte loop.
- Dependencies: `internal/le` loads.
- Integration role: non-amd64/noasm match-length backend.
- Risks/study notes: correctness reference for asm; still assumes `a` is shortest slice.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/seqdec.go`
- Purpose: sequence decoding/execution core (LL/ML/offset), including dictionary-aware reconstruction.
- Important symbols/config: `sequenceDec`, `sequenceDecs`, `decodeSync`, `execute`, `next`, `adjustOffset`.
- Dependencies: FSE decoders/states, bitreader, history, dictionary content.
- Integration role: central block payload reconstruction after literals/sequence headers are parsed.
- Risks/study notes: repeated-offset rules are subtle; many guardrails for literal exhaustion, max block size, match offset validity, and overlapping copy behavior.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.go`
- Purpose: amd64 acceleration wrappers for sequence decode/execute paths, including BMI2 variants and sync decode path.
- Important symbols/config: asm context structs (`decodeSyncAsmContext`, `decodeAsmContext`, `executeAsmContext`), error code constants, runtime CPU dispatch.
- Dependencies: `internal/cpuinfo`, multiple asm entry points in `seqdec_amd64.s`.
- Integration role: high-throughput decoding path on amd64; falls back to generic when unsupported.
- Risks/study notes: `useSafe` forced true due past fuzz crashes; error-code mapping must match asm exactly.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.s`
- Purpose: generated assembly for sequence decode, sync decode, and execution loops (with and without BMI2/safe copies).
- Important symbols/config: multiple exported routines (`sequenceDecs_decode*`, `executeSimple*`), explicit error exits (`1..6`), tight copy loops.
- Dependencies: exact field offsets for `sequenceDecs`, bitreader, context structs.
- Integration role: primary performance engine for amd64 decompression.
- Risks/study notes: very high maintenance sensitivity to struct layout/toolchain changes; generated file should be regenerated, not hand-edited.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/seqdec_generic.go`
- Purpose: portable Go implementation of sequence decode and execute; `decodeSyncSimple` intentionally disabled (returns false) here.
- Important symbols/config: `decode`, `executeSimple`, repeated-offset inline logic, size and literal accounting.
- Dependencies: shared FSE state and bitreader interfaces.
- Integration role: fallback for non-amd64/noasm and behavioral reference for asm paths.
- Risks/study notes: must stay behaviorally aligned with asm versions to avoid platform-specific decode divergence.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/seqenc.go`
- Purpose: sequence encoder helpers: coder swapping/reuse tracking and LL/ML/OF code mapping tables.
- Important symbols/config: `seqCoders`, `setPrev`, `llCode/mlCode/ofCode`, `llBitsTable/mlBitsTable`, `highBit`.
- Dependencies: `math/bits` and FSE encoder instances.
- Integration role: bridges raw sequence values to entropy-coder symbol space and reuse strategy across blocks.
- Risks/study notes: reuse bookkeeping (`reUsed`/symbolLen invalidation) affects adaptive-table behavior and compression efficiency.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/simple_go124.go`
- Purpose: Go 1.24+ convenience API (`EncodeTo`/`DecodeTo`) with weakly-held shared encoder/decoder singletons.
- Important symbols/config: build tag `go1.24`, `weak.Pointer`, `weakMu`, fixed options (1MiB window, lowmem, max decode 1GiB).
- Dependencies: `weak` package, `runtime` finalizer for decoder close.
- Integration role: lightweight one-shot API avoiding repeated allocations.
- Risks/study notes: global lock around singleton retrieval; fixed option profile may not match all workloads.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/snappy.go`
- Purpose: streaming Snappy-to-Zstd converter and Snappy frame/chunk parsing utilities.
- Important symbols/config: `SnappyConverter.Convert`, chunk constants/types, `decodeSnappy`, `snappyDecodedLen`, `snappyCRC`.
- Dependencies: `internal/snapref`, zstd block encoder internals, CRC32 Castagnoli.
- Integration role: fast recompression path without full materialized Snappy decompression/recompression cycle.
- Risks/study notes: explicitly allows faulty Snappy stream to potentially produce faulty zstd stream with limited validation; many corruption checks but not full semantic verification.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/zip.go`
- Purpose: zip integration adapters with pooled zstd encoder/decoder instances.
- Important symbols/config: `ZipMethodWinZip`/`ZipMethodPKWare`, `ZipCompressor`, `ZipDecompressor`, pooled reader/writer wrappers.
- Dependencies: `sync.Pool`, `NewReader`/`NewWriter`, forced decoder concurrency/window defaults.
- Integration role: drop-in constructor hooks for archive/zip libraries.
- Risks/study notes: pooled objects require strict `Close`; read-after-close/write-after-close guarded by explicit errors.

### `sources/virtualization-containers/podman/vendor/github.com/klauspost/compress/zstd/zstd.go`
- Purpose: package-level constants, debug toggles, common errors, and small utility wrappers.
- Important symbols/config: `debug*` flags, `zstdMinMatch`, `fcsUnknown`, exported error vars.
- Dependencies: `internal/le` helpers, `log`, `math`.
- Integration role: shared foundational definitions consumed across encoder/decoder modules.
- Risks/study notes: debug `println/printf` wrappers are globally gated by compile-time constants; error taxonomy here defines most external failure surface.

