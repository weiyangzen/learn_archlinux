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
