# Research: sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go

Source group: `group-027725-4484b0af5714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/encoder_options.go`
- Purpose: Defines encoder option plumbing (`EOption`) and maps high-level settings into concrete encoder implementations.
- Important symbols/configuration: `encoderOptions`, `setDefault`, `encoder()`, `WithEncoder*` option constructors, `EncoderLevel` enum and string/Zstd-level conversion helpers.
- Dependencies: `runtime` (CPU defaults), `math`/`bits` (bounds, dict size checks), internal encoder types (`fastEncoder`, `doubleFastEncoder`, dict variants).
- Integration role: Entry point for `NewWriter`/reset behavior; central policy for mutability across `ResetWithOptions` (some options forbidden to change).
- Risks: Misuse on reset returns runtime errors; window/block interdependence may silently clamp block size; unknown level panics in `encoder()`.
- Study notes: Track `customWindow`, `customBlockSize`, `customALEntropy` flags to understand precedence between defaults, level selection, and explicit user options.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/framedec.go`
- Purpose: Parses zstd frame headers and drives frame-level decode lifecycle, including checksum verification and window/history setup.
- Important symbols/configuration: `frameDec`, `reset`, `next`, `runDecoder`, `checkCRC`, `MinWindowSize`, `MaxWindowSize`, frame magic constants.
- Dependencies: `xxhash` for frame CRC, `byteBuffer`/`blockDec`/`history`, decoder limits from `decoderOptions`.
- Integration role: Bridges raw stream bytes to block decoder execution and enforces safety limits (`maxWindowSize`, `maxDecodedSize`, frame content size constraints).
- Risks: Many malformed-input branches; wrong `WindowSize`/FCS/CRC handling becomes correctness or DoS boundary; debug `println` calls exist in some error paths.
- Study notes: Validate how `SingleSegment` changes header parsing and how `maxSyncLen` and capacity limiting are computed in `runDecoder`.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/frameenc.go`
- Purpose: Serializes zstd frame headers and creates optional skippable padding frames.
- Important symbols/configuration: `frameHeader.appendTo`, `calcSkippableFrame`, `skippableFrame`, `maxHeaderSize`, `skippableFrameHeader`.
- Dependencies: `encoding/binary`, `bits` for window descriptor log math, `io.Reader` for random padding bytes.
- Integration role: Encoder-side frame preamble generation and output-size obfuscation/alignment support.
- Risks: `appendTo` mutates `ContentSize` in case `fcs==1` (value receiver so local only); `skippableFrame` hard-fails on invalid size bounds.
- Study notes: Compare FCS/DictID encoding branches against spec; skippable frame payload comes from caller-provided reader.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_decoder.go`
- Purpose: Core FSE decode-table state, normalized-count parsing, symbol transform, and FSE state bootstrap.
- Important symbols/configuration: `fseDecoder`, `readNCount`, `buildDtable` call site, `decSymbol` packed representation, `transform`, `setRLE`.
- Dependencies: `byteReader`, `bitReader`, base-offset transform tables, binary serialization in `mustReadFrom`.
- Integration role: Supplies sequence/literal entropy decoders with prepared tables from compressed headers or predefined tables.
- Risks: Bitstream parsing is complex and corruption-sensitive; many overflow/consistency checks are critical to avoid invalid table state.
- Study notes: Understand `decSymbol` bit layout (`nbits/addBits/newState/baseline`) since asm and generic paths both rely on this encoding.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.go`
- Purpose: amd64 binding for assembly-accelerated FSE decode-table construction with typed error mapping.
- Important symbols/configuration: `buildDtableAsmContext`, `buildDtable_asm`, error codes (`errorCorruptedNormalizedCounter`, etc.).
- Dependencies: `fse_decoder_amd64.s` generated routine.
- Integration role: Replaces generic `buildDtable` on eligible amd64 builds for speed.
- Risks: Go/asm contract drift (struct offsets, code values) can break decoding or produce misleading errors.
- Study notes: Keep this file synchronized with generator comments (`_generate/gen_fse.go`).

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.s`
- Purpose: Generated assembly implementation of FSE decode-table build.
- Important symbols/configuration: `buildDtable_asm`, phases: low-prob init, symbol spreading, table build, nonzero return codes.
- Dependencies: Exact memory layout of `fseDecoder` and `buildDtableAsmContext`.
- Integration role: Hot-path entropy table build acceleration.
- Risks: Hand/generated asm is brittle to struct/layout changes; minimal guardrails beyond explicit checks.
- Study notes: Treat as generated artifact; inspect generator when debugging logic rather than editing this file directly.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go`
- Purpose: Portable Go fallback for FSE decode-table construction.
- Important symbols/configuration: `buildDtable` generic algorithm using `symbolNext`, `tableStep`, `highThreshold`, `newState` checks.
- Dependencies: `fseDecoder` fields and `highBits` helper.
- Integration role: Correctness reference and non-amd64/noasm path.
- Risks: Returns corruption errors for invalid normalized counters; performance lower than asm.
- Study notes: Useful baseline when validating asm behavior and troubleshooting architecture-specific differences.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_encoder.go`
- Purpose: FSE encoder table construction, normalization, header writing, approximate cost estimation, and encode state logic.
- Important symbols/configuration: `fseEncoder`, `buildCTable`, `normalizeCount`/`normalizeCount2`, `writeCount`, `approxSize`, `cState`.
- Dependencies: Histogram/count data, bit-writer, transform tables, `highBit` helpers.
- Integration role: Produces entropy coding tables used by sequence/literal encoders and decides reuse/new-table tradeoffs.
- Risks: Normalization math is sensitive; invalid totals or edge distributions can trigger fallback paths or internal errors.
- Study notes: Track flags (`useRLE`, `preDefined`, `reUsed`, `zeroBits`) because they heavily alter header emission and table reuse behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/fse_predefined.go`
- Purpose: One-time initialization of predefined zstd FSE decode/encode tables and symbol transforms.
- Important symbols/configuration: `initPredefined`, `fsePredef`, `fsePredefEnc`, `symbolTableX`, `maxTableSymbol`, `bitTables`, `tableIndex`.
- Dependencies: zstd spec default distributions, `sync.Once`, `fillBase`, decoder/encoder table builders.
- Integration role: Fast-path/shared default tables for both decoding and encoding when blocks use predefined modes.
- Risks: Any mismatch with spec tables impacts interoperability; panics on init errors.
- Study notes: File is a good map of literal length/match length/offset code spaces and their base/addBits transforms.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/hash.go`
- Purpose: Hash primitives for match finding at varying match-length sizes.
- Important symbols/configuration: `hashLen`, `prime3bytes`..`prime8bytes`.
- Dependencies: None beyond integer arithmetic.
- Integration role: Core primitive used by fast match finders in encoder paths.
- Risks: Caller must obey assumptions (`mls` 3..8, `length<32`); unsupported `mls` falls back to 4-byte hash.
- Study notes: Hash quality/perf tradeoff is concentrated here; architecture-independent deterministic behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/history.go`
- Purpose: Manages cross-block/frame history buffer, decoder state caches, and dictionary binding.
- Important symbols/configuration: `history` struct, `reset`, `setDict`, `append`, `ensureBlock`, `appendKeep`, `recentOffsets`.
- Dependencies: `huff0` scratch pooling, `sequenceDecs`, dictionary structures.
- Integration role: Shared state container used by frame/block decode loops and dictionary-enabled paths.
- Risks: Buffer capacity/window bookkeeping correctness is critical for offset safety and memory behavior.
- Study notes: `freeHuffDecoder` avoids returning dictionary-owned tree to pool; important for ownership safety.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.go`
- Purpose: Declares amd64 assembly implementation for common-prefix/match length.
- Important symbols/configuration: `matchLen(a,b)` contract (`len(a)<=len(b)`, `len(a)>0`).
- Dependencies: `matchlen_amd64.s`.
- Integration role: Speeds encoder match extension on amd64.
- Risks: Contract violations by callers can cause undefined behavior.
- Study notes: Keep interface assumptions in sync with generic fallback semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.s`
- Purpose: Assembly routine to compute byte match length quickly using 8/4/2/1-byte checks.
- Important symbols/configuration: Uses `XOR` + `TZCNT/BSF` to find first differing byte.
- Dependencies: GOAMD64 feature variants.
- Integration role: Hot loop optimization for match finding.
- Risks: Low-level assumptions about alignment/length; architecture-specific behavior.
- Study notes: Logic mirrors generic algorithm but with chunked comparisons and trailing-zero bit scan.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/matchlen_generic.go`
- Purpose: Portable Go fallback for match-length computation.
- Important symbols/configuration: `matchLen(a,b)` with `le.Load64` + `bits.TrailingZeros64`.
- Dependencies: `internal/le`.
- Integration role: Reference implementation for non-amd64/noasm builds.
- Risks: Lower throughput than asm; still depends on caller precondition that `a` is shortest.
- Study notes: Clear correctness baseline when debugging asm discrepancies.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/seqdec.go`
- Purpose: High-level sequence decode execution logic (including dictionary path) and sync decode fallback orchestration.
- Important symbols/configuration: `seq`, `seqVals`, `sequenceDec`, `sequenceDecs`, `initialize`, `decodeSync`, `adjustOffset`, `execute`.
- Dependencies: FSE decoders/states, bit reader, history/dictionary buffers.
- Integration role: Converts entropy-coded sequence stream into actual literal/match reconstruction in output buffers.
- Risks: Offset/literal/match arithmetic is corruption boundary; overlapping copy logic must be exact for correctness.
- Study notes: `prevOffset` update rules implement zstd repeat-offset semantics, including `litLen==0` special case.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.go`
- Purpose: Go wrappers/context structs for asm-accelerated sequence decode/execute loops.
- Important symbols/configuration: `decodeSyncAsmContext`, `decodeAsmContext`, `executeAsmContext`, error code constants, CPU BMI2 dispatch.
- Dependencies: `seqdec_amd64.s`, `cpuinfo`, `bitReader`, sequence/FSE state.
- Integration role: Chooses asm variant (safe/unsafe, BMI2/non-BMI2, <=56-bit fast path) and maps code to Go errors.
- Risks: `useSafe` is hardcoded true due fuzz-found crashes in unsafe path; indicates historical memory-safety sensitivity.
- Study notes: This file is the control layer; actual compute is in asm but safety/capacity policy is decided here.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.s`
- Purpose: Generated assembly for sequence decoding and execution (multiple variants).
- Important symbols/configuration: Decode functions (`sequenceDecs_decode*`, `decodeSync*`) and execute functions (`executeSimple*`), explicit error-return codes.
- Dependencies: Exact struct/field offsets of Go context types and decoder structs.
- Integration role: Primary performance engine for amd64 decode hot paths.
- Risks: Extremely brittle to layout changes; difficult manual audit; duplicated variants increase maintenance surface.
- Study notes: Use generator source for reasoning; this file is best treated as generated binary logic.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/seqdec_generic.go`
- Purpose: Generic Go implementations for sequence decode/execute and stub for `decodeSyncSimple`.
- Important symbols/configuration: `decode`, `executeSimple`, fast vs regular bitreader path, bounds/error checks.
- Dependencies: `sequenceDecs`, `bitMask`, `bitReader`.
- Integration role: Functional baseline for non-amd64/noasm builds and correctness reference for asm loops.
- Risks: `decodeSyncSimple` returns `(false,nil)` so callers must fall back correctly (as `seqdec.go` does).
- Study notes: Good readable version of state updates and validation logic mirrored by asm.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/seqenc.go`
- Purpose: Sequence-encoding helpers: coder reuse management and code tables for LL/ML/OF symbolization.
- Important symbols/configuration: `seqCoders`, `setPrev`, `llCodeTable`, `mlCodeTable`, `llBitsTable`, `mlBitsTable`, `llCode/mlCode/ofCode`.
- Dependencies: `bits.Len32`.
- Integration role: Feeds sequence entropy encoder with stable code mapping and table reuse strategy between blocks.
- Risks: Reuse flag/slot management mistakes can degrade compression or produce invalid state reuse.
- Study notes: Tables encode zstd symbol mapping policy; `highBit` helper is shared with FSE normalization math.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/simple_go124.go`
- Purpose: Convenience `EncodeTo`/`DecodeTo` API for Go 1.24+, reusing encoder/decoder through weak pointers.
- Important symbols/configuration: `weak.Pointer[Encoder/Decoder]`, global `weakMu`, fixed option sets (1MiB window, low-mem, 1GiB decode cap).
- Dependencies: `weak` package, runtime finalizers.
- Integration role: Lightweight high-level API minimizing persistent strong references while enabling reuse.
- Risks: Global lock can serialize callers; weakly-held objects may be collected frequently, causing re-creation overhead.
- Study notes: Decoder installs finalizer to call `Close`; this path differs from explicit pool-based APIs elsewhere.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/snappy.go`
- Purpose: Streaming Snappy-to-zstd converter without full intermediate materialization, plus Snappy framing/parser helpers.
- Important symbols/configuration: `SnappyConverter.Convert`, Snappy chunk constants, `decodeSnappy`, `snappyCRC`, `snappyDecodedLen`, errors.
- Dependencies: `internal/snapref`, `huff0`, block encoder internals, CRC32 Castagnoli.
- Integration role: Interop utility for recompressing Snappy-framed streams into zstd frames quickly.
- Risks: Documented tradeoff: may pass through certain stream faults without full semantic validation; many corruption checks but not full fidelity.
- Study notes: Converter often reconstructs zstd sequences directly from Snappy copy/literal ops; incompressible fallback fully decodes block then literal-encodes.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/zip.go`
- Purpose: Zip integration helpers exposing pooled zstd compressor/decompressor factories.
- Important symbols/configuration: `ZipMethodWinZip=93`, `ZipMethodPKWare=20` (deprecated), `ZipCompressor`, `ZipDecompressor`, pooled reader/writer wrappers.
- Dependencies: `sync.Pool`, core `NewReader`/`NewWriter`.
- Integration role: Adapter layer for Go zip libraries with sane defaults (`lowmem`, max window, forced concurrency 1 on decode).
- Risks: Pool objects must be reset/closed correctly; wrappers guard with mutex but misuse after close returns explicit errors.
- Study notes: Custom options create separate pool; default decompressor pool is global and preconfigured.

### `sources/virtualization-containers/buildah/vendor/github.com/klauspost/compress/zstd/zstd.go`
- Purpose: Package-level constants, debug toggles, shared errors, and small internal helpers.
- Important symbols/configuration: debug flags (`debugDecoder`, etc.), `zstdMinMatch`, `fcsUnknown`, exported error vars (`ErrMagicMismatch`, `ErrDecoderSizeExceeded`, etc.).
- Dependencies: `internal/le` for load helpers, `log` for gated debug output.
- Integration role: Central error contract and global configuration consumed across encoder/decoder codepaths.
- Risks: Debug logging functions shadow builtin names (`println`/`printf`) intentionally; changes here affect package-wide diagnostics.
- Study notes: Error taxonomy here defines most externally observable failure modes for malformed input and resource-limit enforcement.

