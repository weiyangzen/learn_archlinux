# Research: sources/base-system/zstd/lib/dictBuilder/divsufsort.h

Source group: `group-009594-4403c3b395b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/lib/dictBuilder/cover.c`
- **Purpose**: Implements the COVER dictionary training algorithm (and parameter optimization), including segment selection, dictionary assembly, optional shrink-selection, and multithreaded best-parameter search.
- **Important symbols/config**:
  - `COVER_ctx_t`: core training context (samples, offsets, dmer mapping/frequencies, train/test split).
  - `COVER_map_t`: fixed-size linear-probing hashmap for active dmers in sliding-window scoring.
  - `ZDICT_QSORT_*` + `stableSort()`: cross-platform stable sort wrapper over `qsort_r`/`qsort_s`/`qsort`.
  - `COVER_selectSegment()`, `COVER_buildDictionary()`: core scoring + epoch selection loop.
  - Public entry points: `ZDICT_trainFromBuffer_cover()`, `ZDICT_optimizeTrainFromBuffer_cover()`.
  - Selection helpers: `COVER_selectDict()`, `COVER_checkTotalCompressedSize()`, `COVER_best_*`.
- **Dependencies**:
  - zstd internals (`zstd_internal.h`, `zdict.h`), threading/pool (`threading.h`, `pool.h`), memory helpers, bit helpers.
  - Uses `ZDICT_finalizeDictionary()` to convert raw selected content into a full zstd dictionary with entropy tables.
- **Integration role**:
  - One of the main dictionary-build backends; optimization API explores `(d,k)` grid and chooses best compressed-size result.
  - Shared utility surface (`COVER_*`) is reused by `fastcover.c`.
- **Risks / edge cases**:
  - `COVER_map_t` must stay under load assumptions; comment notes full map can loop forever if undersized.
  - C90 sort fallback uses global `g_coverCtx` (not re-entrant).
  - Multiple size/math casts to `U32`; relies on sample-size guards.
  - `splitPoint` is forcibly set to `1.0` in non-optimization training API, disabling holdout testing there.
- **Study notes**:
  - Read flow in order: `COVER_ctx_init()` → `COVER_groupBy()/COVER_group()` → `COVER_buildDictionary()` → `ZDICT_finalizeDictionary()`.
  - For optimization behavior, trace `COVER_tryParameters()` and `COVER_best_finish()` lock/update logic.

### `sources/base-system/zstd/lib/dictBuilder/cover.h`
- **Purpose**: Internal header defining COVER data structures and cross-file APIs used by COVER and FASTCOVER.
- **Important symbols/config**:
  - `COVER_best_t` (thread-safe best-result aggregator).
  - `COVER_segment_t`, `COVER_epoch_info_t`, `COVER_dictSelection_t`.
  - Exposes training utilities (`COVER_computeEpochs`, `COVER_warnOnSmallCorpus`, selection/error helpers).
- **Dependencies**:
  - `threading.h`, `mem.h`, `zdict.h`.
- **Integration role**:
  - Contract layer between `cover.c` and `fastcover.c`; centralizes shared dictionary-selection and evaluation helpers.
- **Risks / edge cases**:
  - API is internal/static-linking oriented; misuse of ownership (`COVER_dictSelectionFree`) can leak or double-free.
- **Study notes**:
  - Treat this as the “shared COVER ABI” inside dictBuilder; confirm call ownership around returned `COVER_dictSelection_t`.

### `sources/base-system/zstd/lib/dictBuilder/divsufsort.c`
- **Purpose**: Embedded `libdivsufsort-lite` implementation for suffix-array construction and BWT generation.
- **Important symbols/config**:
  - Public: `divsufsort()`, `divbwt()`.
  - Core pipeline: `sort_typeBstar()` → `construct_SA()` / `construct_BWT()`.
  - Heavy use of introsort/heapsort/merge hybrids (`ss_*`, `tr_*` families).
  - Compile-time knobs: `ALPHABET_SIZE`, `SS_BLOCKSIZE`, insertion thresholds, optional `LIBBSC_OPENMP`.
- **Dependencies**:
  - Standard C headers + local `divsufsort.h`; optional OpenMP blocks when compiled with flag.
- **Integration role**:
  - Used by legacy dictionary trainer in `zdict.c` for suffix sorting over training corpus.
  - Also exposes direct BWT utility path.
