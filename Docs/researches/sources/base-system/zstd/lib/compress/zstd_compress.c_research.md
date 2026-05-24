# Research: sources/base-system/zstd/lib/compress/zstd_compress.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/zstd/lib/compress/zstd_compress.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/zstd/lib/compress/zstd_compress.c/chunk-eec97dbdebc4-00001-of-00002_research.md` |
| 2 | 262144-368435 | `Docs/researches/chunks/sources/base-system/zstd/lib/compress/zstd_compress.c/chunk-eec97dbdebc4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eec97dbdebc4-00001-of-00002`

## CHUNK Notes — `sources/base-system/zstd/lib/compress/zstd_compress.c` (bytes 0–262144)

### Purpose
Core implementation of zstd compression context lifecycle and block/frame compression pipeline.  
This chunk covers:
- `CCtx`/`CDict` creation, reset, memory sizing, and dictionary loading.
- Compression parameter API (`set/get`, bounds, auto-resolution).
- Match-state/table allocation/reset and overflow/index correction.
- Sequence generation and entropy coding (HUF/FSE).
- Block compression modes (normal, split-block, target compressed block size, RLE/raw fallback).
- Frame I/O (header, blocks, epilogue), plus one-shot and streaming entry points.

### Important symbols / configuration
- Memory and context:
  - `ZSTD_CCtx`, `ZSTD_CDict`, `ZSTD_resetCCtx_internal()`, `ZSTD_reset_matchState()`.
  - Workspace-driven allocation via `ZSTD_cwksp_*`.
- Parameter resolution:
  - `ZSTD_resolveRowMatchFinderMode()`, `ZSTD_resolveBlockSplitterMode()`, `ZSTD_resolveEnableLdm()`, `ZSTD_resolveMaxBlockSize()`.
  - `ZSTD_CCtxParams_setParameter()` and `ZSTD_cParam_getBounds()`.
- Strategy and parser selection:
  - `ZSTD_selectBlockCompressor()` dispatches by strategy + dict mode + row matcher.
- Dictionary paths:
  - `ZSTD_resetCCtx_usingCDict()` decides attach vs copy via `ZSTD_shouldAttachDict()`.
  - Full dict parsing via `ZSTD_loadZstdDictionary()` / `ZSTD_loadCEntropy()`.
- Block/frame encoding:
  - `ZSTD_buildSeqStore()`, `ZSTD_entropyCompressSeqStore_internal()`,
    `ZSTD_compressBlock_internal()`, `ZSTD_compress_frameChunk()`,
    `ZSTD_writeFrameHeader()`, `ZSTD_writeEpilogue()`.
- Compile-time switches that materially change behavior:
  - `ZSTD_MULTITHREAD`, `ZSTD_LINUX_KERNEL`, `ZSTD_COMPRESS_HEAPMODE`,
    `ZSTD_EXCLUDE_*_BLOCK_COMPRESSOR`, `ZSTD_HASHLOG3_MAX`.

### Key dependencies
- Entropy + histogram: `huf.h`, `fse.h`, `hist.h`.
- Matchfinders/strategies: `zstd_fast.h`, `zstd_double_fast.h`, `zstd_lazy.h`, `zstd_opt.h`, `zstd_ldm.h`.
- Superblock and split logic: `zstd_compress_superblock.h`, `zstd_preSplit.h`.
- Core utilities: `mem.h`, `bits.h`, allocation/error helpers from `../common/*`.

### Integration role
- Serves as compression orchestrator between:
  - Public API (`ZSTD_compress*`, `ZSTD_CCtx_*`, `ZSTD_CStream_*`),
  - Strategy-specific matchfinders,
  - Entropy builders/encoders,
  - Dictionary state management,
  - Streaming/frame layer.
- Critical bridge where user-facing params become finalized internal state (`requestedParams` → `appliedParams`) and where workspace sizing determines runtime behavior/perf.

### Risks / sharp edges
- High coupling: many feature flags and strategy branches; easy to regress one mode while changing another.
- Stateful correctness hazards:
  - Repcode history maintenance across compressed/raw/RLE/split partitions.
  - Dictionary attach/copy/reset semantics and index-space translation.
  - Table dirtiness/cleanliness lifecycle (`mark_tables_dirty/clean`).
- Compatibility guards:
  - Explicit workarounds for older decoders (e.g., <=1.3.4 FSE count-size edge case, <=1.4.3 first-block RLE behavior).
- Memory sizing complexity:
  - Different estimates for CCtx/CStream/static/dynamic and row/LDM/ext-seq cases; mismatch risks OOM or waste.
- External sequence producer path:
  - Strict validation/fallback logic; unsupported combinations (notably with LDM).

### Study notes
- Follow control flow in this order for comprehension:
  1. Param setting/bounds (`ZSTD_CCtxParams_setParameter`).
  2. Context reset/init (`ZSTD_resetCCtx_internal`).
  3. Sequence production (`ZSTD_buildSeqStore`).
  4. Entropy build + encode (`ZSTD_buildSequencesStatistics`, `ZSTD_entropyCompressSeqStore_internal`).
  5. Block wrapper/fallback (`ZSTD_compressBlock_*`).
  6. Frame loop (`ZSTD_compress_frameChunk`) and epilogue.
- For dictionary behavior, compare attach vs copy paths side-by-side:
  - `ZSTD_resetCCtx_byAttachingCDict()` vs `...byCopyingCDict()`.
