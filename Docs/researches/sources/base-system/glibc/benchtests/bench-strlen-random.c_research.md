# Research: sources/base-system/glibc/benchtests/bench-strlen-random.c

Source group: `group-002214-96e17777f4f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/bench-string.h`
- Purpose: Shared benchmark harness for string/memory benchtests (setup, impl registration, buffer management, CLI options).
- Important symbols/configuration: `impl_t`, `IMPL(...)`, `FOR_EACH_IMPL(...)`, `CALL(...)`, `WIDE` macro map (`STRLEN`/`wcslen` etc.), `INNER_LOOP_ITERS*`, optional `ITERATIONS`, `--random`, `--seed`.
- Dependencies: `bench-timing.h`, glibc ifunc list (`__libc_ifunc_impl_list`), `mmap/mprotect`, `error`, `xmalloc`.
- Integration role: Central include used by most bench files; provides common JSON-ready timing loop scaffolding and page-guarded buffers.
- Risks: IFUNC list buffer fixed at 32 entries; relies on linker section symbols `__start_impls/__stop_impls`; guard-page assumptions can mask non-boundary bugs.

## FILE: `sources/base-system/glibc/benchtests/bench-strlen-random.c`
- Purpose: Randomized `strlen` benchmark with workload shaped by SPEC2017-derived length/alignment distributions.
- Important symbols/configuration: `NUM_TESTS=65536`, `MAX_ALIGN=32`, `MAX_STRLEN=128`, `strlen_len_freq`, `string_align_freq`, `memchr_strlen`, `INNER_LOOP_ITERS_MEDIUM`.
- Dependencies: `bench-string.h`, `json-lib.h`, `assert`, `rand()`.
- Integration role: Produces JSON timing for multiple impls (`ifuncs`) under realistic short-string/alignment frequency.
- Risks: Uses `rand()` quality/state; correctness checks rely on `assert` (compiled out in some builds); benchmark variance if seeding differs.

## FILE: `sources/base-system/glibc/benchtests/bench-strlen.c`
- Purpose: Deterministic alignment/length sweep benchmark for `strlen`/`wcslen`.
- Important symbols/configuration: baseline impls `memchr_strlen`, `generic_strlen`; imports reference implementation via `<string/strlen.c>` or `<wcsmbs/wcslen.c>`.
- Dependencies: `bench-string.h`, `json-lib.h`, `support/test-driver.c`.
- Integration role: Compares optimized libc symbol vs generic/reference paths across many lengths and alignments.
- Risks: Reallocates guarded buffers inside impl loop (`alloc_bufs`) which adds setup overhead outside measured core but may affect cache state between impls.

## FILE: `sources/base-system/glibc/benchtests/bench-strncasecmp.c`
- Purpose: Benchmarks `strncasecmp` across length/alignment/max-char/result-shape scenarios.
- Important symbols/configuration: `do_test(..., exp_result)`, `INNER_LOOP_ITERS8`, uppercase/lowercase data construction.
- Dependencies: `ctype.h`, `bench-string.h`, `json-lib.h`.
- Integration role: Generates JSON timing matrix focused on case-fold compare patterns.
- Risks: `exp_result` is not validated in `do_one_test` (performance-only timing, no correctness gate in this file).

## FILE: `sources/base-system/glibc/benchtests/bench-strncat.c`
- Purpose: Benchmarks `strncat`/`wcsncat` with correctness checks and varied `n`, alignments, lengths.
- Important symbols/configuration: `generic_strncat`, `SMALL_CHAR/BIG_CHAR`, correctness checks on return pointer and termination.
- Dependencies: `bench-string.h`, `json-lib.h`.
- Integration role: Compares libc impl (`STRNCAT`) to generic reference implementation.
- Risks: Test data includes large `n`; boundary guards depend on page-size arithmetic and may skip some edge combinations.

## FILE: `sources/base-system/glibc/benchtests/bench-strncmp.c`
- Purpose: Extensive `strncmp`/`wcsncmp` benchmark including page-cross and historical bug-boundary scenarios.
- Important symbols/configuration: `do_test`, `do_test_limit`, `do_test_page_boundary` (mentions bug 25933), optional `generic_strncmp`.
- Dependencies: `bench-string.h`, `json-lib.h`, `strdup/wcsdup`, `support/test-driver.c`.
- Integration role: Stresses vectorized implementations under alignment/page-boundary stress patterns.
- Risks: `exp_result` passed through but not checked in `do_one_test`; this file emphasizes timing coverage more than per-call result validation.

