# Research: sources/base-system/glibc/benchtests/bench-pthread-mutex-trylock-recursive-throughput.c

Source group: `group-002213-0eb1d1758f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/atanpif-inputs`
- Purpose: Input dataset for `atanpif` float benchmarking (`args: float`, `ret: float`), tagged `workload-core-math1`.
- Key symbols/config: Metadata comments (`includes: math.h`) + large list of hex float literals, mostly in `[-10, 10]`.
- Dependencies/integration: Consumed by generated bench skeletons that load per-function sample files.
- Risks/study notes: Data-only file; correctness risk is malformed literals or unintended distribution bias.

### `sources/base-system/glibc/benchtests/bench-arc4random.c`
- Purpose: Benchmarks `arc4random` and `arc4random_buf` for throughput and latency.
- Key symbols/config: `sizes[]` (`0..128`), `timer_start/stop`, `bench_*` functions, JSON output with `single-thread`.
- Dependencies: `bench-timing.h`, `bench-util.h`, `json-lib.h`, support timer/thread utilities.
- Integration/risk: Standard glibc bench JSON schema; signal/timer handling and stack VLA (`uint8_t buf[len]`) are key behavior points.

### `sources/base-system/glibc/benchtests/bench-bsearch.c`
- Purpose: Measures `bsearch` under ascending/descending arrays and present/absent key cases.
- Key symbols/config: `ARRAY_SIZE=100000`, `LOOP_ITERS=100000000`, custom include of `<bits/stdlib-bsearch.h>` with `noinline` macro hack.
- Dependencies: JSON + timing framework; direct dependence on internal bsearch header behavior.
- Integration/risk: Emits four scenario results; macro overrides are brittle and tightly coupled to glibc internals.

### `sources/base-system/glibc/benchtests/bench-bzero-large.c`
- Purpose: Large-size zeroing benchmark for `bzero` or `memset` (`DO_MEMSET` switch).
- Key symbols/config: `START_SIZE=64KiB`, `MIN_PAGE_SIZE=getpagesize()+16MiB`, IFUNC iteration via `FOR_EACH_IMPL`.
- Dependencies: `bench-string.h`, `json-lib.h`, optional inclusion of `string/memset.c` as generic baseline.
- Integration/risk: Produces `bench-variant: large`; iteration count scales inversely with length, so very small changes affect timing stability.

### `sources/base-system/glibc/benchtests/bench-bzero.c`
- Purpose: Default-size benchmark for `bzero` or `memset` zeroing path.
- Key symbols/config: extensive alignment/length sweep; `INNER_LOOP_ITERS8`; IFUNC comparison list.
- Dependencies: `bench-string.h`, JSON/timing, optional generic `memset.c`.
- Integration/risk: Broad scenario coverage; skips tests crossing page bounds, so boundary behavior is sampled but not exhaustive.

### `sources/base-system/glibc/benchtests/bench-calloc-simple.c`
- Purpose: Thin wrapper to benchmark `calloc` via simple malloc benchmark harness.
- Key symbols/config: `TEST_FUNC(size)=calloc(1,size)`, `TEST_NAME="calloc"`.
- Dependencies/integration: Includes `bench-malloc-simple.c`; inherits its scenarios and JSON schema.
- Risks/study notes: Wrapper-only; all benchmark semantics are in included file.

### `sources/base-system/glibc/benchtests/bench-calloc-tcache.c`
- Purpose: Thin wrapper benchmarking `calloc` on tcache-focused hotpath.
- Key symbols/config: same `TEST_FUNC`/`TEST_NAME` pattern.
- Dependencies/integration: Includes `bench-malloc-tcache.c`.
- Risks/study notes: Behavior fully inherited; useful to compare against malloc wrappers.

### `sources/base-system/glibc/benchtests/bench-calloc-thread.c`
- Purpose: Thin wrapper benchmarking threaded allocation behavior with `calloc`.
- Key symbols/config: same macro specialization.
- Dependencies/integration: Includes `bench-malloc-thread.c`.
- Risks/study notes: Thread scalability and distribution logic come from included harness.

### `sources/base-system/glibc/benchtests/bench-dl-elf-hash.c`
- Purpose: Benchmarks `_dl_elf_hash` vs simple reference implementation.
- Key symbols/config: `TEST_FUNC`, `SIMPLE_TEST_FUNC`, `TEST_NAME`.
- Dependencies/integration: Includes `bench-hash-funcs.c`; depends on `<dl-hash.h>` and `<elf/simple-dl-hash.h>`.
- Risks/study notes: Macro-driven indirection; correctness of comparison depends on both funcs being equivalent.

