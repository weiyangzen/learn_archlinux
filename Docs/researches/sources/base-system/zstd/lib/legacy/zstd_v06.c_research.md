# Research: sources/base-system/zstd/lib/legacy/zstd_v06.c

Source group: `group-009599-e479bbf1cca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/legacy/zstd_v06.c`

**Purpose**
- Legacy **zstd v0.6 decompression compatibility implementation**.
- Contains decompression stack from low-level bit/memory helpers through FSE/HUF entropy decoders, frame/block parsing, dictionary handling, and `ZBUFFv06` buffered streaming decode.

**Important symbols / configuration**
- Core context: `struct ZSTDv06_DCtx_s` with FSE/HUF decode tables, literal buffer, frame/block state machine fields.
- Decode stages: `ZSTDv06_dStage` (`getFrameHeaderSize`, `decodeFrameHeader`, `decodeBlockHeader`, `decompressBlock`).
- Streaming wrapper context: `struct ZBUFFv06_DCtx_s` with its own stage machine (`ZBUFFv06_dStage`).
- Key constants/macros:
  - `ZSTDv06_MAGICNUMBER`, `ZSTDv06_DICT_MAGIC`
  - `ZSTDv06_BLOCKSIZE_MAX` (128 KB), `ZSTDv06_FRAMEHEADERSIZE_MAX`
  - `WILDCOPY_OVERLENGTH` and `ZSTDv06_wildcopy` (intentional over-copy behavior)
  - `ZSTDv06_HEAPMODE` controls heap vs stack context for one-shot `ZSTDv06_decompress`.
- Main entry points implemented:
  - `ZSTDv06_decompress`, `ZSTDv06_decompressDCtx`, `ZSTDv06_decompress_usingDict`
  - `ZSTDv06_getFrameParams`, `ZSTDv06_decompressContinue`, `ZSTDv06_nextSrcSizeToDecompress`
  - `ZSTDv06_findFrameSizeInfoLegacy`
  - `ZBUFFv06_*` streaming API functions.

**Dependencies**
- Internal headers: `zstd_v06.h`, `../common/compiler.h`, `../common/error_private.h`.
- C runtime: `memcpy/memmove/memset`, `malloc/free`, integer/endian handling via local MEM helpers.
- Bundled entropy/bitstream logic (FSE/HUF/BIT) is embedded in this translation unit for legacy static-style inlining and compatibility.

**Integration role**
- Acts as the **legacy decoder backend** for `.zst` frames in v0.6 format.
- Public API surface is declared in `zstd_v06.h`; this file provides most of the implementation behind it.
- Used when modern library needs backward read support for old frames/dictionaries and streaming decode behavior.

**Risks / caveats**
- Partial format support: `bt_rle` block type in frame decode returns `ERROR(GENERIC)` (“not yet supported”).
- Performance/safety tradeoffs rely on careful bounds discipline (`wildcopy`, decode macros, bitstream assumptions).
- Heavy use of table-driven and bit-level decode paths; malformed input handling is robust but complex and easy to regress.
- 32-bit and 64-bit branches differ in reload cadence and overflow sensitivity.
- Dictionary path is strict; malformed entropy table payloads map to `dictionary_corrupted`.

**Study notes**
- Best call-flow to trace:
  - One-shot: `ZSTDv06_decompress` → `...decompressDCtx` → `...usingDict` → `ZSTDv06_decompressFrame`.
  - Streaming: `ZSTDv06_decompressBegin_usingDict` + repeated `ZSTDv06_decompressContinue`.
  - Buffered streaming: `ZBUFFv06_decompressContinue` orchestration over `ZSTDv06_decompressContinue`.
- For sequence decoding internals, focus on:
  - `ZSTDv06_decodeSeqHeaders`
  - `ZSTDv06_decodeSequence`
  - `ZSTDv06_execSequence`
- For dictionary behavior, follow:
  - `ZSTDv06_decompress_insertDictionary`
  - `ZSTDv06_loadEntropy`
  - `ZSTDv06_refDictContent`.

---

## `sources/base-system/zstd/lib/legacy/zstd_v06.h`

**Purpose**
- Public C API for **legacy zstd v0.6 decompression + streaming/buffered decode**.
- Defines ABI-facing types and function declarations used by callers linking legacy support.

**Important symbols / configuration**
- Export macro: `ZSTDLIBv06_API` controlled by `_WIN32` + `ZSTDv06_DLL_EXPORT`.
- Opaque contexts:
  - `ZSTDv06_DCtx` (core decompression context)
  - `ZBUFFv06_DCtx` (buffered streaming context)
- Frame metadata type: `ZSTDv06_frameParams` (`frameContentSize`, `windowLog`).
- Key APIs:
  - One-shot/context decode (`ZSTDv06_decompress`, `ZSTDv06_decompressDCtx`, `...usingDict`)
  - Streaming decode (`ZSTDv06_decompressBegin_usingDict`, `...nextSrcSizeToDecompress`, `...decompressContinue`)
  - Buffered decode (`ZBUFFv06_decompressInit*`, `ZBUFFv06_decompressContinue`)
  - Error helpers (`ZSTDv06_isError`, `ZBUFFv06_isError`, name getters)
  - Utility sizing (`ZBUFFv06_recommendedDInSize`, `...DOutSize`)
  - Legacy frame inspection (`ZSTDv06_findFrameSizeInfoLegacy`).
- Constant: `ZSTDv06_MAGICNUMBER` for v0.6 frame identification.

**Dependencies**
- Only requires `<stddef.h>` for `size_t`; implementation dependencies stay in `.c`.
- C++ compatible via `extern "C"` guards.

**Integration role**
- Stable interface boundary between app/runtime code and legacy decoder implementation in `zstd_v06.c`.
- Enables consumers to decode old v0.6 frames without exposing internal FSE/HUF machinery.

**Risks / caveats**
- API is decompression-focused; callers must respect strict contract on exact compressed sizes and buffer sizing.
- Mixing streaming APIs (`ZSTDv06_decompressContinue` vs `ZBUFFv06_decompressContinue`) requires correct stateful usage.
- Minor doc inconsistency: header end comment says `ZSTDv06_BUFFERED_H` while guard is `ZSTDv06_H` (harmless, but can confuse audits).

**Study notes**
- Treat this header as the “what,” and `zstd_v06.c` as the “how.”
- For practical integration, start with:
  - Simple path: `createDCtx` → `decompressDCtx` → `freeDCtx`
  - Stream path: `decompressBegin_usingDict` + `nextSrcSizeToDecompress` loop
  - Buffered path when input/output chunk sizes are irregular.

