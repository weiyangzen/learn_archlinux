# Research: sources/base-system/zstd/lib/compress/zstd_double_fast.h

Source group: `group-009589-8bd4830f6439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/compress/zstd_cwksp.h`
- **Purpose**: Defines `ZSTD_cwksp`, a workspace arena allocator used by zstd compression contexts/dictionaries to pack all internal allocations into one contiguous buffer with reuse-friendly lifecycle rules.
- **Important symbols/configuration**: `ZSTD_cwksp` struct boundaries (`objectEnd`, `tableEnd`, `tableValidEnd`, `allocStart`, `initOnceStart`), allocation phases (`ZSTD_cwksp_alloc_*`), static-vs-dynamic mode (`ZSTD_cwksp_static_alloc_e`), alignment (`ZSTD_CWKSP_ALIGNMENT_BYTES=64`), optional ASAN redzones (`ZSTD_CWKSP_ASAN_REDZONE_SIZE`), table cleanliness tracking (`mark_tables_dirty/clean`, `clean_tables`).
- **Dependencies**: `allocations.h` custom alloc/free, `zstd_internal.h` macros/errors/mem helpers, portability/compiler helpers, sanitizer APIs (`__asan_*`, `__msan_*`) behind feature macros.
- **Integration role**: Foundational memory manager for compressor internals (tables, buffers, fixed objects) that higher-level compressors and context init/reuse rely on for low-allocation operation and deterministic layout.
- **Risks**: Phase/order violations can silently fail allocations (`allocFailed`), sanitizer behavior differs for static workspaces, “init once” memory can retain old data if callers misuse read-before-write assumptions.
- **Study notes**: Trace `ZSTD_cwksp_init()` → phase transitions → `reserve_object/table/aligned/buffer`; watch invariants in `ZSTD_cwksp_assert_internal_consistency()` to understand layout guarantees.

## `sources/base-system/zstd/lib/compress/zstd_double_fast.c`
- **Purpose**: Implements double-fast block compression strategy (dual hash tables: long+small) for no-dict, dictMatchState, and extDict modes.
- **Important symbols/configuration**: `ZSTD_fillDoubleHashTable*()`, `ZSTD_compressBlock_doubleFast_*_generic()`, mls-specialized wrappers via `ZSTD_GEN_DFAST_FN`, `kSearchStrength` stepping, repcode handling (`offset_1/offset_2`), tagged dictionary hash access (`ZSTD_SHORT_CACHE_TAG_BITS`, `ZSTD_comparePackedTags`).
- **Dependencies**: `zstd_compress_internal.h` for hashing/counting/sequence store/window helpers; `zstd_double_fast.h` declarations.
- **Integration role**: Selected by strategy `ZSTD_dfast`; provides high-speed match finding with better candidate coverage than single-hash fast mode, including dictionary-aware paths.
- **Risks**: Heavy pointer/index arithmetic and branch-avoidance tricks are performance-sensitive; rep offset invalidation/restore logic is subtle; correctness depends on strict window/dict boundary checks.
- **Study notes**: Compare three generic cores (`noDict`, `dictMatchState`, `extDict`) side-by-side to see how dictionary addressing and segment counting (`ZSTD_count_2segments`) are layered onto same parse loop.

## `sources/base-system/zstd/lib/compress/zstd_double_fast.h`
- **Purpose**: Public internal interface for double-fast compressor and table fill entrypoints.
- **Important symbols/configuration**: APIs `ZSTD_fillDoubleHashTable`, `ZSTD_compressBlock_doubleFast*`; macro aliases `ZSTD_COMPRESSBLOCK_DOUBLEFAST*`; compile-time exclusion via `ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR`.
- **Dependencies**: `mem.h` (`U32`), `zstd_compress_internal.h` types.
- **Integration role**: Glue header used by strategy selection and LDM table refill paths.
- **Risks**: Feature-macro mismatch can null out function pointers (`NULL` macros) if strategy wiring isn’t guarded.
- **Study notes**: Check callers expecting `ZSTD_COMPRESSBLOCK_*` macros to see how exclusion flags propagate.

