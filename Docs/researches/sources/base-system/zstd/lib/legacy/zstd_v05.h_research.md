# Research: sources/base-system/zstd/lib/legacy/zstd_v05.h

Source group: `group-009598-b0fd9b9e435d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/legacy/zstd_v05.c`

- **Purpose**
  - Implements a full **legacy zstd v0.5 decompression stack** in one translation unit, including bitstream/FSE/HUF decode logic, frame+block parsing, dictionary loading, and buffered streaming (`ZBUFFv05_*`).
  - This is effectively an embedded legacy decoder compatibility layer, not just a thin wrapper.

- **Important symbols / configuration**
  - Core constants/macros: `BLOCKSIZE` (`128 KB`), `ZSTDv05_frameHeaderSize_min/max`, `ZSTDv05_blockHeaderSize`, `ZSTDv05_DICT_MAGIC`, `ZSTDv05_WINDOWLOG_ABSOLUTEMIN`.
  - Feature toggles: `ZSTDv05_HEAPMODE` controls whether one-shot `ZSTDv05_decompress()` allocates `ZSTDv05_DCtx` on heap vs stack path.
  - Main state objects:
    - `ZSTDv05_DCtx`: entropy tables (`FSEv05_*`, `HUFv05_*`), history pointers (`base`, `vBase`, `dictEnd`, `previousDstEnd`), staging state, literal buffer.
    - `ZBUFFv05_DCtx`: buffered streaming wrapper around `ZSTDv05_DCtx` with in/out ring-ish buffers and stage machine.
  - Decoder stages:
    - Frame streaming: `ZSTDv05ds_*` (`getFrameHeaderSize`, `decodeFrameHeader`, `decodeBlockHeader`, `decompressBlock`).
    - Buffered streaming: `ZBUFFv05ds_*` (`readHeader`, `loadHeader`, `decodeHeader`, `read`, `load`, `flush`).
  - Key decode pipeline:
    - `ZSTDv05_decodeLiteralsBlock()` -> `ZSTDv05_decodeSeqHeaders()` -> `ZSTDv05_decodeSequence()` -> `ZSTDv05_execSequence()`.

- **Dependencies**
  - Public include: `zstd_v05.h`.
  - Error layer: `../common/error_private.h` (`ERROR(...)`, `ERR_isError`, `ERR_getErrorName`).
  - Standard C libs: `stdlib.h`, `string.h`, `stdio.h`.
  - Internally embeds old `mem.h`, `BITv05`, `FSEv05`, `HUFv05` code paths instead of using newer shared modules.

- **Integration role**
  - Provides exported legacy entry points used by callers needing v0.5 frame compatibility:
    - One-shot: `ZSTDv05_decompress`, `ZSTDv05_decompressDCtx`, `ZSTDv05_decompress_usingDict`.
    - Streaming pull model: `ZSTDv05_nextSrcSizeToDecompress` + `ZSTDv05_decompressContinue`.
    - Buffered push model: `ZBUFFv05_decompressContinue`.
    - Utility: `ZSTDv05_findFrameSizeInfoLegacy`.
  - Dictionary integration supports:
    - “Pure content mode” dictionary (no magic).
    - Entropy-prefixed dictionary (`ZSTDv05_DICT_MAGIC`) via `ZSTDv05_loadEntropy()`.

- **Risks / edge cases**
  - Strict input sizing contracts: many paths require exact sizes (`srcSize == expected`); misuse causes hard errors.
  - Not fully feature-complete vs modern formats: block type `bt_rle` at frame block level returns `ERROR(GENERIC)` (“not yet supported”).
  - Heavy pointer arithmetic and wild-copy behavior (`ZSTDv05_wildcopy`) can be fragile; safety relies on many pre-checks.
  - 32-bit constraints: explicit rejection for large `windowLog` on 32-bit.
  - Corruption handling is defensive but complex; subtle malformed-input cases likely concentrated around sequence dumps and offset/length extensions.
  - Performance/maintenance tradeoff: this is legacy code with duplicated entropy implementations and many static-inline/legacy compiler branches.

- **Study notes**
  - Read in this order for fastest comprehension:
    - Frame/block skeleton: `ZSTDv05_decompress_continueDCtx()` and `ZSTDv05_getcBlockSize()`.
    - Literal+sequence block internals: `ZSTDv05_decodeLiteralsBlock()` then `ZSTDv05_decompressSequences()`.
    - Match copy semantics/history continuity: `ZSTDv05_execSequence()` and `ZSTDv05_checkContinuity()`.
    - Dictionary bootstrap: `ZSTDv05_decompress_insertDictionary()` and `ZSTDv05_loadEntropy()`.
    - Buffered wrapper: `ZBUFFv05_decompressContinue()` stage machine.

## `sources/base-system/zstd/lib/legacy/zstd_v05.h`

- **Purpose**
  - Declares the **public legacy v0.5 decompression API surface** for callers and compatibility code.

- **Important symbols / configuration**
  - Primary one-shot API: `ZSTDv05_decompress(dst, dstCapacity, src, compressedSize)`.
  - Context APIs: `ZSTDv05_DCtx`, `ZSTDv05_createDCtx`, `ZSTDv05_decompressDCtx`, `ZSTDv05_decompress_usingDict`.
  - Streaming low-level APIs: `ZSTDv05_decompressBegin_usingDict`, `ZSTDv05_nextSrcSizeToDecompress`, `ZSTDv05_decompressContinue`, `ZSTDv05_copyDCtx`.
  - Buffered streaming APIs: `ZBUFFv05_*` context + init + continue + recommended buffer sizes.
  - Frame metadata utility: `ZSTDv05_findFrameSizeInfoLegacy`.
  - Constants/types:
    - `ZSTDv05_MAGICNUMBER 0xFD2FB525`.
    - `ZSTDv05_parameters` (only `windowLog` explicitly called out as useful for decompression planning).
    - `ZSTDv05_strategy` enum kept for compatibility in shared parameter struct.

- **Dependencies**
  - Includes `../common/mem.h` for integer typedefs (`U32`, `U64`) used in API structs.
  - Requires C/C++ interoperability guards and `stddef.h` for `size_t`.

- **Integration role**
  - Serves as the contract boundary between modern code and legacy decoder implementation in `zstd_v05.c`.
  - Exposes both strict pull-style and buffered push-style streaming interfaces, enabling incremental decode integration in different I/O architectures.

- **Risks / edge cases**
  - API contracts are strict and easy to misuse:
    - `compressedSize` must be exact in one-shot path.
    - `decompressContinue` expects exact `srcSize == nextSrcSizeToDecompress()`.
  - Header comment has a minor typo reference (`ZSTDv01_isError()` in one comment block), signaling documentation drift in legacy headers.
  - Legacy API is decompression-focused; callers expecting modern feature parity may hit unsupported cases from implementation.

- **Study notes**
  - Treat this header as the canonical behavioral contract; pair each declaration with its implementation in `zstd_v05.c`.
  - For integration tests, prioritize:
    - exact-size one-shot decode,
    - dictionary vs no-dictionary decode,
    - streaming exact-chunk decode with `nextSrcSizeToDecompress`,
    - buffered decode with arbitrary small input/output chunking.