### `sources/base-system/glibc/benchtests/bench-dl-new-hash.c`
- Purpose: Benchmarks `_dl_new_hash` vs simple counterpart.
- Key symbols/config: same pattern as ELF hash bench.
- Dependencies/integration: `bench-hash-funcs.c`, `<dl-new-hash.h>`, `<elf/simple-dl-new-hash.h>`.
- Risks/study notes: Primarily a specialization wrapper.

### `sources/base-system/glibc/benchtests/bench-fclose.c`
- Purpose: Measures cost of calling `fclose` on a subset of many `FILE*` objects.
- Key symbols/config: `NUM_FILES=1,000,000`, `NUM_FCLOSE=100`, mass `fdopen(STDIN_FILENO,"r")`.
- Dependencies: stdio/timing/JSON only.
- Integration/risk: Not a test-driver benchmark; standalone `main`. Very high object count may stress memory/stdio internals.

### `sources/base-system/glibc/benchtests/bench-hash-funcs-kernel.h`
- Purpose: Shared benchmark kernels for fixed-length and random-length hash timing.
- Key symbols/config: `RUN_FUNC`/`POSTFIX` macros, generated `*_simple` and `*_optimized` kernels.
- Dependencies/integration: Included twice by `bench-hash-funcs.c` (with and without `SIMPLE`).
- Risks/study notes: Macro metaprogramming is central; inlining behavior intentionally preserved.

### `sources/base-system/glibc/benchtests/bench-hash-funcs.c`
- Purpose: Generic hash benchmark harness comparing simple and optimized hash implementations.
- Key symbols/config: constants (`NFIXED_ITERS`, `NRAND_BUFS`, `RAND_BENCH_MAX_LEN`), `do_one_test`, `do_rand_test`.
- Dependencies: JSON/timing + `bench-hash-funcs-kernel.h`.
- Integration/risk: Used by multiple hash benches; random test uses `random()` without explicit seed control.

### `sources/base-system/glibc/benchtests/bench-libmvec-skeleton.c`
- Purpose: Skeleton main for libmvec benchmarks over variants/samples.
- Key symbols/config: `D_ITERS=200000`, required macros (`FUNCNAME`, `BENCH_FUNC`, `NUM_VARIANTS`, etc.).
- Dependencies: timing/JSON, `math-tests-arch.h`, `bench-libmvec-arch.h`, `bench-util.c`.
- Integration/risk: Template-style infrastructure; concrete bench files must provide complete macro contract.

### `sources/base-system/glibc/benchtests/bench-malloc-simple.c`
- Purpose: Benchmarks alloc/free performance across allocation counts and arena/thread modes.
- Key symbols/config: `NUM_ITERS`, `NUM_ALLOCS`, `MAX_ALLOCS`, test matrix `tests[3][NUM_ALLOCS]`.
- Dependencies: pthreads, `bench-timing`, JSON, `getrusage`.
- Integration/risk: Core harness reused by calloc wrapper; thread creation toggles `SINGLE_THREAD_P` behavior implicitly.

### `sources/base-system/glibc/benchtests/bench-malloc-tcache.c`
- Purpose: Time-bound tcache hotpath benchmark using alarm-driven loops.
- Key symbols/config: `BENCHMARK_DURATION=3`, `malloc_benchmark_loop(elems,nr_items)` for simple vs optimized cases.
- Dependencies: signals, timing, `bench-util.c`, JSON.
- Integration/risk: Signal-based timeout can introduce scheduling variance; reports per-iteration from measured elapsed.

### `sources/base-system/glibc/benchtests/bench-malloc-thread.c`
- Purpose: Threaded malloc/free stress benchmark with random offsets and inverse-square block sizes.
- Key symbols/config: `WORKING_SET_SIZE`, size range 4..32768, precomputed random arrays.
- Dependencies: pthread, math (`powf`), signals/timer alarm, JSON.
- Integration/risk: RNG seed constant defined but not used to call `srand`; reproducibility depends on ambient RNG state.

### `sources/base-system/glibc/benchtests/bench-math-inlines.c`
- Purpose: Compares inline/builtin/libc math classification paths and guarded `remainder` logic.
- Key symbols/config: macro-generated tests (`BOOLTEST`, `VALUETEST`), test arrays with mixed NaN/Inf/normal distributions.
- Dependencies: math, timing/JSON, `bench-util.c`, test skeleton.
- Integration/risk: Microbenchmark may be compiler-sensitive; function list captures several near-equivalent implementations.

