# Research: sources/base-system/zstd/tests/fuzz/dictionary_stream_round_trip.c

Source group: `group-009624-7177f8e4a9b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/fuzz/.gitignore`
- **Purpose:** Ignore local fuzz build artifacts, binaries, corpora, crash logs, and temp traces.
- **Important entries:** Target binary names (e.g., `simple_round_trip`, `huf_decompress`), corpora dirs/files (`corpora`, `crash-*`, `fuzz-*.log`), object prefixes (`rt_lib_*`, `d_lib_*`), misc temp files (`trace`, `tmp*`).
- **Integration role:** Keeps `tests/fuzz/` clean in VCS during intensive fuzzing/regression runs.
- **Risks / study notes:** New fuzz targets must be added here (or covered by wildcard) to avoid accidental binary/log commits.

### `sources/base-system/zstd/tests/fuzz/Makefile`
- **Purpose:** Builds all fuzz harness executables and `libregression.a`, downloads corpora, runs regression workflow.
- **Important symbols/config:** `FUZZ_TARGETS`, `LIB_FUZZING_ENGINE`, `FUZZ_*FLAGS`, `STATEFUL_FUZZING`-aware object reuse, separate object sets for round-trip (`rt_`) vs decompress-only (`d_`), `THIRD_PARTY_SEQ_PROD_OBJ` integration.
- **Dependencies:** `../../lib/libzstd.mk`, zstd core sources, `programs/util.c`, seekable contrib sources, optional external sequence producer object.
- **Integration role:** Central build/orchestration entry for all C harnesses; `fuzz.py` delegates to this.
- **Risks / study notes:** Large duplicated object graphs increase build complexity; target-addition requires synchronized edits (target list + build rule + corpora handling).

### `sources/base-system/zstd/tests/fuzz/README.md`
- **Purpose:** Operator/developer guide for building, running, generating, minimizing, and publishing fuzz corpora.
- **Important configuration guidance:** `fuzz.py` commands, sanitizer flags, libFuzzer/AFL/regression modes, corpus generation/minimization/zip, custom sequence producer path.
- **Dependencies:** Assumes `fuzz.py`, Makefile targets, `decodecorpus`, `zstd` CLI.
- **Integration role:** Human-facing process contract for fuzz maintenance and onboarding.
- **Risks / study notes:** “Add new fuzzer” requires synchronized changes across Makefile + `fuzz.py` + corpus release assets; drift here can cause undocumented CI gaps.

### `sources/base-system/zstd/tests/fuzz/block_decompress.c`
- **Purpose:** Crash-resilience fuzzing of `ZSTD_decompressBlock()`.
- **Important symbols/config:** Global `dctx`, randomized `FUZZ_malloc_rand()` for block output buffer, fixed `neededBufSize = ZSTD_BLOCKSIZE_MAX`, optional persistent state via `STATEFUL_FUZZING`.
- **Dependencies:** `fuzz_data_producer`, `fuzz_helpers`, `zstd` static-linking API.
- **Integration role:** Covers raw block decompression path separate from full frame APIs.
- **Risks / study notes:** Intentionally ignores return value semantics (focuses on no-crash); exercises edge cases with zero-size/junk pointers from helper.

### `sources/base-system/zstd/tests/fuzz/block_round_trip.c`
- **Purpose:** Block-level compress/decompress round-trip integrity fuzzer.
- **Important symbols/config:** `roundTripTest()`, `ZSTD_compressBlock()` + `ZSTD_decompressBlock()`, deterministic behavior checks on output equality, random cLevel selection.
- **Dependencies:** `zstd_helpers` parameter ranges, `fuzz_third_party_seq_prod` hooks, `FUZZ_dataProducer`.
- **Integration role:** Validates block codec correctness and corruption resistance under randomized settings.
- **Risks / study notes:** Size capped to `ZSTD_BLOCKSIZE_MAX`; if compressed size is zero path copies source directly (special case worth remembering when triaging).