## FILE: `sources/base-system/glibc/benchtests/bench-strncpy.c`
- Purpose: Benchmarks `strncpy`/`wcsncpy` (and reusable via `STRNCPY_RESULT` contract for related APIs).
- Important symbols/configuration: `generic_strncpy`, `STRNCPY_RESULT`, `SMALL_CHAR/BIG_CHAR`, explicit zero-padding validation.
- Dependencies: `bench-string.h`, `json-lib.h`, `support/test-driver.c`.
- Integration role: Measures copy+pad semantics with result correctness enforced before timing.
- Risks: Correctness uses `memcmp` on copied prefix and manual pad checks; no randomized coverage.

## FILE: `sources/base-system/glibc/benchtests/bench-strnlen.c`
- Purpose: Benchmarks `strnlen`/`wcsnlen` for many `(len,maxlen,align,char-range)` combinations.
- Important symbols/configuration: `generic_strnlen`, warmup loop, `MIN(len,maxlen)` expected result.
- Dependencies: `bench-string.h`, `json-lib.h`, imported generic impl from `<string/strnlen.c>` or `<wcsmbs/wcsnlen.c>`.
- Integration role: Baseline + optimized comparison with bounded-length semantics.
- Risks: Alignment masking via page size may silently skip extreme cases; warmup may reduce cold-start comparability across files.

## FILE: `sources/base-system/glibc/benchtests/bench-strpbrk.c`
- Purpose: Benchmarks `strpbrk`/`wcspbrk` with random accept-set and hit-position generation.
- Important symbols/configuration: optional `STRPBRK_RESULT`, random reject-set generation, `RES_TYPE` abstraction.
- Dependencies: `bench-string.h`, `json-lib.h`, `random()`, `STRCHR`.
- Integration role: Measures lookup cost under varying accept-set sizes and first-hit positions.
- Risks: Heavy randomness can increase run-to-run variance; reproducibility depends on external seed behavior.

## FILE: `sources/base-system/glibc/benchtests/bench-strrchr.c`
- Purpose: Benchmarks `strrchr`/`wcsrchr` with varied frequencies/positions, including search for `'\0'`.
- Important symbols/configuration: `generic_strrchr` (non-WIDE), `freq`-driven placement, result-pointer validation.
- Dependencies: `bench-string.h`, `json-lib.h`, `support/test-driver.c`, optional include `<string/strrchr.c>`.
- Integration role: Compares generic/reference and optimized impls across backward-search patterns.
- Risks: Random data generation plus forced edits may produce distribution bias vs real text workloads.

## FILE: `sources/base-system/glibc/benchtests/bench-strsep.c`
- Purpose: Text-table benchmark for `strsep` throughput in found/fail delimiter scenarios.
- Important symbols/configuration: prints per-case rows (not JSON), modifies tokenized buffer each iteration to restore separator.
- Dependencies: `bench-string.h`, timing macros/stdio path.
- Integration role: Legacy-style human-readable benchmark among mostly JSON benchmarks.
- Risks: Stateful string mutation pattern may not represent typical parser flows; output format differs from JSON tooling expectations.

## FILE: `sources/base-system/glibc/benchtests/bench-strspn.c`
- Purpose: Benchmarks `strspn`/`wcsspn` using random accept sets and controlled stop position.
- Important symbols/configuration: `do_test(align1,align2,pos,len)`, expected result fixed to `pos`.
- Dependencies: `bench-string.h`, `json-lib.h`, `random()`.
- Integration role: Companion to `strpbrk` benchmark with similar randomized workload construction.
- Risks: Randomized inputs can be noisy; invalid/degenerate cases are skipped (`len==0`, page limits), reducing edge visibility.

## FILE: `sources/base-system/glibc/benchtests/bench-strstr.c`
- Purpose: Benchmarks `strstr` with normal and adversarial needles; compares libc, two-way, and basic brute-force variants.
- Important symbols/configuration: `basic_strstr`, included `string/str-two-way.h` via macro config, `test_hard_needle(...)` cases.
- Dependencies: `bench-string.h`, `json-lib.h`, `memcpy/mempcpy/strchr/strlen`.
- Integration role: Algorithm-level comparison and worst-case characterization (skip-table vs two-way behavior).
- Risks: Loop mutates `hlen` inside inner loop (coverage shape is non-obvious); synthetic hard cases may overrepresent pathological branches.