### `sources/base-system/glibc/benchtests/bench-memccpy.c`
- Purpose: Benchmarks `memccpy` vs generic composition (`memchr`+`mempcpy`/`memcpy`).
- Key symbols/config: `do_test` sweeps alignment/length/search char; text output via `TIMING_PRINT_MEAN`.
- Dependencies: `bench-string.h`, support test driver.
- Integration/risk: Uses printf table format (not JSON), unlike newer benches.

### `sources/base-system/glibc/benchtests/bench-memchr.c`
- Purpose: JSON benchmark for `memchr`/`wmemchr` (and reused for `memrchr` via macro).
- Key symbols/config: `WIDE`, `USE_AS_MEMRCHR`, `invert_pos`, varied alignment/page-boundary scenarios.
- Dependencies: `bench-string.h`, JSON, optional inclusion of generic C implementations.
- Integration/risk: Large scenario matrix; macro mode switching increases complexity.

### `sources/base-system/glibc/benchtests/bench-memcmp.c`
- Purpose: Benchmarks `memcmp`/`wmemcmp`/`__memcmpeq` style implementations over result polarities and alignments.
- Key symbols/config: `do_test(...exp_result)`, modifies final element to force compare outcome.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Shared source for memcmpeq wrapper; careful alignment/page checks avoid invalid access.

### `sources/base-system/glibc/benchtests/bench-memcmpeq.c`
- Purpose: Specialization wrapper to benchmark `__memcmpeq` via memcmp harness.
- Key symbols/config: `#define TEST_MEMCMPEQ 1`.
- Dependencies/integration: Includes `bench-memcmp.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-memcpy-large.c`
- Purpose: Large-copy `memcpy` benchmark with multiple alignment patterns and direction toggling.
- Key symbols/config: `START_SIZE`, `MIN_PAGE_SIZE`, `both_ways` swap source/destination buffers.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Iteration count scales with size; direction metadata (`dst > src`) recorded for analysis.

### `sources/base-system/glibc/benchtests/bench-memcpy-random.c`
- Purpose: Distribution-based memcpy benchmark using SPEC-like size/alignment frequencies.
- Key symbols/config: large static frequency tables, `NUM_TESTS=16384`, packed `copy_t`.
- Dependencies: `bench-string.h`, JSON, `assert`.
- Integration/risk: Synthetic but realistic workload modeling; relies on `rand()` without explicit seeding.

### `sources/base-system/glibc/benchtests/bench-memcpy.c`
- Purpose: Default memcpy benchmark comparing optimized IFUNC vs generic C implementation.
- Key symbols/config: warmup copies, huge alignment/length matrix, page-edge tests, includes generic `memcpy.c` + `wordcopy.c`.
- Dependencies: `bench-string.h`, JSON, support driver.
- Integration/risk: Foundational string benchmark; compile-time inclusion of internals may be toolchain-sensitive.

### `sources/base-system/glibc/benchtests/bench-memmem.c`
- Purpose: Benchmarks `memmem` against two alternative algorithms (`twoway_memmem`, `basic_memmem`).
- Key symbols/config: fixed and random needle embedding into haystack, correctness checks (`res == expected`).
- Dependencies: `bench-string.h`, JSON, `str-two-way.h`.
- Integration/risk: Combines perf + validation; random mutation logic can create noisy path diversity.

### `sources/base-system/glibc/benchtests/bench-memmove-large.c`
- Purpose: Large-size `memmove` benchmark with alignment combinations.
- Key symbols/config: same size scaling pattern as large memcpy.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Uses same buffer (`buf2`) for src/dst regions; overlap behavior is part of memmove semantics.

### `sources/base-system/glibc/benchtests/bench-memmove.c`
- Purpose: Default memmove benchmark vs generic fallback across many sizes/alignment/overlap relationships.
- Key symbols/config: includes generic `memmove.c`/`wordcopy.c`, warmup run before timing.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Scenario-rich and overlap-sensitive; essential for architecture-specific regressions.

### `sources/base-system/glibc/benchtests/bench-mempcpy.c`
- Purpose: Benchmarks `mempcpy` by reusing memcpy harness with different return-value expectation.
- Key symbols/config: `MEMCPY_RESULT(dst,len) = dst+len`, `generic_mempcpy`.
- Dependencies/integration: includes `bench-memcpy.c`.
- Risks/study notes: Wrapper + small adapter implementation.

