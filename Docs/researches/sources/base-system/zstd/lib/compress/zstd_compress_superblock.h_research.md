# Research: sources/base-system/zstd/lib/compress/zstd_compress_superblock.h

Source group: `group-009588-2ea8cea94573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/lib/compress/clevels.h`
- **Purpose**: Defines static preset `ZSTD_compressionParameters` for compression levels `1..22` (plus a base entry for negative levels), split by source-size tiers.
- **Important symbols/config**:
  - `ZSTD_MAX_CLEVEL 22`
  - `ZSTD_defaultCParameters[4][ZSTD_MAX_CLEVEL+1]` with tiers: `>256KB`, `<=256KB`, `<=128KB`, `<=16KB`.
  - Per-level tuple fields are `W, C, H, S, L, TL, strategy` (windowLog, chainLog, hashLog, searchLog, minMatch, targetLength, strategy).
- **Dependencies**: `../zstd.h` with `ZSTD_STATIC_LINKING_ONLY` for internal parameter struct access.
- **Integration role**: Central lookup table used by level-to-parameter selection logic elsewhere in compressor setup.
- **Risks**: Any edit here shifts global speed/ratio/memory behavior; values are hand-tuned and size-tier-sensitive.
- **Study notes**: Observe strategy progression (`fast` → `dfast` → `lazy`/`bt*`) and how higher levels raise logs/targetLength aggressively.

---

### FILE: `sources/base-system/zstd/lib/compress/fse_compress.c`
- **Purpose**: Core FSE encoding implementation: builds compression tables, normalizes counts, writes normalized-count headers, and encodes data with FSE states.
- **Important symbols/config**:
  - Template requirements: `FSE_FUNCTION_EXTENSION`, `FSE_FUNCTION_TYPE`.
  - `FSE_buildCTable_wksp()`, `FSE_normalizeCount()`, `FSE_writeNCount()`, `FSE_compress_usingCTable()`.
  - Table-log selection: `FSE_optimalTableLog_internal()` and `FSE_minTableLog()`.
  - Fallback normalizer: `FSE_normalizeM2()` for difficult distributions.
- **Dependencies**: `hist.h`, `bitstream.h`, `fse.h`, `error_private.h`, `bits.h`, `zstd_deps.h`.
- **Integration role**: Provides entropy backend used by sequence coding and Huffman-weight header compression.
- **Risks**:
  - Strict workspace sizing/alignment checks; misuse returns errors.
  - Distribution correctness assumptions (`remaining == 1`, no overflow) are critical.
  - Fast/unsafe write path depends on prior bound checks.
- **Study notes**: The “spread symbols” fast path (no low-prob symbols) is key for performance; inspect how `deltaNbBits` / `deltaFindState` are derived for symbol transforms.

---

### FILE: `sources/base-system/zstd/lib/compress/hist.c`
- **Purpose**: Histogram counting engine with scalar, parallel, and ARM SVE2-optimized paths.
- **Important symbols/config**:
  - Threshold: `HIST_FAST_THRESHOLD` (`500` on SVE2, else `1500`).
  - APIs: `HIST_count_simple`, `HIST_count_parallel_wksp`, `HIST_countFast_wksp`, `HIST_count_wksp`.
  - SVE2-specific vectorized counters: `HIST_count_sve2`, `HIST_count_6_sve2`.
- **Dependencies**: `mem.h`, `debug.h`, `error_private.h`, `hist.h`.
- **Integration role**: Upstream stats provider for FSE/HUF table building and compressibility heuristics.
- **Risks**:
  - Alignment/workspace requirements on non-SVE2 path.
  - `trustInput` variants are unsafe for out-of-range symbols.
  - Architecture-dependent behavior can alter performance characteristics materially.
- **Study notes**: Parallel 4-table stripe counting is designed for OoO CPUs; SVE2 path bypasses workspace and has custom tail handling.

---

### FILE: `sources/base-system/zstd/lib/compress/hist.h`
- **Purpose**: Public/internal interface for histogram routines and workspace contracts.
- **Important symbols/config**:
  - `HIST_WKSP_SIZE_U32` is `0` on `__ARM_FEATURE_SVE2`, else `1024`.
  - Declares safe and unsafe variants: `HIST_count`, `HIST_count_wksp`, `HIST_countFast`, `HIST_count_simple`, `HIST_add`.