## FILE: `sources/base-system/glibc/benchtests/bench-strtod.c`
- Purpose: Microbenchmark for `strtod` over curated decimal/hex/edge-case literal strings.
- Important symbols/configuration: static `inputs[]`, `INNER_LOOP_ITERS=131072`, prints per-input mean.
- Dependencies: `bench-timing.h`, `strtod`, `../test-skeleton.c`.
- Integration role: Standalone parser benchmark outside `bench-string` JSON harness.
- Risks: No correctness check on parsed value or endptr semantics; focuses purely on timing.

## FILE: `sources/base-system/glibc/benchtests/bench-strtok.c`
- Purpose: Text-table benchmark for `strtok` in hit/fail tokenization patterns.
- Important symbols/configuration: per-iteration sequence `strtok(s1,s2)` then `strtok(NULL,s2)` twice; mixed synthetic haystack/delimiter construction.
- Dependencies: `bench-string.h`, timing macros/stdio path.
- Integration role: Legacy output benchmark for stateful tokenizer API behavior.
- Risks: `strtok` global state and repeated calls can interact with test ordering; non-JSON output complicates automated aggregation.

## FILE: `sources/base-system/glibc/benchtests/bench-timing-type.c`
- Purpose: Prints active timing backend type string.
- Important symbols/configuration: `puts(TIMING_TYPE)`.
- Dependencies: `bench-timing.h`, `stdio.h`.
- Integration role: Sanity utility for benchmark environment metadata.
- Risks: None significant; purely informational.

## FILE: `sources/base-system/glibc/benchtests/bench-timing.h`
- Purpose: Normalizes timing API/macros for benchtests using `hp_timing`.
- Important symbols/configuration: `timing_t`, `TIMING_NOW/DIFF/ACCUM`, `TIMING_PRINT_MEAN`, `TIMING_TYPE="hp_timing"`.
- Dependencies: `<hp-timing.h>` or `<sysdeps/generic/hp-timing.h>`, `stdint.h`.
- Integration role: Shared timing abstraction used across benchmark sources.
- Risks: Hard-coded `TIMING_TYPE` label can mislead if backend semantics change without macro update.

## FILE: `sources/base-system/glibc/benchtests/bench-util.c`
- Purpose: Utility warm-up routine to reduce CPU frequency-scaling noise before timing.
- Important symbols/configuration: `bench_start()`, `dontoptimize` volatile side-effect loop, `START_ITER`.
- Dependencies: macro `START_ITER` from header.
- Integration role: Optional pre-benchmark warmup helper.
- Risks: Warmup cost depends on host/power governor; can still be insufficient or excessive.

## FILE: `sources/base-system/glibc/benchtests/bench-util.h`
- Purpose: Utility macros and declarations for anti-optimization and warmup control.
- Important symbols/configuration: `DO_NOT_OPTIMIZE_OUT(value)`, `attribute_optimize(level)`, `START_ITER`, `bench_start()`.
- Dependencies: GCC/glibc feature macros (`__GNUC_PREREQ`, `__glibc_has_attribute`).
- Integration role: Reusable support primitives for reliable microbenchmark codegen behavior.
- Risks: Inline asm constraints are compiler-specific; portability outside GCC-like compilers is limited.

## FILE: `sources/base-system/glibc/benchtests/bench-wcpcpy.c`
- Purpose: Wide-char benchmark wrapper for `wcpcpy`.
- Important symbols/configuration: `#define WIDE 1`, includes `bench-stpcpy.c`.
- Dependencies: inherited from included `bench-stpcpy.c`.
- Integration role: Reuses narrow benchmark logic for wide API via macro switch.
- Risks: Behavior fully coupled to included source; changes there affect this benchmark implicitly.

## FILE: `sources/base-system/glibc/benchtests/bench-wcpncpy.c`
- Purpose: Wide-char benchmark wrapper for `wcpncpy`.
- Important symbols/configuration: `#define WIDE 1`, includes `bench-stpncpy.c`.
- Dependencies: inherited from included file.
- Integration role: Macro-based reuse of narrow benchmark template.
- Risks: Same include-coupling risk as other wrappers.