### `sources/base-system/glibc/benchtests/bench-memrchr.c`
- Purpose: Memrchr benchmark specialization reusing memchr harness.
- Key symbols/config: `USE_AS_MEMRCHR` macro.
- Dependencies/integration: includes `bench-memchr.c` plus generic `memrchr`.
- Risks/study notes: Behavior inherited from memchr matrix plus reverse-search-specific cases.

### `sources/base-system/glibc/benchtests/bench-memset-large.c`
- Purpose: Large-size memset benchmark (non-zero fill) with IFUNC vs generic.
- Key symbols/config: `START_SIZE`, `MIN_PAGE_SIZE`, fixed fill char (`c=65`).
- Dependencies: `bench-string.h`, JSON, generic `memset.c` inclusion.
- Integration/risk: Zero-fill not covered here; separate zeroing benches handle that case.

### `sources/base-system/glibc/benchtests/bench-memset-random.c`
- Purpose: Randomized memset workload using SPEC-derived size/alignment distributions.
- Key symbols/config: packed `memset_test_t`, large frequency tables, `NUM_TESTS`.
- Dependencies: `bench-string.h`, JSON, `assert`.
- Integration/risk: Good for realistic footprint behavior; RNG-state dependence affects strict reproducibility.

### `sources/base-system/glibc/benchtests/bench-memset-zero-large.c`
- Purpose: Wrapper to benchmark zeroing through memset path for large sizes.
- Key symbols/config: `#define DO_MEMSET 1`.
- Dependencies/integration: includes `bench-bzero-large.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-memset-zero.c`
- Purpose: Wrapper to benchmark zeroing through memset path (default size matrix).
- Key symbols/config: `DO_MEMSET`.
- Dependencies/integration: includes `bench-bzero.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-memset.c`
- Purpose: Default memset/wmemset benchmark comparing optimized vs generic implementation.
- Key symbols/config: loops over fill values `-65..130`, lengths/alignment sweeps, optional `WIDE`.
- Dependencies: `bench-string.h`, JSON, includes generic `memset.c` or `wmemset.c`.
- Integration/risk: Strong coverage of char values and alignment corner cases.

### `sources/base-system/glibc/benchtests/bench-nss-hash.c`
- Purpose: Benchmarks `__nss_hash` vs simple reference hash.
- Key symbols/config: `TEST_FUNC __nss_hash`, `SIMPLE_TEST_FUNC __simple_nss_hash`.
- Dependencies/integration: includes `bench-hash-funcs.c`; declares hash prototype.
- Risks/study notes: Wrapper specialization for NSS hash path.

### `sources/base-system/glibc/benchtests/bench-pthread-lock-base.c`
- Purpose: Shared threaded lock benchmark framework with configurable lock macros.
- Key symbols/config: critical/non-critical filler loops, barrier start sync, adaptive iteration scaling, outlier-trimmed stats.
- Dependencies: pthread, timing/JSON, `bench-util.h` lock macro contract.
- Integration/risk: Included by mutex/spin variants; results are mean per-thread times and sensitive to scheduler/topology.

### `sources/base-system/glibc/benchtests/bench-pthread-locks.c`
- Purpose: Benchmarks multiple lock primitives and condvar/semaphore patterns in mostly empty critical sections.
- Key symbols/config: suite of `test_*` functions, filler mode toggle, statistical summary with outlier removal.
- Dependencies: pthread/semaphore/atomics, timing/JSON, test skeleton.
- Integration/risk: Explicitly microbenchmark-focused; not representative of full app behavior.

### `sources/base-system/glibc/benchtests/bench-pthread-mutex-lock.c`
- Purpose: Mutex lock benchmark specialization using lock-base framework.
- Key symbols/config: macro bindings for `pthread_mutex_*`, adaptive mutex attr.
- Dependencies/integration: includes `bench-pthread-lock-base.c`.
- Risks/study notes: Wrapper-only with lock type selection.

### `sources/base-system/glibc/benchtests/bench-pthread-mutex-trylock-base.c`
- Purpose: Throughput benchmark for `pthread_mutex_trylock` under contention.
- Key symbols/config: `ITERS=10,000,000`, `RUN_COUNT=10`, shared `counter` increment on successful trylock.
- Dependencies: pthread, sysinfo, timing/JSON.
- Integration/risk: Reports updates/sec; uses `json_attr_uint` for floating stats (precision truncation risk).

