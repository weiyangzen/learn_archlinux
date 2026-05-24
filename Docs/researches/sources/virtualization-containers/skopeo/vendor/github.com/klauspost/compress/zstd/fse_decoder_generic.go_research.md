# Research: sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go

Source group: `group-037329-733b9745aedb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/encoder_options.go`
- **Purpose:** Defines encoder option plumbing (`EOption`) and option state (`encoderOptions`), plus level mapping and option validation.
- **Important symbols/config:** `encoderOptions.setDefault`, `encoderOptions.encoder()` (selects concrete encoder by `EncoderLevel` and dictionary), option funcs like `WithWindowSize`, `WithEncoderConcurrency`, `WithEncoderLevel`, `WithEncoderDict*`.
- **Dependencies:** `runtime` (`GOMAXPROCS`), `math/bits`, internal `dict` loader (`loadDict`), encoder types (`fastEncoder`, `doubleFastEncoder`, etc.).
- **Integration role:** Central configuration entrypoint for `NewWriter`/`ResetWithOptions`; enforces immutable-on-reset options (concurrency/window/level/lowMem).
- **Risks:** Reset-time option mutation errors; invalid window/padding sizes; dictionary raw content up to 2GiB guard only on 64-bit path.
- **Study notes:** Level choice also changes defaults (`windowSize`, `blockSize`, `allLitEntropy`), so option ordering matters when composing options.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/framedec.go`
- **Purpose:** Parses Zstd frame headers, enforces frame/window constraints, drives block-by-block decode, and verifies/consumes frame CRC.
- **Important symbols/config:** `frameDec.reset`, `frameDec.runDecoder`, `frameMagic`, `skippableFrameMagic`, `MinWindowSize`, `MaxWindowSize`.
- **Dependencies:** `byteBuffer` input abstraction, `blockDec`, `history`, `xxhash` CRC, decoder limits in `decoderOptions`.
- **Integration role:** Bridge between stream framing and block decode pipeline; sets `history.allocFrameBuffer` policy (`lowMem` aware).
- **Risks:** Size/accounting checks are critical (`FrameContentSize`, `maxDecodedSize`, cap limits); malformed frame descriptor bits handled as hard errors.
- **Study notes:** Single-segment frames infer window from content size when no explicit window descriptor exists.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/frameenc.go`
- **Purpose:** Emits frame headers and optional skippable padding frames.
- **Important symbols/config:** `frameHeader.appendTo`, `calcSkippableFrame`, `skippableFrame`, `maxHeaderSize`, `skippableFrameHeader`.
- **Dependencies:** `encoding/binary`, `math/bits`, `io.Reader` for random padding bytes.
- **Integration role:** Used by encoder to construct standards-compliant frame prelude and output-size obfuscation/padding.
- **Risks:** `ContentSize` mutation in `appendTo` path (`fcs==1` subtracts 256 on copy receiver, safe but easy to misread); skippable frame bounds (`<8`, `>uint32`) enforced.
- **Study notes:** `SingleSegment` suppresses window descriptor; dict ID encoding is variable-width.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_decoder.go`
- **Purpose:** Core FSE decoding structures and normalized-count parsing (`readNCount`) for building decode tables.
- **Important symbols/config:** `fseDecoder`, `decSymbol` packed representation, `readNCount`, `transform`, `setRLE`, constants (`tablelogAbsoluteMax`, `maxTablesize`).
- **Dependencies:** custom `byteReader`, bitstream math, downstream `buildDtable` (asm/generic), `baseOffset` transform tables.
- **Integration role:** Decodes entropy tables for sequences (LL/ML/OF) and transforms them into fast runtime lookup form.
- **Risks:** Corruption detection is subtle (remaining totals, bitCount bounds, symbolLen); bitstream advance logic is easy to break.
- **Study notes:** `decSymbol` bit packing minimizes per-symbol decode overhead versus struct fields.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.go`
- **Purpose:** AMD64-specific wrapper around assembly `buildDtable_asm`.
- **Important symbols/config:** `buildDtableAsmContext`, error code mapping (`errorCorruptedNormalizedCounter`, etc.), `buildDtable`.
- **Dependencies:** `buildDtable_asm` symbol from `.s`, shared `fseDecoder` fields.
- **Integration role:** Fast path for FSE decode table construction on amd64; returns descriptive Go errors from asm status codes.
- **Risks:** Must stay in sync with generator (`gen_fse.go`) and error code semantics.
- **Study notes:** Context captures extra diagnostic params from assembly for better error messages.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_decoder_amd64.s`
- **Purpose:** Generated asm implementation of `fseDecoder.buildDtable`.
- **Important symbols/config:** phases: low-prob init (`-1` norms), symbol spread by `tableStep`, decode table construction with new-state checks.
- **Dependencies:** exact `fseDecoder` layout offsets; error reporting via `buildDtableAsmContext`.
- **Integration role:** Performance-critical entropy-table setup for amd64.
- **Risks:** Layout/offset drift can silently corrupt behavior; generated file should not be hand-edited.
- **Study notes:** Encodes same logic as generic implementation, plus explicit error exits for invalid position/newState invariants.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_decoder_generic.go`
- **Purpose:** Portable Go fallback for FSE decode table construction.
- **Important symbols/config:** `buildDtable` with three phases (init/spread/build), `position!=0` corruption check.
- **Dependencies:** `tableStep`, `highBits`, `decSymbol` setters.
- **Integration role:** Non-amd64/noasm correctness path and functional reference for asm implementation.
- **Risks:** Same normalized-counter correctness hazards; overflow/state checks are correctness-critical.
- **Study notes:** Good reference to understand asm behavior semantically.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_encoder.go`
- **Purpose:** FSE encoder table construction, histogram normalization, table/header writing, and symbol cost estimation.
- **Important symbols/config:** `fseEncoder`, `buildCTable`, `normalizeCount`/`normalizeCount2`, `writeCount`, `bitCost`, `approxSize`.
- **Dependencies:** sequence symbol limits (`maxMatchLengthSymbol`), bit utilities (`highBit`), predef/reuse flags.
- **Integration role:** Produces LL/ML/OF entropy tables for sequence encoding and table reuse heuristics.
- **Risks:** Normalization edge cases (distribution rounding, low-prob handling) can break decoder compatibility if wrong.
- **Study notes:** `preDefined`, `reUsed`, `useRLE` flags deeply affect whether table headers are emitted and how states are built.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/fse_predefined.go`
- **Purpose:** Initializes Zstd spec predefined FSE tables (decoder+encoder) and base-offset transform tables.
- **Important symbols/config:** globals `fsePredef`, `fsePredefEnc`, `symbolTableX`, `initPredefined` guarded by `sync.Once`.
- **Dependencies:** hardcoded distributions from Zstd spec/reference implementation; `buildDtable`, `transform`, `buildCTable`.
- **Integration role:** Enables predefined entropy mode without transmitting dynamic tables.
- **Risks:** Hardcoded constants must match spec; bad constants panic at init.
- **Study notes:** Also seeds encoder counterparts from decoder norms, ensuring symmetry.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/hash.go`
- **Purpose:** Rolling hash primitive for match finding, parameterized by match-length size (`mls`).
- **Important symbols/config:** `hashLen`, prime constants (`prime3bytes`..`prime8bytes`).
- **Dependencies:** none beyond integer ops.
- **Integration role:** Used by encoder matchers to index hash tables for candidate matches.
- **Risks:** Invalid `length`/`mls` usage degrades match quality or correctness assumptions (comments constrain valid ranges).
- **Study notes:** Defaults to 4-byte hash path for unsupported `mls` values.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/history.go`
- **Purpose:** Maintains cross-block decode history, recent offsets, and decoder state objects.
- **Important symbols/config:** `history.reset`, `setDict`, `append`, `ensureBlock`, `appendKeep`, `recentOffsets`.
- **Dependencies:** `huff0` scratch pooling, `sequenceDecs`, dictionary metadata.
- **Integration role:** Shared mutable context between block decodes; enforces window retention and memory policy.
- **Risks:** Buffer movement/discard logic is subtle; incorrect `ignoreBuffer`/window handling can corrupt match references.
- **Study notes:** `setDict` primes both sequence decoders and literal Huffman tree from dictionary.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.go`
- **Purpose:** Declares amd64 assembly `matchLen` routine.
- **Important symbols/config:** `matchLen(a,b)` contract: `len(a)<=len(b)` and `len(a)>0`.
- **Dependencies:** implementation in `matchlen_amd64.s`.
- **Integration role:** Fast longest-common-prefix primitive for encoder match search.
- **Risks:** Caller must honor preconditions; no Go-side checks here.
- **Study notes:** `go:noescape` indicates no heap escape from slice args.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/matchlen_amd64.s`
- **Purpose:** ASM implementation of common-prefix length (`matchLen`) with 8/4/2/1-byte fallback steps.
- **Important symbols/config:** uses `TZCNTQ` when `GOAMD64_v3`, else `BSFQ`, then shifts to byte count.
- **Dependencies:** amd64 instruction set; function signature layout.
- **Integration role:** Hot-path accelerator for match finding.
- **Risks:** Architecture-specific assumptions; subtle register-width operations (`LEAL`) require careful generator/manual maintenance.
- **Study notes:** First mismatch detected via XOR of 8-byte chunks, then trailing-zero bits -> byte offset.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/matchlen_generic.go`
- **Purpose:** Portable Go fallback for match length calculation.
- **Important symbols/config:** loops on 8-byte loads (`le.Load64`) and `bits.TrailingZeros64`.
- **Dependencies:** internal little-endian helpers (`internal/le`), `math/bits`.
- **Integration role:** Non-amd64/noasm equivalent of asm routine.
- **Risks:** Depends on caller giving `a` as shorter slice; final byte loop prevents overread.
- **Study notes:** Clear reference for asm behavior and correctness tests.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/seqdec.go`
- **Purpose:** Sequence decode orchestration and execution (LL/ML/offset) against history/dictionary.
- **Important symbols/config:** `sequenceDecs.initialize`, `decodeSync`, `next`, `adjustOffset`, `execute` (dict-aware).
- **Dependencies:** `fseDecoder` states, `bitReader`, `history`, dictionary content, `maxMatchLen`/window constraints.
- **Integration role:** Core of block decompression after literals/sequence tables are parsed.
- **Risks:** Offset-repeat logic is intricate; numerous corruption checks (`mo==0&&ml>0`, literal underflow, block-size overflow) are essential.
- **Study notes:** Has fast path inlined state updates and split execution strategies for dict/no-dict.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.go`
- **Purpose:** Go wrappers selecting amd64 asm decode/execute routines (BMI2 and safe/unsafe variants).
- **Important symbols/config:** `decodeSyncAsmContext`, `decodeAsmContext`, error code constants, CPU feature gate via `cpuinfo.HasBMI2`.
- **Dependencies:** assembly entry points in `seqdec_amd64.s`, `bitReader`, `sequenceDecs` state layout.
- **Integration role:** Replaces generic sequence decode loops on amd64 for throughput; keeps Go-level error translation.
- **Risks:** Unsafe copy path intentionally disabled (`useSafe=true`) due to fuzz-found crashes; indicates prior memory-safety issues.
- **Study notes:** Distinguishes “decode only” and “decode+execute sync” paths; supports 56-bit-optimized variants.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/seqdec_amd64.s`
- **Purpose:** Generated asm for sequence decode and execute hot loops (multiple variants: base/BMI2, sync/non-sync, safe/unsafe).
- **Important symbols/config:** returns compact error codes (`errorOverread`, `errorNotEnoughSpace`, etc.); updates recent offsets and bitreader state in-register.
- **Dependencies:** exact struct field offsets for `sequenceDecs`, `bitReader`, context structs.
- **Integration role:** Main performance engine for decompression on amd64.
- **Risks:** Very high maintenance sensitivity to layout changes; generated provenance (`gen.go`) is critical for regeneration correctness.
- **Study notes:** Contains explicit guarded copy strategies and overlap handling; safe variants use bounded copy logic.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/seqdec_generic.go`
- **Purpose:** Generic implementations for sequence decode and execute; `decodeSyncSimple` intentionally disabled (returns false,nil) here.
- **Important symbols/config:** `decode` fills `seqVals` with validation; `executeSimple` applies sequences to output/history.
- **Dependencies:** `bitReader`, FSE tables/states, shared `bitMask`.
- **Integration role:** Portable fallback and semantic baseline for asm implementations.
- **Risks:** `decodeSyncSimple` no-op means sync-optimized path unavailable off amd64/noasm; performance, not correctness.
- **Study notes:** Good readability reference for offset adjustment and state-transition logic.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/seqenc.go`
- **Purpose:** Sequence encoding utilities: code tables for LL/ML/offset and coder reuse management.
- **Important symbols/config:** `seqCoders.setPrev`, `llCode`, `mlCode`, `ofCode`, tables `llCodeTable`, `mlCodeTable`, `llBitsTable`, `mlBitsTable`.
- **Dependencies:** `fseEncoder`, `math/bits`.
- **Integration role:** Converts raw sequence values into symbol codes and manages per-block FSE coder reuse/history.
- **Risks:** Reuse bookkeeping (`reUsed`, `symbolLen` invalidation) affects compression ratio and table emission correctness.
- **Study notes:** `highBit` helper shared with FSE sizing logic.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/simple_go124.go`
- **Purpose:** Go 1.24+ convenience API with weakly-referenced singleton encoder/decoder (`EncodeTo`, `DecodeTo`).
- **Important symbols/config:** build tag `go1.24`, `weak.Pointer`, options: encoder low-mem + 1MiB window; decoder max memory 1GiB.
- **Dependencies:** `runtime`, `sync`, `weak`, core `NewWriter/NewReader`.
- **Integration role:** Low-friction API for one-shot encode/decode with cached instances and minimal setup cost.
- **Risks:** Global lock (`weakMu`) serializes instance retrieval; shared encoder/decoder reuse may need thread-safety guarantees from underlying types.
- **Study notes:** Decoder installs finalizer to `Close`; encoder path panics on init failure, decoder returns wrapped error.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/snappy.go`
- **Purpose:** Streaming Snappy-to-Zstd converter avoiding full intermediate decompression/recompression.
- **Important symbols/config:** `SnappyConverter.Convert`, chunk constants/types, `decodeSnappy`, `snappyCRC`, `snappyDecodedLen`.
- **Dependencies:** Snappy framing format, `snapref` decoder, `blockEnc`, `huff0`, CRC32 Castagnoli.
- **Integration role:** Interop tool for fast migration/transcoding of Snappy-framed streams to Zstd.
- **Risks:** Explicitly notes possible faulty output for faulty Snappy without all checks; partial CRC handling; heavy reliance on framing correctness.
- **Study notes:** On incompressible converted block, falls back to full Snappy decode then literal-only Zstd block.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/zip.go`
- **Purpose:** Zip integration helpers (compressor/decompressor factories) with pooled encoder/decoder reuse.
- **Important symbols/config:** `ZipMethodWinZip` (93), deprecated `ZipMethodPKWare` (20), `ZipCompressor`, `ZipDecompressor`, pooled reader/writer wrappers.
- **Dependencies:** `sync.Pool`, `io`, core `Encoder`/`Decoder` APIs and options.
- **Integration role:** Adapter layer for registering Zstd in Go zip ecosystems with reduced allocation churn.
- **Risks:** Pool objects must be reset/closed correctly; `pooledZipReader.Read` returns custom error on use-after-close/EOF.
- **Study notes:** Decompressor forces concurrency 1 and defaults to lowmem + 128MiB max window unless overridden.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/klauspost/compress/zstd/zstd.go`
- **Purpose:** Package-level constants, debug toggles, common errors, and small shared helpers.
- **Important symbols/config:** `zstdMinMatch`, `fcsUnknown`, error vars (`ErrMagicMismatch`, `ErrDecoderSizeExceeded`, etc.), debug print wrappers.
- **Dependencies:** `internal/le` for fixed-width loads, standard `log`, `bytes`, `math`.
- **Integration role:** Defines shared contract values and error surface across encoder/decoder subsystems.
- **Risks:** Debug flags are compile-time constants; changing them affects logging/assert paths package-wide.
- **Study notes:** `load3232/load6432` wrappers centralize little-endian loads for matcher/decoder internals.