## FILE: `sources/base-system/glibc/benchtests/bench-wcrtomb.c`
- Purpose: Benchmarks `wcrtomb` across multiple locales and mixed character sets (1–4 byte encodings, RTL, CJK, emoji).
- Important symbols/configuration: `inputs[] { locale, wchar_t string }`, `NITERS=100000`, records `min/max/mean` JSON.
- Dependencies: `setlocale`, `wcrtomb`, `wchar.h`, `json-lib.h`, `bench-timing.h`, `array_length.h`.
- Integration role: Locale-aware conversion performance coverage beyond basic ASCII paths.
- Risks: No `setlocale` failure check; reuses one `mbstate_t` through loops (stateful-encoding behavior may influence results).

## FILE: `sources/base-system/glibc/benchtests/bench-wcscat.c`
- Purpose: Wide-char wrapper for `wcscat` benchmark.
- Important symbols/configuration: `WIDE=1`, include `bench-strcat.c`.
- Dependencies: inherited from included benchmark.
- Integration role: Enables direct narrow/wide parity in benchmark matrix.
- Risks: Template-coupled coverage.

## FILE: `sources/base-system/glibc/benchtests/bench-wcschr.c`
- Purpose: Wide-char wrapper for `wcschr`.
- Important symbols/configuration: `WIDE=1`, include `bench-strchr.c`.
- Dependencies: inherited.
- Integration role: Reuse of shared benchmark scaffolding.
- Risks: Template-coupled behavior.

## FILE: `sources/base-system/glibc/benchtests/bench-wcschrnul.c`
- Purpose: Wide-char wrapper for `wcschrnul`.
- Important symbols/configuration: `WIDE=1`, include `bench-strchrnul.c`.
- Dependencies: inherited.
- Integration role: Wide variant mapping.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcscmp.c`
- Purpose: Wide-char wrapper for `wcscmp`.
- Important symbols/configuration: `WIDE=1`, include `bench-strcmp.c`.
- Dependencies: inherited.
- Integration role: Wide-char compare coverage with same scenario logic.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcscpy.c`
- Purpose: Wide-char wrapper for `wcscpy`.
- Important symbols/configuration: `WIDE=1`, include `bench-strcpy.c`.
- Dependencies: inherited.
- Integration role: Reused test generation across char widths.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcscspn.c`
- Purpose: Wide-char wrapper for `wcscspn`.
- Important symbols/configuration: `WIDE=1`, include `bench-strcspn.c`.
- Dependencies: inherited.
- Integration role: Wide version of reject-set span benchmark.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcslen.c`
- Purpose: Wide-char wrapper for `wcslen`.
- Important symbols/configuration: `WIDE=1`, include `bench-strlen.c`.
- Dependencies: inherited.
- Integration role: Enables same matrix as `strlen` with wchar semantics.
- Risks: Coverage constraints in template (alignment assumptions) carry over.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsncat.c`
- Purpose: Wide-char wrapper for `wcsncat`.
- Important symbols/configuration: `WIDE=1`, include `bench-strncat.c`.
- Dependencies: inherited.
- Integration role: Mirrors narrow benchmark scenarios for wide API.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsncmp.c`
- Purpose: Wide-char wrapper for `wcsncmp`.
- Important symbols/configuration: `WIDE=1`, include `bench-strncmp.c`.
- Dependencies: inherited.
- Integration role: Reuses page-boundary and alignment stress tests for wide compare.
- Risks: Same correctness/timing tradeoffs as base template.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsncpy.c`
- Purpose: Wide-char wrapper for `wcsncpy`.
- Important symbols/configuration: `WIDE=1`, include `bench-strncpy.c`.
- Dependencies: inherited.
- Integration role: Wide copy/pad benchmark reuse.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsnlen.c`
- Purpose: Wide-char wrapper for `wcsnlen`.
- Important symbols/configuration: `WIDE=1`, `#define __wmemchr wmemchr`, include `bench-strnlen.c`.
- Dependencies: inherited plus macro remap.
- Integration role: Adapts template internals expecting memchr-like symbol.
- Risks: Macro remap correctness depends on included source assumptions.