### `sources/base-system/glibc/benchtests/bench-pthread-mutex-trylock-recursive-throughput.c`
- Purpose: Recursive-mutex specialization of trylock throughput benchmark.
- Key symbols/config: `PTHREAD_RECURSIVE_MUTEX_INITIALIZER_NP`.
- Dependencies/integration: includes `bench-pthread-mutex-trylock-base.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-pthread-mutex-trylock-throughput.c`
- Purpose: Normal mutex specialization of trylock throughput benchmark.
- Key symbols/config: `PTHREAD_MUTEX_INITIALIZER`.
- Dependencies/integration: includes `bench-pthread-mutex-trylock-base.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-pthread-mutex-trylock.c`
- Purpose: Trylock-style benchmark in lock-base framework, spinning with non-critical work on failure.
- Key symbols/config: `LOCK` macro loops on `pthread_mutex_trylock != 0`.
- Dependencies/integration: includes `bench-pthread-lock-base.c`.
- Risks/study notes: Backoff model is synthetic (`non_critical_section`), not OS futex behavior.

### `sources/base-system/glibc/benchtests/bench-pthread-spin-lock.c`
- Purpose: Spinlock lock/unlock benchmark via shared lock-base framework.
- Key symbols/config: macro bindings to `pthread_spin_*`.
- Dependencies/integration: includes `bench-pthread-lock-base.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-pthread-spin-trylock.c`
- Purpose: Spin trylock-style benchmark specialization.
- Key symbols/config: `LOCK` macro loops while lock attempt fails, doing non-critical filler.
- Dependencies/integration: includes `bench-pthread-lock-base.c`.
- Risks/study notes: Macro currently uses `pthread_spin_lock` in loop, so semantics are closer to blocking lock than true trylock.

### `sources/base-system/glibc/benchtests/bench-random-lock.c`
- Purpose: Measures overhead of internal random() locking in single-threaded and post-threaded states.
- Key symbols/config: `NUM_ITERS=50,000,000`, two variants (`single-threaded`, `multi-threaded`).
- Dependencies: pthread + timing/JSON.
- Integration/risk: Uses short thread to disable single-thread fast path; assumes runtime keeps that state afterward.

### `sources/base-system/glibc/benchtests/bench-rawmemchr.c`
- Purpose: Benchmarks `rawmemchr` and validates result pointer correctness.
- Key symbols/config: generic fallback uses `memchr(..., PTRDIFF_MAX)` for nonzero char; scenario matrix over positions/lengths.
- Dependencies: `bench-string.h`, JSON, `assert`.
- Integration/risk: Correctness checks embedded; relies on sentinel placement assumptions.

### `sources/base-system/glibc/benchtests/bench-skeleton.c`
- Purpose: Generic benchmark driver skeleton for many generated bench programs.
- Key symbols/config: duration-based run loop, `workload-` variant special handling (throughput + latency), optional `-d` detailed output.
- Dependencies: timing/JSON, `bench-util.c`.
- Integration/risk: Core infrastructure; macro contract (`FUNCNAME`, `BENCH_FUNC`, variants/samples) must be satisfied by includers.

### `sources/base-system/glibc/benchtests/bench-stpcpy.c`
- Purpose: Benchmark `stpcpy`/`wcpcpy` via strcpy harness with end-pointer return semantics.
- Key symbols/config: `STRCPY_RESULT(dst,len)=dst+len`, `generic_stpcpy`.
- Dependencies/integration: includes `bench-strcpy.c`.
- Risks/study notes: Adapter wrapper.

### `sources/base-system/glibc/benchtests/bench-stpcpy_chk.c`
- Purpose: Benchmarks checked `__stpcpy_chk` against normal `stpcpy`.
- Key symbols/config: `IMPL(normal_stpcpy,1)` and `IMPL(__stpcpy_chk,2)`, includes checked strcpy harness.
- Dependencies/integration: includes `bench-strcpy_chk.c`.
- Risks/study notes: inherits longjmp/signal-based chk_fail handling from shared harness.

### `sources/base-system/glibc/benchtests/bench-stpncpy.c`
- Purpose: Benchmarks `stpncpy`/`wcpncpy` via strncpy-style harness.
- Key symbols/config: `STRNCPY_RESULT`, `generic_stpncpy` with `STRNLEN`+zero-fill.
- Dependencies/integration: includes `bench-strncpy.c`.
- Risks/study notes: Adapter implementation highlights return-point semantics difference.

