# Research: sources/base-system/zstd/lib/legacy/zstd_v07.h

Source group: `group-009600-aa9087d2f740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/legacy/zstd_v07.c`

- **Purpose:** Monolithic legacy implementation of **Zstandard v0.7 decompression stack**. It inlines/embeds low-level memory helpers, bitstream reader, FSE/HUF entropy decoders, frame/block decoding, dictionary handling, and buffered streaming (`ZBUFFv07`) APIs.
- **Important symbols/configuration:**
  - API surface implementations: `ZSTDv07_decompress*`, `ZSTDv07_getFrameParams`, `ZSTDv07_findFrameSizeInfoLegacy`, `ZSTDv07_createDDict`, `ZBUFFv07_decompressContinue`, plus error helpers.
  - Core limits/constants: `ZSTDv07_BLOCKSIZE_ABSOLUTEMAX` (128 KiB), `ZSTDv07_WINDOWLOG_*`, `ZSTDv07_FRAMEHEADERSIZE_MAX`, `ZSTDv07_MAGIC_SKIPPABLE_START`, `ZSTDv07_DICT_MAGIC`.
  - Build-time mode: `ZSTDv07_HEAPMODE` controls stack-vs-heap context allocation in `ZSTDv07_decompress()`.
  - Internal decode state: `ZSTDv07_DCtx` (FSE/HUF tables, repeat offsets, dictionary/window pointers, stage machine state).
  - Streaming state machines:
    - `ZSTDv07_dStage` for blockwise/buffer-less decode (`ZSTDv07_decompressContinue`).
    - `ZBUFFv07_dStage` for buffered streaming API.
- **Dependencies:**
  - External headers: `../common/xxhash.h`, `../common/compiler.h`, `../common/error_private.h`, and this module’s public header `zstd_v07.h`.
  - C runtime: `memcpy/memmove/memset`, `malloc/free`, `qsort`.
  - Embedded legacy entropy logic (FSE/HUF + bitstream + MEM helpers) is compiled in this same TU.
- **Integration role:** Acts as the compatibility decoder for old v0.7 frames/dictionaries in `lib/legacy`; likely selected by higher-level version-dispatch when encountering older frame formats.
- **Risks / sharp edges:**
  - Uses many “unsafe/fast” decode paths (`*_Fast`, wildcopy overlap assumptions); correctness relies on strict invariants.
  - Pointer arithmetic and history-window rebasing (`base/vBase/dictEnd`) is subtle; easy source of regression in refactors.
  - `ZSTDv07_decompressContinue()` currently returns `ERROR(GENERIC)` for `bt_rle` in streaming block stage, while non-streaming path supports RLE blocks; this is a compatibility/behavioral caveat.
  - Legacy integer/size math branches on 32/64-bit (`MEM_32bits`), with careful but fragile overflow/corruption checks.
  - Monolithic file structure increases audit difficulty; changes can have broad side effects.
- **Study notes:**
  - Follow decode path in order: frame header parse → block header parse → literals decode (`ZSTDv07_decodeLiteralsBlock`) → sequence headers (`ZSTDv07_decodeSeqHeaders`) → sequence execution (`ZSTDv07_execSequence`).
  - Dictionary flow: `ZSTDv07_decompressBegin_usingDict` → `ZSTDv07_decompress_insertDictionary` → `ZSTDv07_loadEntropy`/content reference.
  - For streaming behavior, read both `ZSTDv07_decompressContinue` and `ZBUFFv07_decompressContinue` state transitions together.

## `sources/base-system/zstd/lib/legacy/zstd_v07.h`

- **Purpose:** Public C API declaration for **legacy zstd v0.7 decompression**, including one-shot decode, context-based decode, dictionary APIs, frame-parameter inspection, and buffered streaming API (`ZBUFFv07`).
- **Important symbols/configuration:**
  - Export macro: `ZSTDLIBv07_API` (Windows DLL export support).
  - Core APIs: `ZSTDv07_decompress`, `ZSTDv07_decompressDCtx`, `ZSTDv07_decompress_usingDict`, `ZSTDv07_decompress_usingDDict`, `ZSTDv07_getFrameParams`, `ZSTDv07_getDecompressedSize`, `ZSTDv07_findFrameSizeInfoLegacy`.
  - Opaque types: `ZSTDv07_DCtx`, `ZSTDv07_DDict`, `ZBUFFv07_DCtx`.
  - Frame metadata struct: `ZSTDv07_frameParams` (`frameContentSize`, `windowSize`, `dictID`, `checksumFlag`).
  - Streaming helpers: `ZBUFFv07_recommendedDInSize`, `ZBUFFv07_recommendedDOutSize`, error helpers.
  - Legacy magic constant: `ZSTDv07_MAGICNUMBER 0xFD2FB527`.
- **Dependencies:** Only requires `<stddef.h>` at interface level; implementation dependencies are hidden in `.c`.
- **Integration role:** Stable boundary that legacy dispatch/wrappers use to decode older archives/frames without exposing internals.
- **Risks / caveats:**
  - `ZSTDv07_getDecompressedSize()` returning `0` is ambiguous by design (unknown size vs parse issue).
  - API comments explicitly warn decompressed size metadata can be untrusted; callers must enforce own limits.
  - Legacy API naming/versioning can be confused with newer zstd APIs if both are linked.
- **Study notes:**
  - Treat this header as the contract; behavior details (especially edge cases and streaming states) are defined in `zstd_v07.c`.
  - For migration/replacement work, map each public function here to modern equivalents and verify behavioral parity on dictionary + streaming paths.

