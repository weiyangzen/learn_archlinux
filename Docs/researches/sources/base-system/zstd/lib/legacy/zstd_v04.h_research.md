# Research: sources/base-system/zstd/lib/legacy/zstd_v04.h

Source group: `group-009597-4555cef38762`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/lib/legacy/zstd_v03.c`

- **Purpose**: Self-contained legacy decompressor for Zstd **v0.3** frames (`ZSTD_magicNumber = 0xFD2FB523`), including inlined mem/bitstream/FSE/HUF decoding primitives and streaming decode state machine.
- **Important symbols/configuration**:
  - `ZSTDv03_Dctx_s`: holds FSE tables, literal buffer, streaming phase/expected input size, prefix history pointers.
  - Block/sequence pipeline: `ZSTD_getcBlockSize()` → `ZSTD_decodeLiteralsBlock()` → `ZSTD_decodeSeqHeaders()` → `ZSTD_decompressSequences()` → `ZSTD_execSequence()`.
  - Entropy decoders embedded locally: `BIT_*`, `FSE_*`, `HUF_*`.
  - Tunables/macros: `BLOCKSIZE`, `MLbits/LLbits/Offbits`, `ZSTD_HEAPMODE`, `ZSTD_LEGACY_SUPPORT`.
- **Dependencies**: `zstd_v03.h`, `../common/compiler.h`, `../common/error_private.h`, libc (`memcpy/memmove/memset/malloc/free`), optional compiler intrinsics (`_BitScanReverse`, GCC builtins).
- **Integration role**: compatibility backend used by top-level zstd legacy dispatch to decode old archives/frames; exposes one-shot + streaming C API wrappers (`ZSTDv03_decompress`, `ZSTDv03_createDCtx`, `ZSTDv03_decompressContinue`, etc.).
- **Risks**:
  - Explicit unsupported paths: RLE block type in frame decode returns `ERROR(GENERIC)`.
  - Large amount of inlined legacy code increases audit surface (manual bit parsing, pointer arithmetic, overlap copy paths).
  - Header/API drift risk: header declares `ZSTDv03_decompressDCtx`, but this file does not export a `ZSTDv03_*` wrapper for that exact symbol.
- **Study notes**:
  - Verify ABI symbol set against `zstd_v03.h` in build artifacts.
  - Fuzz sequence/literals parsers (`ZSTD_decodeSeqHeaders`, `ZSTD_decodeSequence`) and boundary cases around `BIT_reloadDStream`.
  - Compare behavior with modern zstd legacy shim for unsupported block modes.

## FILE: `sources/base-system/zstd/lib/legacy/zstd_v03.h`

- **Purpose**: Public legacy API contract for decoding **v0.3.x** frames.
- **Important symbols/configuration**:
  - Core API: `ZSTDv03_decompress`, `ZSTDv03_isError`.
  - Frame introspection: `ZSTDv03_findFrameSizeInfoLegacy`.
  - Streaming API: `ZSTDv03_Dctx`, `ZSTDv03_resetDCtx`, `ZSTDv03_nextSrcSizeToDecompress`, `ZSTDv03_decompressContinue`.
  - Version marker: `ZSTDv03_magicNumber 0xFD2FB523`.
- **Dependencies**: only `<stddef.h>` and external linkage guards.
- **Integration role**: consumed by legacy-dispatch layer and downstream callers needing old frame support.
- **Risks**:
  - Comment typo references `ZSTDv01_isError()` in a v03 header block.
  - Declares `ZSTDv03_decompressDCtx`; implementation parity should be checked (potential missing export in `zstd_v03.c`).
- **Study notes**:
  - Confirm symbol availability in produced library and update header/docs if intentionally omitted.
  - Keep this header isolated from modern API to avoid accidental cross-version type mixing.

## FILE: `sources/base-system/zstd/lib/legacy/zstd_v04.c`

- **Purpose**: Self-contained decompressor for Zstd **v0.4** (`ZSTD_MAGICNUMBER = 0xFD2FB524`), with direct streaming and buffered streaming (`ZBUFFv04`) support, plus optional dictionary-assisted decode.
- **Important symbols/configuration**:
  - `ZSTDv04_Dctx_s`: decode tables, rolling history pointers (`base/vBase/dictEnd`), staged streaming state (`ZSTD_dStage`), frame params, literal buffer.
  - Streaming stages: `ZSTDds_getFrameHeaderSize` → `ZSTDds_decodeFrameHeader` → `ZSTDds_decodeBlockHeader` → `ZSTDds_decompressBlock`.
  - Buffered wrapper `ZBUFFv04_DCtx_s` with `ZBUFFds_*` state machine and internal in/out ring-like buffers.
  - Dictionary path: `ZSTD_decompress_usingDict`, `ZSTD_decompress_insertDictionary`, `ZSTD_checkContinuity`.
  - Embedded entropy stack again (`BIT/FSE/HUF`) and shared macros/constants (`BLOCKSIZE`, `MINMATCH`, FSE logs, etc.).
- **Dependencies**: `zstd_v04.h`, `../common/compiler.h`, `../common/error_private.h`, `../common/debug.h`, libc, compiler intrinsics.
- **Integration role**: compatibility decoder for v0.4 frames, including incremental and buffered APIs used by legacy consumers needing small-chunk input handling.
- **Risks**:
  - RLE block type still unimplemented (`ERROR(GENERIC)`).
  - Complex external-dictionary/prefix window math (`vBase/dictEnd/base`) is correctness-sensitive.
  - Potential API mismatch: header expects `ZSTDv04_isError`, but this source exposes `ZBUFFv04_isError` and uses internal `ZSTD_isError`.
- **Study notes**:
  - Validate exported symbol set vs `zstd_v04.h` (especially `ZSTDv04_isError`).
  - Add regression vectors for dictionary boundary matches and non-contiguous destination streaming.
  - Review reserved-bit handling in `ZSTD_getFrameParams` for strictness vs compatibility expectations.

## FILE: `sources/base-system/zstd/lib/legacy/zstd_v04.h`

- **Purpose**: Public legacy API surface for **v0.4.x** decompression, including one-shot, direct streaming, and buffered streaming (`ZBUFFv04`).
- **Important symbols/configuration**:
  - Core: `ZSTDv04_decompress`, `ZSTDv04_decompressDCtx`, `ZSTDv04_findFrameSizeInfoLegacy`, `ZSTDv04_isError`.
  - Direct streaming: `ZSTDv04_resetDCtx`, `ZSTDv04_nextSrcSizeToDecompress`, `ZSTDv04_decompressContinue`.
  - Buffered streaming: `ZBUFFv04_*` create/free/init/dictionary/continue + error helpers + recommended buffer sizes.
  - Version marker: `ZSTDv04_magicNumber 0xFD2FB524`.
- **Dependencies**: only `<stddef.h>` and C/C++ linkage guards.
- **Integration role**: contract layer for callers decoding historical v0.4 frames, especially in chunked I/O pipelines.
- **Risks**:
  - Comment typo still references `ZSTDv01_isError()` in legacy docs.
  - Needs implementation parity checks for all declared functions (`ZSTDv04_isError` is a notable one to verify).
- **Study notes**:
  - Keep this API frozen for compatibility; fix doc typos without changing behavior.
  - If symbols are intentionally absent, adjust declarations or add compatibility wrappers.