### `sources/base-system/glibc/benchtests/bench-strcasecmp.c`
- Purpose: Benchmarks case-insensitive compare correctness/performance across alignments and char ranges.
- Key symbols/config: expected-result checks (`0/1/-1`), uses `toupper/tolower` to construct paired strings.
- Dependencies: `bench-string.h`, JSON, `ctype.h`.
- Integration/risk: Focuses ASCII-like generation; locale-specific case behavior is not the target.

### `sources/base-system/glibc/benchtests/bench-strcasestr.c`
- Purpose: Benchmarks `strcasestr` vs included simple implementation, including hard pathological needles.
- Key symbols/config: embedded large text input, `test_hard_needle`, random/fail cases, correctness checks.
- Dependencies: `bench-string.h`, JSON, inclusion of `../string/strcasestr.c`.
- Integration/risk: Valuable for worst-case behavior and branch-predictor stress; complex scenario generation.

### `sources/base-system/glibc/benchtests/bench-strcat.c`
- Purpose: Benchmarks `strcat`/`wcscat` vs generic concatenation.
- Key symbols/config: validates return pointer and concatenation correctness before timing.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Calls `test_init()` twice (likely harmless but redundant); broad length/alignment matrix.

### `sources/base-system/glibc/benchtests/bench-strchr.c`
- Purpose: Main harness for `strchr`/`wcschr`, with optional `strchrnul` mode and random branch-prediction tests.
- Key symbols/config: `USE_FOR_STRCHRNUL`, `DO_RAND_TEST`, `NULLRET`, random search-char arrays.
- Dependencies: `bench-string.h`, JSON, optional generic C impl includes.
- Integration/risk: Multi-mode macro complexity; random+branch subtests model predictor interactions.

### `sources/base-system/glibc/benchtests/bench-strchrnul.c`
- Purpose: `strchrnul` specialization wrapper.
- Key symbols/config: `#define USE_FOR_STRCHRNUL 1`.
- Dependencies/integration: includes `bench-strchr.c`.
- Risks/study notes: Wrapper-only.

### `sources/base-system/glibc/benchtests/bench-strcmp.c`
- Purpose: Benchmarks `strcmp`/`wcscmp` (plus generic strcmp baseline) across many align/page-boundary cases.
- Key symbols/config: extensive matrix, explicit page-boundary regression test (`bug 25933` style).
- Dependencies: `bench-string.h`, JSON, optional generic `strcmp.c`.
- Integration/risk: Strong boundary coverage; includes special near-page-end alignment stress.

### `sources/base-system/glibc/benchtests/bench-strcoll.c`
- Purpose: Measures `strcoll` cost by locale using real text/filelist inputs and qsort over tokenized words.
- Key symbols/config: `INPUT_PREFIX`, `input_files[]` with `#locale` suffix, `bench_list` sorting copies.
- Dependencies: locale, file I/O, JSON/timing.
- Integration/risk: Strong locale-dependence and environment requirements; fails fast on missing locale/input files.

### `sources/base-system/glibc/benchtests/bench-strcpy.c`
- Purpose: Benchmarks `strcpy`/`wcscpy` vs generic memcpy-based implementation.
- Key symbols/config: configurable `STRCPY_RESULT`, correctness checks, broad alignment/length sweeps.
- Dependencies: `bench-string.h`, JSON.
- Integration/risk: Used as shared core by stpcpy and checked variants through macro adaptation.

### `sources/base-system/glibc/benchtests/bench-strcpy_chk.c`
- Purpose: Benchmarks checked `__strcpy_chk` against normal `strcpy`, including overflow-failure path validation.
- Key symbols/config: `setjmp/longjmp` around `__chk_fail`, varying destination lengths (`dlen`).
- Dependencies: `bench-string.h`, signal handling, support fortify handler.
- Integration/risk: Mixes correctness/failure semantics with perf output (text table, not JSON).

### `sources/base-system/glibc/benchtests/bench-strcspn.c`
- Purpose: Benchmarks `strcspn`/`wcscspn` using shared `strpbrk`-style harness.
- Key symbols/config: `STRPBRK_RESULT`/`RES_TYPE` macro adaptation.
- Dependencies/integration: includes `bench-strpbrk.c`.
- Risks/study notes: Wrapper adaptation, behavior inherited from shared harness logic.