- **Dependencies**: `zstd_deps.h` for `size_t`.
- **Integration role**: Contract layer consumed across compression modules.
- **Risks**: Misusing unsafe APIs (`HIST_countFast`, `HIST_count_simple`) with too-small `maxSymbolValue` can crash.
- **Study notes**: Header comments clearly encode preconditions; these are enforced variably (assert/error vs UB) depending on function.

---

### FILE: `sources/base-system/zstd/lib/compress/huf_compress.c`
- **Purpose**: Full Huffman compression pipeline: table construction, table serialization, and 1X/4X stream encoders.
- **Important symbols/config**:
  - Workspace alignment helper: `HUF_alignUpWorkspace()`.
  - Table/header routines: `HUF_writeCTable_wksp`, `HUF_readCTable`, `HUF_buildCTable_wksp`.
  - Tree shaping: `HUF_setMaxHeight()` enforces depth bound.
  - Sorting pipeline: bucketed `HUF_sort()` + per-bucket quick/insertion sort.
  - Bitstream engine: custom `HUF_CStream_t` with dual containers and fast/slow flush modes.
  - Dynamic BMI2 dispatch (`DYNAMIC_BMI2`) for optimized encode path.
- **Dependencies**: `hist.h`, `fse.h` (for weight compression), `huf.h`, `bitstream`/bits/common utils.
- **Integration role**: Literal entropy compressor; also reused for table reuse heuristics and block-level decisions.
- **Risks**:
  - Heavy dependence on exact bitstream invariants and bounds assumptions (`kFast` paths).
  - Many heuristics/fallbacks can return uncompressed output on tight space.
  - Depth correction logic is subtle; easy source of regressions if modified.
- **Study notes**: Distinguish three layers: (1) build canonical table, (2) serialize/deserialize table, (3) encode payload with table.

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_internal.h`
- **Purpose**: Core internal compression header defining structures, inline helpers, and internal APIs for `lib/compress`.
- **Important symbols/config**:
  - Major state types: `ZSTD_CCtx`, `ZSTD_MatchState_t`, `SeqStore_t`, entropy table bundles, block/window/ldm state.
  - Sequence encoding helpers: `ZSTD_storeSeq`, `ZSTD_storeSeqOnly`, repcode conversion/update macros.
  - Match/window primitives: `ZSTD_count`, `ZSTD_count_2segments`, window update/enforce/overflow-correction.
  - Hash family and rolling hash helpers.
  - Internal policy knobs: dictionary modes, buffering policy, block splitting, LDM params, row match finder fields.
- **Dependencies**: broad (`zstd_internal.h`, `zstd_cwksp.h`, `zstd_preSplit.h`, optional `zstdmt_compress.h`, bits/common).
- **Integration role**: Backbone contract shared by most compression source files.
- **Risks**:
  - Index/window overflow and dictionary validity rules are correctness-critical.
  - Many inline assumptions (alignment, bounds, power-of-two constraints) can fail catastrophically if violated.
  - Structural edits ripple widely across compressor.
- **Study notes**: Best read in domains: (1) sequence representation, (2) entropy state, (3) window/index lifecycle, (4) parameter plumbing.

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_literals.c`
- **Purpose**: Literal block encoding policy and execution (raw, RLE, compressed Huffman/repeat).
- **Important symbols/config**:
  - Raw/RLE emitters: `ZSTD_noCompressLiterals()`, `ZSTD_compressRleLiteralsBlock()`.
  - Main entry: `ZSTD_compressLiterals()`.
  - Heuristic gate: `ZSTD_minLiteralsToCompress(strategy, repeatMode)`.
  - Header size logic: `lhSize = 3/4/5` based on literal size.
- **Dependencies**: via `zstd_compress_literals.h` (internal, HUF, entropy state).
- **Integration role**: Produces literals section for a compressed block and updates next Huffman repeat state.
- **Risks**:
  - Header size prediction must stay consistent with compressed size; otherwise fallback to raw.
  - Special-case `cLitSize==1` ambiguity handled via all-bytes-identical check.
  - Disabling literal compression or low gain paths force raw output.