- **Risks / edge cases**:
  - Algorithmically dense pointer/index manipulation; high maintenance difficulty.
  - Uses `int` indices; unsuitable for buffers beyond `INT_MAX`.
  - OpenMP behavior is compile-flag dependent; runtime `openMP` arg only matters if compiled with support.
- **Study notes**:
  - Start at `divsufsort()` and map only top-level calls first; deep helper routines are performance-specialized and nontrivial.

### `sources/base-system/zstd/lib/dictBuilder/divsufsort.h`
- **Purpose**: Header for `divsufsort-lite` API.
- **Important symbols/config**:
  - `divsufsort(const unsigned char* T, int* SA, int n, int openMP)`.
  - `divbwt(const unsigned char* T, unsigned char* U, int* A, int n, unsigned char* num_indexes, int* indexes, int openMP)`.
- **Dependencies**: none beyond standard include guards.
- **Integration role**:
  - Declares suffix-array/BWT services consumed by `zdict.c` legacy training path.
- **Risks / edge cases**:
  - Error signaling is numeric (`-1`, `-2`); callers must map/handle explicitly.
- **Study notes**:
  - Keep API semantics in mind: `A` may be null (internal alloc), and secondary indexes for BWT are optional.

### `sources/base-system/zstd/lib/dictBuilder/fastcover.c`
- **Purpose**: FASTCOVER trainer: hash-based approximation of COVER for faster parameter search/training.
- **Important symbols/config**:
  - `FASTCOVER_ctx_t` with hash-frequency table (`2^f` bins).
  - Hashing via `ZSTD_hash6Ptr`/`ZSTD_hash8Ptr`; `d` restricted to `6` or `8`.
  - Acceleration presets (`FASTCOVER_defaultAccelParameters`): trade training/finalize sample fraction and dmer skip stride.
  - Public APIs: `ZDICT_trainFromBuffer_fastCover()`, `ZDICT_optimizeTrainFromBuffer_fastCover()`.
- **Dependencies**:
  - Reuses COVER shared utilities from `cover.h` (`COVER_computeEpochs`, `COVER_selectDict`, `COVER_best_*`).
  - Depends on zstd compression internals for hashing.
- **Integration role**:
  - Primary modern training backend (also what `ZDICT_trainFromBuffer()` defaults to via optimization in `zdict.c`).
- **Risks / edge cases**:
  - Hash collisions in `2^f` space can reduce dictionary quality vs exact COVER.
  - `segmentFreqs` is `U16`; extreme local repetition with large windows could overflow counts.
  - Like COVER, non-optimized train path forces `splitPoint = 1.0`.
- **Study notes**:
  - Key quality/speed levers: `f`, `accel`, `steps`, `(k,d)` range, and `shrinkDict` behavior through shared selection logic.

### `sources/base-system/zstd/lib/dictBuilder/zdict.c`
- **Purpose**: Core dictionary construction/finalization module; includes legacy trainer, entropy-table synthesis, dictionary header/id handling, and default training entry point.
- **Important symbols/config**:
  - Finalization: `ZDICT_finalizeDictionary()` builds full dictionary (magic, dictID, entropy tables, repcode-safe padding, content placement).
  - Entropy analysis path: `ZDICT_analyzeEntropy()` using HUF/FSE stats from sample compression traces.
  - Legacy trainer: `ZDICT_trainFromBuffer_legacy()` and `_unsafe_legacy()` plus suffix-based pattern mining.
  - Default API: `ZDICT_trainFromBuffer()` delegates to `ZDICT_optimizeTrainFromBuffer_fastCover()`.
- **Dependencies**:
  - zstd internals (`fse`, `huf`, `zstd_internal`, `zstd_compress_internal`, `xxhash`), and `divsufsort` for legacy mode.
- **Integration role**:
  - Central orchestrator for producing standards-compliant zstd dictionaries regardless of training backend.
  - Bridges raw segment content from COVER/FASTCOVER into deployable dictionary blobs.
- **Risks / edge cases**:
  - Entropy-table construction can fail on pathological data; includes fallback flattening for literals.
  - Legacy unsafe path requires noisy guard band; safe wrapper copies and appends noise.
  - Dictionary content may be shrunk/padded to fit capacity and repcode constraints; callers must trust returned size.
- **Study notes**:
  - For end-to-end understanding, trace: trainer (fastcover/cover/legacy) → raw content tail → `ZDICT_finalizeDictionary()`.
  - The “best dictionary bytes at the end” layout convention is important when reading selection/finalization code.