## `sources/base-system/zstd/lib/compress/zstd_fast.c`
- **Purpose**: Implements fast parser family (single hash) for no-dict, dictMatchState, and extDict, including hashtable filling and pipelined search loops.
- **Important symbols/configuration**: `ZSTD_fillHashTable*()`, `ZSTD_compressBlock_fast_*_generic()`, cmov-vs-branch match checks (`ZSTD_match4Found_cmov/branch`), step tuning (`targetLength`, `kSearchStrength`), mls/cmov specialization macros `ZSTD_GEN_FAST_FN`.
- **Dependencies**: `zstd_compress_internal.h` primitives (`ZSTD_hashPtr`, `ZSTD_count`, `ZSTD_storeSeq`, window helpers), `zstd_fast.h`.
- **Integration role**: Core low-latency compressor for `ZSTD_fast` strategy and also used by LDM to refill short-range tables before sub-block compression.
- **Risks**: Pipeline logic is tuned for branch prediction and can regress sharply with “harmless” refactors; offset invalidation restoration is delicate; extDict address translation must stay consistent with window limits.
- **Study notes**: Start at `ZSTD_compressBlock_fast()` dispatch, then inspect no-dict generic loop comments explaining pipeline stages (R/H/T/M), then compare dict/extDict variants.

## `sources/base-system/zstd/lib/compress/zstd_fast.h`
- **Purpose**: Declarations for fast-mode table fill and block compressors.
- **Important symbols/configuration**: `ZSTD_fillHashTable`, `ZSTD_compressBlock_fast`, `_dictMatchState`, `_extDict`.
- **Dependencies**: `mem.h`, `zstd_compress_internal.h`.
- **Integration role**: Shared interface consumed by strategy dispatch and by LDM integration (`zstd_ldm.c`).
- **Risks**: Minimal in header; main risk is signature drift vs implementations.
- **Study notes**: Use as entry map before diving into `zstd_fast.c`.

## `sources/base-system/zstd/lib/compress/zstd_lazy.c`
- **Purpose**: Implements greedy/lazy/lazy2/btlazy2 parsers with multiple match finders (hash-chain, binary-tree, row-based SIMD) across dict modes (`noDict`, `extDict`, `dictMatchState`, `dedicatedDictSearch`).
- **Important symbols/configuration**:  
  `ZSTD_updateDUBT`, `ZSTD_insertDUBT1`, `ZSTD_DUBT_findBestMatch`, `ZSTD_HcFindBestMatch`, `ZSTD_RowFindBestMatch`, `ZSTD_searchMax` switch-dispatch matrix, lazy depth (`depth` 0/1/2), lazy skipping (`kLazySkippingStep`), row-hash params (`rowLog`, tag bits), DDS loader/search (`ZSTD_dedicatedDictSearch_lazy_loadDictionary`, `_lazy_search`).
- **Dependencies**: `zstd_compress_internal.h`, `zstd_lazy.h`, `bits.h`; architecture-specific SIMD paths (SSE2, NEON, RVV), prefetch helpers.
- **Integration role**: Main parser engine for mid/high compression strategies; unifies algorithm variants through templated dispatch and dict-mode abstraction.
- **Risks**: Very high complexity and macro-generated specialization matrix; correctness/perf depend on index bounds, dict translation, and architecture-specific mask logic; UB-sensitive pointer arithmetic intentionally optimized.
- **Study notes**: Read in layers: 1) match-finder primitives (BT/HC/row), 2) `ZSTD_searchMax()` dispatch, 3) `ZSTD_compressBlock_lazy_generic()` parse policy, 4) exported wrappers mapping strategy/dict mode/search method.