- Chunk ends mid-streaming init area (`ZSTD_initCStream_internal` not fully visible), so streaming init/finalization details are incomplete in this partial view.

### Chunk 2: `chunk-eec97dbdebc4-00002-of-00002`

## `sources/base-system/zstd/lib/compress/zstd_compress.c` (chunk `00002/00002`)

### Purpose
This chunk covers the streaming compression execution path and the “external sequences” path:
- Initializes and resets stream state (`ZSTD_initCStream*`, `ZSTD_CCtx_init_compressStream2`).
- Runs block/frame progress for `ZSTD_compressStream2` (single-thread + MT delegation).
- Validates stable buffer contracts and sequence correctness.
- Converts external `ZSTD_Sequence` input into internal seqstore and emits compressed blocks.
- Provides architecture-specific vectorized sequence conversion helpers.
- Defines compression-level parameter selection (`ZSTD_getCParams*`, `ZSTD_getParams*`) and sequence-producer registration.

### Important symbols and configuration
- Stream init/reset:
  - `ZSTD_initCStream_internal`, `ZSTD_initCStream_usingCDict*`, `ZSTD_initCStream_advanced`, `ZSTD_initCStream_srcSize`, `ZSTD_initCStream`.
  - Key invariant: dict and cdict are mutually exclusive.
- Streaming engine:
  - `ZSTD_compressStream_generic`, `ZSTD_compressStream2`, `ZSTD_flushStream`, `ZSTD_endStream`.
  - State machine: `zcss_init -> zcss_load -> zcss_flush`.
  - Buffer modes: `ZSTD_bm_buffered` vs `ZSTD_bm_stable` (with stability checks).
- MT switch:
  - `#ifdef ZSTD_MULTITHREAD` paths use `ZSTDMT_*` and `nbWorkers`.
- External sequence handling:
  - `ZSTD_validateSequence`, `ZSTD_finalizeOffBase`.
  - `ZSTD_transferSequences_wBlockDelim` / `_noDelim`, `ZSTD_selectSequenceCopier`, `determine_blockSize`.
  - `ZSTD_compressSequences*`, `ZSTD_compressSequencesAndLiterals*`.
- SIMD conversion variants (`convertSequences_noRepcodes`):
  - AVX2, RVV, SVE2, NEON, and scalar fallback.
- Block summarization:
  - `ZSTD_get1BlockSummary` (also arch-specialized).
- Parameter tables:
  - `ZSTD_getCParams_internal`, `ZSTD_getParams_internal`, dedicated-dict-search helpers.
- Extensibility:
  - `ZSTD_registerSequenceProducer`, `ZSTD_CCtxParams_registerSequenceProducer`.

### Dependencies
- Internal compressor core: `ZSTD_compressBegin_internal`, `ZSTD_compressContinue_public`, `ZSTD_compressEnd_public`.
- Entropy/block emit: `ZSTD_entropyCompressSeqStore*`, `ZSTD_noCompressBlock`, `ZSTD_rleCompressBlock`, `MEM_writeLE24/32`.
- Dict/local dict plumbing: `ZSTD_initLocalDict`, `ZSTD_CCtx_loadDictionary`, `ZSTD_CCtx_refCDict`.
- MT backend (`ZSTDMT_*`) when enabled.
- Checksum: `XXH64_*`.
- Platform intrinsics:
  - x86 AVX2 (`immintrin.h`),
  - RISC-V RVV (`riscv_vector.h`),
  - ARM SVE2 / NEON intrinsics.

### Integration role
This chunk is the bridge between high-level APIs and block-level compression internals:
- Public APIs (`ZSTD_compress2`, `ZSTD_compressStream2`, `ZSTD_compressSequences*`) are normalized into common CCtx init + block loop behavior.
- It enforces API contracts (buffer stability, delimiter format, size consistency) before feeding seqstore/entropy code.
- It centralizes runtime feature routing:
  - ST vs MT,
  - buffered vs stable buffers,
  - explicit vs implicit block delimiters,
  - scalar vs SIMD sequence transforms.

### Risks and edge cases
- Stable buffer mode is strict; mismatched `src/pos` or output remaining size triggers `stabilityCondition_notRespected`.
- External sequence mode is sensitive to delimiter correctness, block-size consistency, and minMatch/offset bounds.
- `ZSTD_compressSequencesAndLiterals` cannot emit uncompressed fallback blocks; may fail with `cannotProduce_uncompressedBlock`.
- Multiple “transition behaviors” still present (e.g., `pss==0` interpreted as unknown in some APIs), future semantic changes are noted in comments.
- SIMD paths rely on exact struct layout (`ZSTD_STATIC_ASSERT`); ABI/layout changes would break these optimizations.
- MT path has unsupported parameter combinations (e.g., external sequence producer with `nbWorkers >= 1`).

### Study notes
- Read this chunk as three layers:
  1. Stream lifecycle and state machine.
  2. External sequence ingest + block formation.
  3. Arch-specific acceleration + parameter policy.
- For understanding behavior differences, trace by mode flags:
  - `inBufferMode`, `outBufferMode`, `nbWorkers`, `blockDelimiters`, `validateSequences`, `searchForExternalRepcodes`.
- Useful mental model: `ZSTD_compressStream2` is the canonical entry; many APIs are wrappers that preconfigure context and then delegate here.