### `sources/base-system/zstd/tests/fuzz/decompress_cross_format.c`
- **Purpose:** Validates behavioral consistency between standard (`zstd1`) and magicless (`zstd1_magicless`) decompression formats.
- **Important symbols/config:** Constructs synthetic standard frame by prepending `ZSTD_MAGICNUMBER`; tests one-shot and streaming (`ZSTD_decompressDCtx` and `ZSTD_decompressStream`) with `ZSTD_d_format` toggles.
- **Dependencies:** `fuzz_data_producer`, core `zstd` frame helpers.
- **Integration role:** Guards compatibility/parity logic across format modes.
- **Risks / study notes:** Contains “nice-to-have” symmetric acceptance assertions that may be relaxed in future; endian assumption noted in code.

### `sources/base-system/zstd/tests/fuzz/decompress_dstSize_tooSmall.c`
- **Purpose:** Ensures decompression into undersized buffer consistently reports `ZSTD_error_dstSize_tooSmall` (except empty input).
- **Important symbols/config:** Generates valid compressed frame via `ZSTD_compressCCtx`, then decompresses into fuzz-chosen smaller `rBufSize`.
- **Dependencies:** `zstd_errors.h`, `fuzz_third_party_seq_prod`, `FUZZ_dataProducer`.
- **Integration role:** Error-code contract test for a common API misuse path.
- **Risks / study notes:** Special-case `size==0` expected success prevents false positives.

### `sources/base-system/zstd/tests/fuzz/dictionary_decompress.c`
- **Purpose:** Crash-focused dictionary decompression fuzz target (not dictionary correctness fuzzing).
- **Important symbols/config:** Trains dict via `FUZZ_train()`, randomly selects `DDict` path vs `DCtx_loadDictionary_advanced`/`refPrefix_advanced`, variable output buffer size.
- **Dependencies:** `zstd_helpers` (`FUZZ_train`), `fuzz_third_party_seq_prod`, zstd dictionary APIs.
- **Integration role:** Exercises decompressor dictionary-loading/ref-prefix permutations.
- **Risks / study notes:** Return codes from decompression are intentionally ignored (no-crash focus), so this target won’t catch semantic misdecode by itself.

### `sources/base-system/zstd/tests/fuzz/dictionary_loader.c`
- **Purpose:** Verifies that successful dictionary loading implies successful round-trip.
- **Important symbols/config:** `compress()`/`decompress()` helper pair, random `dictLoadMethod` + `dictContentType` + optional `refPrefix`, assertion that raw content dictionaries must compress successfully.
- **Dependencies:** per-call `CCtx`/`DCtx` lifecycle, zstd advanced dict load APIs.
- **Integration role:** Strong loader behavior contract across dictionary modes.
- **Risks / study notes:** Mixed assignment line for `dlm`/`size` is compact but readability-risky; compression errors are accepted except raw-content mandatory-success path.

### `sources/base-system/zstd/tests/fuzz/dictionary_round_trip.c`
- **Purpose:** Full round-trip fuzzing with trained dictionaries and determinism checks.
- **Important symbols/config:** Dual compression branches (`compress_usingDict` vs `compress2 + advanced params`), checksum disabled for tight dst tests, rollback of producer to enforce deterministic recompress.
- **Dependencies:** `FUZZ_train`, random parameterization from `zstd_helpers`, dict/ref-prefix APIs.
- **Integration role:** Broad dictionary compression/decompression correctness harness.
- **Risks / study notes:** Multiple random knobs increase path coverage but can complicate reproducer minimization; deterministic re-run assertions are key bug-localization aids.