## `sources/base-system/zstd/lib/compress/zstd_lazy.h`
- **Purpose**: Exposes lazy-family compressor APIs and related helpers/constants.
- **Important symbols/configuration**: `ZSTD_LAZY_DDSS_BUCKET_LOG`, `ZSTD_ROW_HASH_TAG_BITS`, all greedy/lazy/lazy2/btlazy2 function declarations for normal/dict/extDict/row variants, macro aliases `ZSTD_COMPRESSBLOCK_*`, optional `NULL` mappings under exclusion macros.
- **Dependencies**: `zstd_compress_internal.h`.
- **Integration role**: Central header for parser strategy wiring and feature gating.
- **Risks**: Build-time exclusion combinations can change available function pointers; callers must tolerate `NULL` macros.
- **Study notes**: Cross-reference macro aliases with strategy selection code to understand runtime parser selection.

## `sources/base-system/zstd/lib/compress/zstd_ldm.c`
- **Purpose**: Implements Long Distance Matching (LDM): rolling-gear split detection, long-range sequence generation/storage, and integration of LDM sequences with normal block compressors.
- **Important symbols/configuration**:  
  LDM constants (`LDM_BUCKET_SIZE_LOG`, `LDM_MIN_MATCH_LENGTH`, `LDM_HASH_RLOG`), gear hash state/functions (`ZSTD_ldm_gear_*`), parameter tuning (`ZSTD_ldm_adjustParameters`), table sizing (`ZSTD_ldm_getTableSize`), sequence generation (`ZSTD_ldm_generateSequences[_internal]`), sequence consumption/splitting (`maybeSplitSequence`, `ZSTD_ldm_skipSequences`), block integration (`ZSTD_ldm_blockCompress`), fast-table refill bridge (`ZSTD_ldm_fillFastTables` calling fast/dfast fillers).
- **Dependencies**: `zstd_ldm.h`, `debug.h`, `xxhash.h`, `zstd_fast.h`, `zstd_double_fast.h`, `zstd_ldm_geartab.h`.
- **Integration role**: Optional preprocessing and hybrid parsing path that injects long matches into block compression, especially useful for large-distance redundancy.
- **Risks**: Complex state across windows/chunks/overflow correction; sequence split and skip paths must preserve consistency; raw sequence capacity exhaustion returns errors and must be handled.
- **Study notes**: Follow lifecycle: adjust params → allocate tables/seq space → generate raw LDM sequences per chunk → consume via `ZSTD_ldm_blockCompress()` with selected block compressor.

## `sources/base-system/zstd/lib/compress/zstd_ldm.h`
- **Purpose**: Interface for LDM parameter handling, sequence generation, skipping, and block compression integration.
- **Important symbols/configuration**: `ZSTD_LDM_DEFAULT_WINDOW_LOG`, APIs `ZSTD_ldm_generateSequences`, `ZSTD_ldm_blockCompress`, `ZSTD_ldm_skipSequences`, `ZSTD_ldm_skipRawSeqStoreBytes`, table/sequence estimators, parameter adjuster.
- **Dependencies**: `zstd_compress_internal.h`, public `zstd.h`.
- **Integration role**: Contract between CCtx pipeline and LDM implementation.
- **Risks**: Misuse of skip APIs is explicitly warned (`skipRawSeqStoreBytes` not to be mixed with `skipSequences`).
- **Study notes**: Comments here are operationally important (preconditions around `ZSTD_window_update()` and block size behavior).

## `sources/base-system/zstd/lib/compress/zstd_ldm_geartab.h`
- **Purpose**: Provides static 256-entry gear hash lookup table used by LDM rolling hash splitter.
- **Important symbols/configuration**: `ZSTD_ldm_gearTab[256]` (`U64`), `UNUSED_ATTR`.
- **Dependencies**: compiler/mem common headers.
- **Integration role**: Core data for `ZSTD_ldm_gear_feed/reset`; directly affects split-point distribution and LDM behavior.
- **Risks**: Table is performance-critical constant data; accidental mutation/regeneration would alter chunk boundary statistics.
- **Study notes**: Treat as fixed tuned constants; analysis focus should be in gear update logic rather than table contents.

