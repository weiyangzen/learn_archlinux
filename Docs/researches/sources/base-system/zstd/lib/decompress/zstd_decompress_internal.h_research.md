# Research: sources/base-system/zstd/lib/decompress/zstd_decompress_internal.h

Source group: `group-009592-539603de21a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/decompress/zstd_decompress_block.c`

- **Purpose**
  - Implements compressed-block decode for Zstd: literals decode, sequence header/FSE table decode, sequence execution (literal+match copies), and block-level dispatch.
  - Contains both correctness paths (strict bounds/error checks) and multiple performance-specialized fast paths.

- **Important symbols / configuration**
  - Block/literals entry points: `ZSTD_getcBlockSize()`, `ZSTD_decodeLiteralsBlock()`, `ZSTD_decompressBlock_internal()`, `ZSTD_decompressBlock_deprecated()`, `ZSTD_decompressBlock()`.
  - Sequence table machinery: `ZSTD_buildFSETable()`, `ZSTD_buildSeqTable()`, `ZSTD_decodeSeqHeaders()`.
  - Core sequence execution: `ZSTD_decodeSequence()`, `ZSTD_execSequence()`, `ZSTD_execSequenceEnd()`, split-buffer variants.
  - Decoder variants:
    - Short/common path: `ZSTD_decompressSequences*`
    - Prefetch/long-distance path: `ZSTD_decompressSequencesLong*`
    - Optional compile-time forcing: `ZSTD_FORCE_DECOMPRESS_SEQUENCES_SHORT` / `..._LONG` (mutually exclusive).
  - CPU feature specialization:
    - `DYNAMIC_BMI2` dispatch via `ZSTD_DCtx_get_bmi2()`.
    - AArch64/GCC-specific decode micro-optimizations.
  - Heuristics:
    - `ddictIsCold`, long-offset share from `ZSTD_getOffsetInfo()`, and 32-bit long-offset handling (`ZSTD_lo_isLongOffset`).

- **Dependencies**
  - Bitstream/FSE/HUF internals: `bits.h`, `fse.h`, `huf.h`.
  - Shared constants/types/helpers: `zstd_internal.h`, `zstd_decompress_internal.h`.
  - Memory and copy primitives: `zstd_deps.h`, `mem.h`, compiler prefetch utilities.

- **Integration role**
  - Central “compressed block decode engine” used by the decompression context (`ZSTD_DCtx`), consuming tables and history state and updating repeat offsets/continuity for subsequent blocks.
  - Bridges frame/block parsing outcomes to actual byte regeneration in output buffers (including ext-dict/prefix window logic).

- **Risks / edge-sensitive areas**
  - Pointer arithmetic and overlap-heavy copy paths (`wildcopy`, split literal buffer, extDict boundary spanning) are correctness-critical.
  - Many branches depend on exact invariants (`WILDCOPY_OVERLENGTH`, `blockSizeMax`, table logs, `nbSeq` parsing); regressions here can cause OOB or corruption-detection false positives.
  - Architecture-conditional paths (32-bit long offsets, BMI2, aarch64 special handling) can drift behavior/perf if modified inconsistently.
  - Performance alignment asm blocks are fragile and intentionally tuned; refactors can hurt decode throughput significantly.

- **Study notes**
  - Read in this order: literals decode -> sequence header decode/FSE build -> `ZSTD_decodeSequence()` offset/repcode logic -> `ZSTD_execSequence*()` copy semantics -> top-level dispatch heuristics.
  - Track `dctx` mutable fields (`litPtr`, `litBufferLocation`, `entropy.rep`, table pointers) to understand cross-block state.
  - For auditing, focus first on split-literal transitions and extDict match-copy branches; they combine most boundary conditions.

---

## `sources/base-system/zstd/lib/decompress/zstd_decompress_block.h`

- **Purpose**
  - Internal header exposing compressed-block decode interfaces and sequence-table builder for decompression modules.

- **Important symbols / configuration**
  - `streaming_operation` enum (`not_streaming`, `is_streaming`) guides literal-buffer placement policy.
  - `ZSTD_decompressBlock_internal()` API with explicit streaming mode.
  - `ZSTD_buildFSETable()` contract: caller must provide valid params + aligned workspace of `ZSTD_BUILD_FSE_TABLE_WKSP_SIZE`.
  - `ZSTD_decompressBlock_deprecated()` internal alias to avoid deprecation warnings around public wrapper.

- **Dependencies**
  - Pulls `ZSTD_DCtx` and public types from `zstd.h`, block metadata from `zstd_internal.h`, and `ZSTD_seqSymbol` from `zstd_decompress_internal.h`.

- **Integration role**
  - Defines the internal ABI between block decompression implementation and other decompressor components.
  - Keeps public-vs-internal function exposure separated cleanly.

- **Risks**
  - Misuse of `ZSTD_buildFSETable()` (invalid counters/workspace) is undefined at this layer; safety relies on upstream validation.
  - Streaming flag misuse can produce incorrect literal buffer strategy in callers.

- **Study notes**
  - Treat this file as the contract; detailed behavior is in `zstd_decompress_block.c`.
  - Pair comments here with call sites to verify preconditions are actually enforced.

---

## `sources/base-system/zstd/lib/decompress/zstd_decompress_internal.h`

- **Purpose**
  - Defines shared decompression internals: sequence coding constants/tables, entropy-table storage, and full `ZSTD_DCtx` layout/state.

- **Important symbols / configuration**
  - Static decode bases/bits: `LL_base`, `OF_base`, `OF_bits`, `ML_base`.
  - Sequence symbol types: `ZSTD_seqSymbol_header`, `ZSTD_seqSymbol`, `SEQSYMBOL_TABLE_SIZE`.
  - Workspace sizing macros:
    - `ZSTD_BUILD_FSE_TABLE_WKSP_SIZE` (+ `_U32`)
    - `ZSTD_HUFFDTABLE_CAPACITY_LOG`
    - `ZSTD_LITBUFFEREXTRASIZE` bounded by decoder internal buffer config.
  - Entropy/state containers: `ZSTD_entropyDTables_t`, `ZSTD_DCtx_s`.
  - Context helpers: `ZSTD_DCtx_get_bmi2()`, and declarations for `ZSTD_loadDEntropy()`, `ZSTD_checkContinuity()`.

- **Dependencies**
  - Core types/constants from `mem.h` and `zstd_internal.h`; also relies on external definitions (HUF types, frame header, XXH state, etc.) included transitively.

- **Integration role**
  - Serves as the canonical internal state schema shared across decompression compilation units.
  - Encodes how block decoder, frame decoder, dictionary handling, streaming buffers, and fuzz/tracing hooks share mutable context.

- **Risks**
  - `ZSTD_DCtx_s` is large and tightly coupled; field changes can silently break ABI assumptions between internal modules.
  - Buffer-size macros and workspace reuse are performance/memory-sensitive; incorrect tuning can cause subtle overruns or perf regressions.
  - Conditional fields (`DYNAMIC_BMI2`, legacy/fuzz/tracing) increase configuration matrix complexity.

- **Study notes**
  - Map `ZSTD_DCtx_s` by subsystem: entropy tables, history window pointers, dictionary mode, streaming IO buffers, literal scratch space.
  - When debugging block decode issues, inspect `litBuffer*`, `entropy.rep`, `{prefixStart,virtualStart,dictEnd}`, and `ddictIsCold` first.