### `sources/base-system/zstd/tests/fuzz/dictionary_stream_round_trip.c`
- **Purpose:** Streaming round-trip with dictionary/ref-prefix and randomized stream actions.
- **Important symbols/config:** Chunked `makeInBuffer`/`makeOutBuffer`, randomized `ZSTD_e_continue/flush/end`, optional mid-stream resets, checksum disabled to permit smaller destinations.
- **Dependencies:** shared static `cctx/dctx` + reusable buffers, dict train/load APIs.
- **Integration role:** Stress-tests streaming compressor state machine with dictionary modes.
- **Risks / study notes:** Uses large `neededBufSize = compressBound(size) * 15` heuristic; intentionally aggressive stream-mode randomization can expose sequencing bugs.

### `sources/base-system/zstd/tests/fuzz/fse_read_ncount.c`
- **Purpose:** Round-trips FSE normalized counts through `FSE_writeNCount()` and `FSE_readNCount()`.
- **Important symbols/config:** Random legal `tableLog`/`maxSymbolValue`, controlled normalized-count synthesis ensuring sum constraints, append random tail bytes to validate exact consumed size.
- **Dependencies:** `fse.h`, `zstd_helpers` error/assert macros, producer RNG.
- **Integration role:** Isolates entropy table serialization/deserialization correctness.
- **Risks / study notes:** Strong structural constraints prevent invalid test generation from dominating; good target for regressions in FSE metadata parsing.

