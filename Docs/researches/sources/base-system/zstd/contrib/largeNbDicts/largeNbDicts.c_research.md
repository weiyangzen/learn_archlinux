# Research: sources/base-system/zstd/contrib/largeNbDicts/largeNbDicts.c

Source group: `group-009563-f9131520f6f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/largeNbDicts/.gitignore`
- **Purpose**: Ignores the local benchmark binary `largeNbDicts` so build artifacts are not tracked.
- **Important config**: Single ignore entry; scoped to this contrib directory.
- **Dependencies**: None.
- **Integration role**: Keeps repo clean during iterative benchmark runs.
- **Risks**: Minimal. If additional artifacts are produced (`*.o`, `*.csv`), they are not ignored here.
- **Study notes**: CSV output from the tool (written by `largeNbDicts.c`) may appear as untracked files unless ignored elsewhere.

## `sources/base-system/zstd/contrib/largeNbDicts/Makefile`
- **Purpose**: Builds `largeNbDicts` against in-tree `libzstd.a` plus shared benchmark/helper sources from `../../programs`.
- **Important symbols/configuration**:
  - `PROGDIR`, `LIBDIR`, `LIBZSTD` path wiring.
  - `CPPFLAGS` include `lib`, `lib/common`, `lib/dictBuilder`, `programs`.
  - `CFLAGS` defaults to `-O3 -std=gnu99` plus aggressive warning set (`DEBUGFLAGS`).
  - `largeNbDicts` target links object files + `largeNbDicts.c` + static lib.
  - `clean` also calls `make -C $(LIBDIR) clean`.
- **Dependencies**:
  - Source dependencies: `benchfn.c`, `timefn.c`, `datagen.c`, `util.c`, `xxhash.c`.
  - Build dependency: `libzstd.a` built from `../../lib`.
- **Integration role**: Reuses zstd project benchmarking infrastructure instead of duplicating utility code.
- **Risks**:
  - `clean` cleans all of `../../lib`, broader than this contrib tool.
  - Static linking and in-tree paths assume repository layout; brittle if relocated.
- **Study notes**: Good entry point for understanding cross-directory coupling between contrib benchmarks and core zstd internals.

## `sources/base-system/zstd/contrib/largeNbDicts/README.md`
- **Purpose**: Describes benchmark scenario: many changing dictionaries causing cold-cache decompression latency.
- **Important symbols/configuration**: Documents CLI modes (`-z/-d`, `-B`, `--nbBlocks`, `--nbDicts`, advanced dict options).
- **Dependencies**: Conceptual dependency on zstd advanced dictionary parameters (`zstd.h`).
- **Integration role**: User-facing contract for how to run the contrib benchmark.
- **Risks**:
  - Appears partially stale vs code: missing `-p#` and `--prefetch-cdict-tables=#` options present in `main()`.
  - Could lead to underused tuning knobs or operator confusion.
- **Study notes**: Treat README as high-level intent; verify exact behavior from `usage()` and argument parser in source.

## `sources/base-system/zstd/contrib/largeNbDicts/largeNbDicts.c`
- **Purpose**: End-to-end benchmark harness for compression/decompression under many `CDict/DDict` objects to simulate cold dictionary-cache behavior.
- **Important symbols/configuration**:
  - Constants: `DICTSIZE` (4KB), `CLEVEL_DEFAULT` (3), `BENCH_TIME_DEFAULT_S` (6), `BENCH_SIZE_MAX` (1200MB), `DICT_LOAD_METHOD` (`ZSTD_dlm_byCopy`).
  - Core structs: `buffer_t`, `slice_collection_t`, `buffer_collection_t`, `cdict_collection_t`, `ddict_collection_t`, instruction payloads for bench callbacks.
  - Data pipeline:
    1. Load files into one contiguous source buffer.
    2. Split into slices/blocks (`splitSlices`).
    3. Train or load dictionary (`createDictionaryBuffer`).
    4. Precompress blocks and shrink destination slice sizes.
    5. Create many dict objects (`createCDictCollection` / `createDDictCollection`), shuffle addresses, benchmark.
  - Benchmark engine integration: `BMK_*` API via `benchfn.h`, per-round throughput aggregation (`fastest` or `median`), CSV append output.
  - CLI parameters include advanced zstd knobs:
    - `--dedicated-dict-search`
    - `--dict-content-type=#`
    - `--dict-attach-pref=#`
    - `--prefetch-cdict-tables=#`
- **Dependencies**:
  - zstd APIs: `zstd.h`, `zdict.h`, advanced `ZSTD_CCtx_params`.
  - zstd utility/bench framework: `util.h`, `benchfn.h`.
  - Helper objects from Makefile: `util/timefn/benchfn/datagen/xxhash`.
- **Integration role**: Specialized contrib benchmark for dictionary-scaling experiments, not core compression path code.
- **Risks**:
  - Heavy `assert`/`CONTROL(abort)` error policy; failures crash instead of returning structured errors.
  - Compression bench callback ignores `ZSTD_compress2()` return and always returns `srcSize`; this can mask compression errors from benchmark error checks.
  - `splitSlices()` computes auto block count with `while (pos <= capacity)` but fills with `while (pos < capacity)`, creating potential off-by-one counting mismatch when size is exact multiple of block size.
  - `-p` metric argument is unchecked enum cast; out-of-range values silently behave as “median”.
  - CSV file name derived from `argv[0]` may include paths/unexpected characters and writes in current working dir.
- **Study notes**:
  - Best place to inspect dictionary-attachment behavior impact is `createCompressInstructions()` + `compress()` (`ZSTD_CCtx_refCDict`/`ZSTD_compress2`) and the cctx parameter setup in `main()`.
  - For decompression cold-dict simulation, focus on `createDDictCollection()`, `shuffleDDictionaries()`, and round-robin dict index advancement in `decompress()`.


