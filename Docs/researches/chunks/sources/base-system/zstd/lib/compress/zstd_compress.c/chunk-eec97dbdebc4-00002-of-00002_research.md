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