- **Study notes**: This file is mostly policy/heuristic glue over HUF backends; track repeat-mode transitions (`set_compressed` vs `set_repeat`).

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_literals.h`
- **Purpose**: Interface for literal compression routines and workspace requirements.
- **Important symbols/config**:
  - Declares raw, RLE, and full literal compressor APIs.
  - Documents `entropyWorkspace` alignment/size and `suspectUncompressible` behavior.
- **Dependencies**: `zstd_compress_internal.h` for types and shared helpers.
- **Integration role**: Boundary used by block and superblock compressors.
- **Risks**: Callers must satisfy workspace contract (`>= HUF_WORKSPACE_SIZE`, alignment) and source preconditions for RLE path.
- **Study notes**: Small header, but key for understanding literal section responsibilities and required state inputs (`prevHuf` / `nextHuf`).

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_sequences.c`
- **Purpose**: Sequence entropy mode selection, FSE table building, and final sequence bitstream encoding.
- **Important symbols/config**:
  - Cost models: `kInverseProbabilityLog256`, `ZSTD_entropyCost`, `ZSTD_crossEntropyCost`, `ZSTD_fseBitCost`, `ZSTD_NCountCost`.
  - Mode selection: `ZSTD_selectEncodingType()` (`set_basic`/`set_rle`/`set_repeat`/`set_compressed`) using strategy-sensitive heuristics and estimated costs.
  - Table build: `ZSTD_buildCTable()` with per-mode behavior.
  - Encoding: `ZSTD_encodeSequences_body()` with long-offset handling and optional BMI2 dispatch.
- **Dependencies**: `zstd_compress_sequences.h`, FSE/BIT internals, code tables (`LL_bits`, `ML_bits`).
- **Integration role**: Encodes LL/ML/OF sequence streams inside block sequence sections.
- **Risks**:
  - Long-offset path depends on `STREAM_ACCUMULATOR_MIN` bit-budget handling.
  - Cost estimators guide mode choice; regression here hurts ratio/speed sharply.
  - `set_repeat` correctness depends on previous FSE table symbol coverage.
- **Study notes**: Understand this as two phases: choose modeling mode by cost/heuristic, then emit FSE header+payload accordingly.

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_sequences.h`
- **Purpose**: Public internal declarations for sequence-entropy selection/build/encode routines.
- **Important symbols/config**:
  - `ZSTD_DefaultPolicy_e` toggles whether default tables are eligible.
  - Declares `ZSTD_selectEncodingType`, `ZSTD_buildCTable`, `ZSTD_encodeSequences`, cost helpers.
- **Dependencies**: `zstd_compress_internal.h`, `fse.h`, `zstd_internal.h`.
- **Integration role**: Contract consumed by higher-level block/superblock compression.
- **Risks**: API mixes in/out mutable state (`repeatMode`, counts) and workspace, so caller discipline is required.
- **Study notes**: Use this header to map where sequence entropy decisions are made vs where payload emission occurs.

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_superblock.c`
- **Purpose**: Superblock compressor that splits a block into multiple sub-blocks near `targetCBlockSize`, reusing entropy tables.
- **Important symbols/config**:
  - Sub-block writers: `ZSTD_compressSubBlock_literal()`, `ZSTD_compressSubBlock_sequences()`, `ZSTD_compressSubBlock()`.
  - Estimators: `ZSTD_estimateSubBlockSize_*()` and budgeter `sizeBlockSequences()`.
  - Main splitter: `ZSTD_compressSubBlock_multi()`.
  - Entry point: `ZSTD_compressSuperBlock()`.
- **Dependencies**: entropy metadata/buffers from `ZSTD_buildBlockEntropyStats`, plus hist/sequence/literal compressors.
- **Integration role**: Implements block-size targeting by partitioning one logical block into multiple compressed/raw sub-blocks.
- **Risks**:
  - Complex heuristics may coalesce/fallback unexpectedly; compressed ratio and latency trade-offs are sensitive.
  - Contains compatibility guards for old decoder bugs (small sequence-section edge cases).
  - If entropy headers are never successfully written when required, function aborts to uncompressed behavior.
- **Study notes**: Key control-flow is “estimate → try sub-block compress → commit only if beneficial → finish tail/raw fallback”.

---

### FILE: `sources/base-system/zstd/lib/compress/zstd_compress_superblock.h`
- **Purpose**: Declares superblock API for target compressed block size mode.
- **Important symbols/config**:
  - `ZSTD_compressSuperBlock(ZSTD_CCtx*, dst, src, lastBlock)`.
- **Dependencies**: `../zstd.h` for `ZSTD_CCtx`.
- **Integration role**: External internal entry used when `targetCBlockSize` feature is active.
- **Risks**: Minimal in header itself; semantic contract depends on full compressor state (`seqStore`, entropy state, workspace).
- **Study notes**: Serves as focused interface boundary around multi-sub-block compression path.