## FILE: `sources/base-system/glibc/benchtests/bench-wcspbrk.c`
- Purpose: Wide-char wrapper for `wcspbrk`.
- Important symbols/configuration: `WIDE=1`, include `bench-strpbrk.c`.
- Dependencies: inherited.
- Integration role: Wide equivalent of random set-membership search benchmark.
- Risks: Same randomness variance as template.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsrchr.c`
- Purpose: Wide-char wrapper for `wcsrchr`.
- Important symbols/configuration: `WIDE=1`, include `bench-strrchr.c`.
- Dependencies: inherited.
- Integration role: Wide backward-search coverage.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wcsspn.c`
- Purpose: Wide-char wrapper for `wcsspn`.
- Important symbols/configuration: `WIDE=1`, include `bench-strspn.c`.
- Dependencies: inherited.
- Integration role: Wide span benchmark reuse.
- Risks: Template randomness and skip-logic carry over.

## FILE: `sources/base-system/glibc/benchtests/bench-wmemchr.c`
- Purpose: Wide-memory wrapper for `wmemchr`.
- Important symbols/configuration: `WIDE=1`, include `bench-memchr.c`.
- Dependencies: inherited.
- Integration role: Bridges char-template to wchar_t memory scan benchmark.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wmemcmp.c`
- Purpose: Wide-memory wrapper for `wmemcmp`.
- Important symbols/configuration: `WIDE=1`, include `bench-memcmp.c`.
- Dependencies: inherited.
- Integration role: Wide compare benchmark parity.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/bench-wmemset.c`
- Purpose: Wide-memory wrapper for `wmemset`.
- Important symbols/configuration: `WIDE=1`, include `bench-memset.c`.
- Dependencies: inherited.
- Integration role: Wide memory set benchmark parity.
- Risks: Template coupling.

## FILE: `sources/base-system/glibc/benchtests/cbrt-inputs`
- Purpose: Data file of double test inputs for `cbrt` benchmarks.
- Important symbols/configuration: Metadata headers (`## args: double`, `## ret: double`, `## includes: math.h`); large list of hex floating constants.
- Dependencies: Consumed by benchmark tooling that parses this input format.
- Integration role: Provides reproducible workload corpus (comment says random in `[1,8]`).
- Risks: Static corpus may not reflect full real-world distributions; very large files can be costly to diff/review manually.

## FILE: `sources/base-system/glibc/benchtests/cbrtf-inputs`
- Purpose: Data file of float inputs for `cbrtf`.
- Important symbols/configuration: Metadata + named workload (`## name: workload-random-1-8`), many hex float constants.
- Dependencies: Data-driven math benchmark parser.
- Integration role: Reproducible single-precision workload.
- Risks: Distribution fixed to random `[1,8]`; may under-cover denormals/extremes unless supplemented elsewhere.

## FILE: `sources/base-system/glibc/benchtests/cbrtl-inputs`
- Purpose: Data file of long-double inputs for `cbrtl`, spanning very wide exponent range.
- Important symbols/configuration: Metadata (`args/ret/includes`) and many signed hex long-double literals with `l` suffix.
- Dependencies: Data-driven parser supporting long-double literal syntax.
- Integration role: Stress corpus for extended-precision cube-root behavior/performance.
- Risks: Extremely wide range can trigger platform-dependent long-double semantics/perf characteristics.

## FILE: `sources/base-system/glibc/benchtests/ceil-inputs`
- Purpose: Small curated input set for double `ceil` benchmark/tests.
- Important symbols/configuration: Includes zeros, signed fractions, integers, near-integers, and large magnitudes.
- Dependencies: Data-driven math benchmark parser.
- Integration role: Quick sanity/perf points for common rounding boundaries.
- Risks: Very small corpus; limited statistical representativeness.

## FILE: `sources/base-system/glibc/benchtests/ceilf-inputs`
- Purpose: Small curated input set for float `ceilf`.
- Important symbols/configuration: Float-suffixed constants, similar boundary-style coverage as `ceil-inputs`.
- Dependencies: Data-driven math benchmark parser.
- Integration role: Single-precision counterpart for rounding benchmark inputs.
- Risks: Small fixed set; likely for spot checks more than throughput characterization.

## FILE: `sources/base-system/glibc/benchtests/cos-inputs`
- Purpose: Large data corpus for double `cos` benchmarks.
- Important symbols/configuration: Metadata (`args/ret/includes`) plus extensive hex floating-point inputs spanning tiny/huge exponents, positive/negative values, and boundary-like values.
- Dependencies: Data-driven math benchmark parser.
- Integration role: High-diversity workload likely aimed at stressing argument reduction and fast/slow paths.
- Risks: Input-only file gives no expected outputs here; correctness validation must come from benchmark harness/runtime checks elsewhere.