### `sources/base-system/zstd/tests/fuzz/fuzz.h`
- **Purpose:** Common fuzz harness interface and compile-time flag documentation.
- **Important symbols/config:** `LLVMFuzzerTestOneInput()` declaration; docs for `STATEFUL_FUZZING`, `DEBUGLEVEL`, `MEM_FORCE_MEMORY_ACCESS`, `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, `FUZZ_THIRD_PARTY_SEQ_PROD`.
- **Dependencies:** Standard fixed-width types.
- **Integration role:** Shared ABI contract for harnesses and regression driver.
- **Risks / study notes:** Header is mostly policy docs; compile flag mismatches across targets can create non-comparable behavior.

### `sources/base-system/zstd/tests/fuzz/fuzz.py`
- **Purpose:** Primary CLI tool to build, run, generate corpora, minimize, zip, and list fuzz targets.
- **Important symbols/config:** `TARGET_INFO` map (input/frame type), commands (`build/libfuzzer/afl/regression/gen/minimize/zip/list`), sanitizer flag orchestration, compiler/version handling for UBSan overflow options.
- **Dependencies:** Python stdlib, Makefile, `decodecorpus`, `zstd` binary, fuzz target binaries.
- **Integration role:** Automation layer bridging developer workflows and CI-style fuzz/regression runs.
- **Risks / study notes:** `gen` doc says RNG seed prefix but implementation currently copies samples directly (no prefix write visible); keep in mind when matching corpus format expectations.

### `sources/base-system/zstd/tests/fuzz/fuzz_data_producer.c`
- **Purpose:** Deterministic pseudo-random parameter extractor from fuzz input bytes.
- **Important symbols/config:** tail-consuming range APIs (`uint32Range`, `int32Range`), stream slicing (`contract`, `reserveDataPrefix`), rollback support for determinism checks.
- **Dependencies:** `fuzz_helpers` assertions/malloc.
- **Integration role:** Core entropy source used by nearly all harnesses for parameter/data partitioning.
- **Risks / study notes:** Consuming from end intentionally decouples control bytes from payload prefix; rollback only adjusts size, not base pointer changes from `contract`.

### `sources/base-system/zstd/tests/fuzz/fuzz_data_producer.h`
- **Purpose:** Public API for data-producer utility.
- **Important symbols/config:** Opaque `FUZZ_dataProducer_t`, range/int APIs, state control (`remainingBytes`, `rollBack`, `contract`, `reserveDataPrefix`).
- **Dependencies:** std headers only.
- **Integration role:** Shared contract between harnesses and producer implementation.
- **Risks / study notes:** Header comment clarifies “reads from end”; important for understanding reproducer byte layout.

### `sources/base-system/zstd/tests/fuzz/fuzz_helpers.c`
- **Purpose:** Minimal safety wrappers for allocation and byte comparison in fuzz context.
- **Important symbols/config:** `FUZZ_malloc`, `FUZZ_malloc_rand` (random non-null-ish pointer for zero-sized allocation path), `FUZZ_memcmp` NULL-safe for size 0.
- **Dependencies:** `fuzz_data_producer` for random pointer generation.
- **Integration role:** Centralizes assertion-on-OOM and edge-case helper behavior.
- **Risks / study notes:** `FUZZ_malloc_rand` zero-size behavior is intentionally hazardous and should never be freed by callers unless size>0.

### `sources/base-system/zstd/tests/fuzz/fuzz_helpers.h`
- **Purpose:** Macro/assert/helper declarations used across all fuzz targets.
- **Important symbols/config:** `FUZZ_ASSERT[_MSG]`, `FUZZ_ZASSERT`, `MIN/MAX`, portability inline macro `FUZZ_STATIC`, helper function prototypes.
- **Dependencies:** zstd, xxhash, debug logging, fuzz interfaces.
- **Integration role:** Common assertion/error-reporting surface and utility header.
- **Risks / study notes:** Assertions abort process by design; essential for libFuzzer signal/crash semantics.

### `sources/base-system/zstd/tests/fuzz/fuzz_third_party_seq_prod.h`
- **Purpose:** External sequence producer plugin fuzzing interface contract.
- **Important symbols/config:** Required plugin symbols (`FUZZ_seqProdSetup`, `FUZZ_createSeqProdState`, `FUZZ_thirdPartySeqProd`, etc.), macros `FUZZ_SEQ_PROD_SETUP/TEARDOWN` gated by `FUZZ_THIRD_PARTY_SEQ_PROD`.
- **Dependencies:** zstd sequence producer API and harness assertions.
- **Integration role:** Enables plugin code substitution in existing fuzz harnesses without modifying harness source.
- **Risks / study notes:** Plugin lifecycle correctness is mandatory; setup/teardown failures are asserted hard.

### `sources/base-system/zstd/tests/fuzz/generate_sequences.c`
- **Purpose:** Fuzzes `ZSTD_generateSequences()` and validates round-trip via `ZSTD_compressSequences()`.
- **Important symbols/config:** tests both explicit and merged block delimiters (`ZSTD_mergeBlockDelimiters`), enforces single-thread mode and target block size constraints.
- **Dependencies:** sequence APIs, decompressor round-trip, producer-driven params.
- **Integration role:** Direct coverage of sequence extraction/reingestion API pair.
- **Risks / study notes:** `dstSize_tooSmall` from sequence generation is treated as allowed under capacity constraints.

### `sources/base-system/zstd/tests/fuzz/huf_decompress.c`
- **Purpose:** Crash-focused fuzzing of HUF table read + decode paths.
- **Important symbols/config:** random X1/X2 table readers, 1X/4X decode modes, CPU-conditional flags (BMI2, asm/fast toggles), random dBuf size/tableLog.
- **Dependencies:** internal headers `common/huf.h`, `common/cpu.h`.
- **Integration role:** Low-level Huffman decode resilience target.
- **Risks / study notes:** No semantic output validation; target prioritizes decoder robustness across parser configurations.

### `sources/base-system/zstd/tests/fuzz/huf_round_trip.c`
- **Purpose:** HUF compress/decompress round-trip correctness target.
- **Important symbols/config:** histogram-based table build (`HIST_count`, `HUF_buildCTable_wksp`), dynamic tableLog adjustment, X1/X2 decode fallback on `tableLog_tooLarge`, 1X/4X stream variants.
- **Dependencies:** HUF + HIST + bits helpers.
- **Integration role:** Semantic validation counterpart to `huf_decompress`.
- **Risks / study notes:** Handles incompressible/RLE/undersized-buffer paths explicitly; useful for distinguishing expected errors from regressions.

### `sources/base-system/zstd/tests/fuzz/raw_dictionary_round_trip.c`
- **Purpose:** Round-trip with raw-content dictionary extracted from fuzz input split.
- **Important symbols/config:** random split into `srcBuf` and `dictBuf`, enforced `ZSTD_dct_rawContent`, optional `refPrefix`, checksum disabled to allow smaller dst.
- **Dependencies:** advanced dict load/ref APIs, shared contexts.
- **Integration role:** Focused coverage of raw dictionary semantics.
- **Risks / study notes:** If `dictSize` is tiny/zero, behavior still exercised; ensures corruption checks remain strict.

### `sources/base-system/zstd/tests/fuzz/regression_driver.c`
- **Purpose:** Standalone regression runner calling `LLVMFuzzerTestOneInput()` on filesystem corpus files.
- **Important symbols/config:** file table expansion via `util.h`, max file size guard (`1<<27`), non-regular file skip with failure status.
- **Dependencies:** `programs/util.c` utilities, fuzz target symbol linkage via `libregression.a`.
- **Integration role:** AFL/regression execution backend when not using libFuzzer runtime.
- **Risks / study notes:** Robust to file list races/deletions; returns failure if any non-regular entries encountered.

### `sources/base-system/zstd/tests/fuzz/seekable_roundtrip.c`
- **Purpose:** Validates seekable-format compression and offset-based partial decompression.
- **Important symbols/config:** `ZSTD_seekable_CStream` + `ZSTD_seekable` reuse, random cLevel/checksum/offset/length, looped decompression at a target offset.
- **Dependencies:** `contrib/seekable_format` APIs (`zstd_seekable.h`) plus core zstd.
- **Integration role:** Covers seek-table metadata and random-access decode logic.
- **Risks / study notes:** Requires extra overhead sizing (`ZSTD_seekTableFooterSize`); mismatch here can hide truncation bugs.

### `sources/base-system/zstd/tests/fuzz/sequence_compression_api.c`
- **Purpose:** Heavy stress target for sequence ingestion APIs (`compressSequences`, `compressSequencesAndLiterals`) with generated valid sequence streams.
- **Important symbols/config:** large global buffers, random sequence generator respecting window/block constraints, explicit/no-delimiter modes, optional global raw dictionary via `CDict/DDict`, deterministic pseudo-random literal generator.
- **Dependencies:** advanced zstd sequence/dict APIs, `zstd_helpers`, producer, plugin hooks.
- **Integration role:** High-value integration harness for advanced compression surfaces and validation rules.
- **Risks / study notes:** Complex state/model; many “valid no-roundtrip” exit conditions (e.g., `dstSize_tooSmall`, cannot produce uncompressed block) are intentional and need care during bug triage.

### `sources/base-system/zstd/tests/fuzz/simple_compress.c`
- **Purpose:** Crash + error-code fuzzing for one-shot compression with potentially undersized output.
- **Important symbols/config:** random cLevel and destination size in `[0, compressBound]`, expects only `dstSize_tooSmall` on error.
- **Dependencies:** zstd basic compression API + error enum, producer.
- **Integration role:** Baseline compressor robustness/error-contract target.
- **Risks / study notes:** No decompression check here; correctness covered by round-trip targets.

### `sources/base-system/zstd/tests/fuzz/simple_decompress.c`
- **Purpose:** Crash-resilience target for one-shot decompression plus header consistency checks on success.
- **Important symbols/config:** random output buffer size, verifies successful decode aligns with `ZSTD_findDecompressedSize` contract (`unknown` or exact).
- **Dependencies:** static-linking zstd APIs, producer.
- **Integration role:** Baseline decompressor coverage for frame-level API.
- **Risks / study notes:** Success-path metadata assertions are useful for catching silent header/content-size inconsistencies.

### `sources/base-system/zstd/tests/fuzz/simple_round_trip.c`
- **Purpose:** Core end-to-end round-trip harness with deterministic recompress checks and in-place decompression margin tests.
- **Important symbols/config:** parameterized `compress2` or fixed-level path, recompress hash equality checks, optional `ZSTD_d_maxBlockSize`, explicit decompression margin computation and in-place decode validation.
- **Dependencies:** `zstd_helpers`, xxhash, decompression margin APIs.
- **Integration role:** Primary correctness/stability target for standard frame compression/decompression.
- **Risks / study notes:** Contains disabled superblock expansion assertion block (`if (0 && ...)`) indicating known open behavior limits.

### `sources/base-system/zstd/tests/fuzz/stream_decompress.c`
- **Purpose:** Stream decompression crash/resilience harness with randomized chunking and output-buffer behavior.
- **Important symbols/config:** random `in/out` chunk sizes (including zero => NULL buffers), optional `ZSTD_d_stableOutBuffer` mode, session reset reuse.
- **Dependencies:** `ZSTD_DStream` API + producer helpers.
- **Integration role:** Exercises streaming decoder state transitions and buffer contracts.
- **Risks / study notes:** On stable-out-buffer mode, buffer exhaustion is treated as immediate error path; intentionally permissive for malformed streams.

### `sources/base-system/zstd/tests/fuzz/stream_round_trip.c`
- **Purpose:** Streaming compress/decompress round-trip with randomized flush/end/continue scheduling.
- **Important symbols/config:** large reusable buffers, random mid-frame resets and parameter reseeding, `maxBlockSize` propagation to decompressor, in-place decompression test.
- **Dependencies:** streaming CCtx/DCtx APIs, random parameter helper.
- **Integration role:** Stateful stream pipeline correctness harness.
- **Risks / study notes:** Aggressive mode switching increases coverage of subtle stream state machine bugs; memory sizing uses large factor (`*15`) heuristic.

### `sources/base-system/zstd/tests/fuzz/zstd_frame_info.c`
- **Purpose:** Fuzzes frame-inspection/helper APIs that consume compressed input.
- **Important symbols/config:** calls `ZSTD_getFrameContentSize`, `findFrameCompressedSize`, `decompressBound`, header parsing variants, `ZSTD_isFrame`, etc.
- **Dependencies:** zstd frame helper APIs, `zstd_helpers` include.
- **Integration role:** Cheap/high-throughput metadata parser coverage target.
- **Risks / study notes:** Input may be NULL when size=0 by design; target intentionally avoids dict-only helper APIs.

### `sources/base-system/zstd/tests/fuzz/zstd_helpers.c`
- **Purpose:** Shared fuzz parameterization and dictionary training utilities.
- **Important symbols/config:** global clevel bounds, `FUZZ_setRandomParameters()` (broad `ZSTD_c_*` surface), optional sequence producer registration, `FUZZ_train()` fastCover dictionary generation, global `FUZZ_seqProdState`.
- **Dependencies:** zstd/zdict APIs, sequence producer API, fuzz producer/helpers.
- **Integration role:** Central entropy-to-parameter bridge enabling broad API coverage in many harnesses.
- **Risks / study notes:** Very wide random parameter space can trigger many expected errors; reproducibility depends on consistent producer consumption order.

### `sources/base-system/zstd/tests/fuzz/zstd_helpers.h`
- **Purpose:** Public declarations for zstd fuzz helper utilities.
- **Important symbols/config:** clevel externs, random params generators, `FUZZ_setRandomParameters`, `FUZZ_dict_t`, `FUZZ_train`, optional external `FUZZ_seqProdState`.
- **Dependencies:** zstd headers and producer interface.
- **Integration role:** Shared interface used by most round-trip/dictionary/stream targets.
- **Risks / study notes:** Header-level exposure of `FUZZ_seqProdState` only when plugin mode enabled; build flags must match users of this symbol.

