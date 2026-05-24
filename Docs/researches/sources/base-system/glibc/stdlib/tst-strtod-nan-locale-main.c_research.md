# Research: sources/base-system/glibc/stdlib/tst-strtod-nan-locale-main.c

Source group: `group-002603-d655da871630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdlib/tst-stdc_rotate_left.c`
- **Purpose:** Exhaustive functional test for `stdc_rotate_left_*` typed functions and generic `stdc_rotate_left` macro.
- **Key symbols/config:** `TEST_CASE`, `TEST_CASES_32`, `TEST_CASES_64`; architecture-dependent `unsigned long` branch (`sizeof 0ul < sizeof 0ull`).
- **Dependencies/integration:** Uses `<stdbit.h>`, `support/check.h`, and `support/test-driver.c`; validates modulo-width rotation behavior (e.g., shift 32/64/128 wraps).
- **Risks/study notes:** Very table-driven/manual constants; good at catching regression in bit semantics, but hard to maintain if values are edited by hand.

### `sources/base-system/glibc/stdlib/tst-stdc_rotate_right.c`
- **Purpose:** Mirror test for right-rotation APIs (`stdc_rotate_right_*` and macro).
- **Key symbols/config:** Same macro structure as rotate-left file; expected values correspond to rightward cyclic shifts.
- **Dependencies/integration:** `<stdbit.h>`, `support/check.h`, test-driver harness.
- **Risks/study notes:** Same maintenance risk as left version; valuable as paired oracle to detect direction-specific implementation mistakes.

### `sources/base-system/glibc/stdlib/tst-stdc_trailing_ones.c`
- **Purpose:** Validates trailing-ones count APIs across integer widths.
- **Key symbols/config:** `inputs[]` of `struct stdbit_test`; `TEST_STDBIT_UI_TOPLEVEL` and `TEST_STDBIT_UI`.
- **Dependencies/integration:** Pulls shared logic from `tst-stdbit.h`; harness via `support/test-driver.c`.
- **Risks/study notes:** Width-specific expectations (8/16/32/64) are explicit; review sentinel values like all-ones and zero first.

### `sources/base-system/glibc/stdlib/tst-stdc_trailing_zeros.c`
- **Purpose:** Tests trailing-zero count behavior, including edge case for zero input.
- **Key symbols/config:** Same `stdbit_test` table pattern; zero maps to bit width per type.
- **Dependencies/integration:** Shared `tst-stdbit.h` macros, glibc test harness.
- **Risks/study notes:** Good coverage of powers-of-two and mixed-bit patterns; ensure under-review code follows C23/stdbit zero semantics.

### `sources/base-system/glibc/stdlib/tst-strfmon_l.c`
- **Purpose:** Tests `strfmon_l` locale isolation and correctness across multiple locales and sign/grouping variants.
- **Key symbols/config:** `init_loc`, `test_one`, `test_pair`; locale datasets (`en_US`, `de_DE`, `tg_TJ`, `hr_HR`, `hi_IN`, `el_GR`).
- **Dependencies/integration:** `newlocale`, `setlocale`, `freelocale`, `strfmon_l`; uses `test-skeleton.c` style harness.
- **Risks/study notes:** Locale-data dependent (requires locales installed). Unicode spacing/currency symbols are intentional and fragile if locale definitions change.

### `sources/base-system/glibc/stdlib/tst-strfrom-locale.c`
- **Purpose:** Verifies `strfrom*` formatting under locales with decimal comma/locale rules.
- **Key symbols/config:** Test tables `tests`, `stest`, `htest`; generated per-type tests via `GEN_TEST_STRTOD_FOREACH(TEST_STRFROM)`.
- **Dependencies/integration:** Includes shared `tst-strfrom.h`; runs in `de_DE.UTF-8`, `tr_TR.ISO-8859-9`, `tr_TR.UTF-8`.
- **Risks/study notes:** Expected strings intentionally use comma decimal separator; locale availability can gate test execution.

### `sources/base-system/glibc/stdlib/tst-strfrom.c`
- **Purpose:** Baseline `strfrom*` tests in dot-decimal locales.
- **Key symbols/config:** Same generated framework as locale variant; expected outputs use `.` separators.
- **Dependencies/integration:** `tst-strfrom.h`; locales `C`, `en_US.ISO-8859-1`, `en_US.UTF-8`.
- **Risks/study notes:** Pairs with locale version to isolate locale-driven vs algorithmic formatting issues.

### `sources/base-system/glibc/stdlib/tst-strfrom.h`
- **Purpose:** Shared macro framework generating `strfromf/strfromd/strfroml` and `_FloatN/_FloatNx` tests.
- **Key symbols/config:** `struct test_input`, `TEST`, `HTEST`, `TEST_STRFROM`, `GEN_TEST_STRTOD_FOREACH`.
- **Dependencies/integration:** Relies on `tst-strtod.h` feature macros and type iteration.
- **Risks/study notes:** Heavy macro metaprogramming; debugging failures usually requires expanding generated functions for a concrete `FSUF`.

### `sources/base-system/glibc/stdlib/tst-strtod-nan-locale-main.c`
- **Purpose:** Regression test for bug 19266: `strtod`-family should parse `NAN(<ASCII letter>)` reliably in Turkish locales.
- **Key symbols/config:** `TEST_STRTOD` macro-generated per-type parser check; loops `A..Z` and `a..z`.
- **Dependencies/integration:** Uses `tst-strtod.h` type iteration and `setlocale`.
- **Risks/study notes:** Locale-sensitive character classification is the core risk; this file is reusable core for narrow/wide variants.

### `sources/base-system/glibc/stdlib/tst-strtod-nan-locale.c`
- **Purpose:** Narrow-string instantiation of `tst-strtod-nan-locale-main.c`.
- **Key symbols/config:** Defines `CHAR`, `SFMT`, `FNPFX`, `L_`.
- **Dependencies/integration:** Includes main template C file directly.
- **Risks/study notes:** Thin wrapper; behavior entirely driven by shared main template and macros.

### `sources/base-system/glibc/stdlib/tst-strtod-nan-sign-main.c`
- **Purpose:** Regression test for bug 23007: signed NaN parsing must preserve sign bit (`nan` vs `-nan`).
- **Key symbols/config:** For each float type, parse both strings and verify `copysign(..., val)` result.
- **Dependencies/integration:** `tst-strtod.h`, `support/check.h`, generated multi-type runner.
- **Risks/study notes:** Focuses on sign semantics only, not payload details.

### `sources/base-system/glibc/stdlib/tst-strtod-nan-sign.c`
- **Purpose:** Narrow-string wrapper for NaN sign tests.
- **Key symbols/config:** `FNPFX strto`, `L_(C) C`.
- **Dependencies/integration:** Includes shared `tst-strtod-nan-sign-main.c`.
- **Risks/study notes:** No standalone logic; compile-time macro correctness is the only moving part.

### `sources/base-system/glibc/stdlib/tst-strtod-overflow.c`
- **Purpose:** Stress test against integer/buffer overflow in decimal exponent handling.
- **Key symbols/config:** Massive input (`SIZE 214748364`, suffix `e-2147483649`) built with `support_blob_repeat_allocate`.
- **Dependencies/integration:** `support/blob_repeat.h`, `support/test-driver.h`, `strtod`.
- **Risks/study notes:** Memory-heavy; gracefully returns `EXIT_UNSUPPORTED` on allocation failure; checks result is `0`.

### `sources/base-system/glibc/stdlib/tst-strtod-round-skeleton.c`
- **Purpose:** Core rounding/exception conformance framework for `strtod`-family across float types and rounding modes.
- **Key symbols/config:** Type-format selectors (`CHOOSE_*`), generated `TEST(...)` structure layout, `GEN_ONE_TEST`, fenv/errno checks.
- **Dependencies/integration:** Consumes generated `tst-strtod-round-data.h`; depends on `tininess.h`, `math-tests.h`, `tst-strtod.h`.
- **Risks/study notes:** High macro complexity; architecture-dependent long-double handling is central (including IBM long double special-case).

### `sources/base-system/glibc/stdlib/tst-strtod-round.c`
- **Purpose:** `char`/`strto*` shim instantiating the round-skeleton tests.
- **Key symbols/config:** Defines `L_`, `FNPFX`, `CHAR`, `STRM`.
- **Dependencies/integration:** Includes `tst-strtod-round-skeleton.c`.
- **Risks/study notes:** Simple adapter; useful reference for creating wide-char equivalent tests.

### `sources/base-system/glibc/stdlib/tst-strtod-underflow.c`
- **Purpose:** Validates underflow signaling/`errno` behavior under different rounding modes and tininess-detection policies.
- **Key symbols/config:** `enum underflow_case`, `expect_underflow`, per-type strings chosen by format macros.
- **Dependencies/integration:** `fenv`, `tininess.h`, `tst-strtod.h`; checks FE_UNDERFLOW support at runtime.
- **Risks/study notes:** Distinguishes compile-time vs runtime underflow exception availability; expected behavior differs when tininess is before vs after rounding.

### `sources/base-system/glibc/stdlib/tst-strtod.c`
- **Purpose:** Legacy/broad sanity tests for `strtod`/`strtof`/`strtold`, including hex floats, infinities, subnormals, and sign of `-0`.
- **Key symbols/config:** `tests[]` table with expected value, leftover char, errno; extra cross-checks with `sscanf` and precision literals.
- **Dependencies/integration:** Uses `support/test-driver.c`; standard libc conversion APIs.
- **Risks/study notes:** Mixes many concerns in one file; good smoke test but not minimal for pinpointing failures.

### `sources/base-system/glibc/stdlib/tst-strtod.h`
- **Purpose:** Shared meta-macros for iterating `strtod/strfrom` tests over standard and optional `_FloatN/_FloatNx` types.
- **Key symbols/config:** `GEN_TEST_STRTOD_FOREACH`, `STRTOD_TEST_FOREACH`, `IF_FLOAT*` feature gates.
- **Dependencies/integration:** includes `<bits/floatn.h>`; consumed by many `tst-strtod*` and `tst-strfrom*` files.
- **Risks/study notes:** Crucial integration layer; ABI-distinct handling and feature macros decide which tests exist per target.

### `sources/base-system/glibc/stdlib/tst-strtod1i.c`
- **Purpose:** Tests internal grouped-parsing interfaces (`__strto*_internal`) for locale thousands-separator behavior.
- **Key symbols/config:** Disables non-distinct ABI float variants; locale cases in `de_DE.UTF-8`.
- **Dependencies/integration:** `tst-strtod.h` macros generate per-type tests for internal symbols.
- **Risks/study notes:** Internal-interface specific; can break with ABI/export policy changes, not just parser logic.

### `sources/base-system/glibc/stdlib/tst-strtod2.c`
- **Purpose:** Parser edge-case tests around malformed exponent/prefix forms, whitespace-only inputs, and INF/NAN token boundaries.
- **Key symbols/config:** Per-type table `tests_strto*` with expected numeric result and end-pointer offset.
- **Dependencies/integration:** Uses generated per-type functions via `tst-strtod.h`.
- **Risks/study notes:** End-pointer correctness is primary; many tests verify partial-parse behavior, not only value.

### `sources/base-system/glibc/stdlib/tst-strtod3.c`
- **Purpose:** Internal grouped-parse behavior test for inputs with commas in `en_US.ISO-8859-1`.
- **Key symbols/config:** Calls `__strto*_internal(..., group=1)` and validates residual suffix plus numeric result.
- **Dependencies/integration:** internal API + `tst-strtod.h`; disables non-distinct float ABI variants.
- **Risks/study notes:** Locale and grouping semantics are subtle; intended to catch wrong parser termination around separators.

### `sources/base-system/glibc/stdlib/tst-strtod4.c`
- **Purpose:** Internal grouped parser tests for UTF-8 narrow no-break spaces (Czech locale), including bug 30964 regression.
- **Key symbols/config:** `NNBSP` constant, `__strto*_internal(...,1)`.
- **Dependencies/integration:** locale `cs_CZ.UTF-8`, shared per-type generation.
- **Risks/study notes:** UTF-8 separator handling and repeated separator rejection are key behaviors.

### `sources/base-system/glibc/stdlib/tst-strtod5.c`
- **Purpose:** Public `strto*` tests in decimal-comma locale, emphasizing signed zero preservation.
- **Key symbols/config:** Inputs include `-0`, `-0,0`, huge negative exponents; verifies both value and sign via `copysign`.
- **Dependencies/integration:** locale `cs_CZ.UTF-8`, `tst-strtod.h`.
- **Risks/study notes:** Sign-of-zero correctness is easy to regress in parser normalization paths.

### `sources/base-system/glibc/stdlib/tst-strtod5i.c`
- **Purpose:** Internal-interface counterpart to `tst-strtod5.c`, with explicit grouping-flag variants.
- **Key symbols/config:** table includes `group` field; tests with/without grouping and NNBSP-grouped zeros.
- **Dependencies/integration:** `__strto*_internal`, `cs_CZ.UTF-8`, `tst-strtod.h`.
- **Risks/study notes:** Combines decimal comma + grouping + negative zero; broad internal-path coverage.

### `sources/base-system/glibc/stdlib/tst-strtod6.c`
- **Purpose:** Ensures NaN payload forms parse to quiet NaN and correct end pointer.
- **Key symbols/config:** checks `isnan`, `!issignaling`, `endp == "something"` for several `NaN(...)` payloads.
- **Dependencies/integration:** generated per-type tests from `tst-strtod.h`.
- **Risks/study notes:** Payload parsing edge cases include very large integers; test avoids payload-bit specifics.

### `sources/base-system/glibc/stdlib/tst-strtol-binary-c11.c`
- **Purpose:** Configuration wrapper testing binary literal parsing behavior in C11 mode without C23 extensions.
- **Key symbols/config:** `TEST_C23=0`, `TEST_Q=0`, `TEST_LOCALE=0`.
- **Dependencies/integration:** Includes shared `tst-strtol-binary-main.c`.
- **Risks/study notes:** Confirms legacy behavior (no C23 binary support expectations).

### `sources/base-system/glibc/stdlib/tst-strtol-binary-c23.c`
- **Purpose:** Wrapper enabling C23 integer parsing semantics for binary prefixes.
- **Key symbols/config:** `_ISOC23_SOURCE`, `TEST_C23=1`, no q/locale variants.
- **Dependencies/integration:** Shared main template.
- **Risks/study notes:** Toolchain mode compatibility is explicit concern (comment about older GCC standards support).

### `sources/base-system/glibc/stdlib/tst-strtol-binary-gnu11.c`
- **Purpose:** Tests old GNU-extension entry points with C23 strtol features forced off.
- **Key symbols/config:** forces `__GLIBC_USE_C23_STRTOL 0`; `TEST_Q=1`, `TEST_LOCALE=1`.
- **Dependencies/integration:** Uses `features.h`, shared binary-main template.
- **Risks/study notes:** Symbol-version/feature-macro interplay is the test’s core integration target.

### `sources/base-system/glibc/stdlib/tst-strtol-binary-gnu23.c`
- **Purpose:** GNU-extension + C23-enabled binary integer parsing tests.
- **Key symbols/config:** `TEST_C23=1`, `TEST_Q=1`, `TEST_LOCALE=1`.
- **Dependencies/integration:** Shared binary-main template across all entry points.
- **Risks/study notes:** Confirms behavior consistency across `strto*`, `strtoq/uq`, and locale-suffixed variants.

### `sources/base-system/glibc/stdlib/tst-strtol-binary-main.c`
- **Purpose:** Main logic for binary-prefix (`0b`/`0B`) coverage across signed/unsigned/integer-width APIs and locales.
- **Key symbols/config:** `CHECK_RES` differs expectations based on `TEST_C23`; `one_check` exercises many functions and bases `0`/`2`.
- **Dependencies/integration:** `support/check.h`; optionally `xnewlocale` for `_l` variants.
- **Risks/study notes:** Critical behavior split is “C23 accepted” vs “legacy parse stops after initial 0/−0”.

### `sources/base-system/glibc/stdlib/tst-strtol-locale-main.c`
- **Purpose:** Regression test for bug 19242: ASCII letter digits in base-36 parsing must be locale-independent (Turkish locales included).
- **Key symbols/config:** `TEST` macro validates value and full parse for `A..Z`/`a..z`.
- **Dependencies/integration:** `setlocale`, macro-selected parser prefix.
- **Risks/study notes:** Locale case-mapping pitfalls are primary risk.

### `sources/base-system/glibc/stdlib/tst-strtol-locale.c`
- **Purpose:** Narrow-string wrapper for `tst-strtol-locale-main.c`.
- **Key symbols/config:** `CHAR char`, `FNPFX strto`.
- **Dependencies/integration:** Includes shared main template.
- **Risks/study notes:** No extra logic; only macro wiring.

### `sources/base-system/glibc/stdlib/tst-strtol.c`
- **Purpose:** Very large legacy conformance matrix for `strtol`/`strtoul`: bases, prefixes, overflows, and endpoint/errno handling.
- **Key symbols/config:** giant `tests[]` table split into signed and unsigned portions; architecture branch on `LONG_MAX`.
- **Dependencies/integration:** standard libc conversion APIs; `test-skeleton.c` harness.
- **Risks/study notes:** High-value regression suite but dense/manual data makes edits error-prone.

### `sources/base-system/glibc/stdlib/tst-strtoll.c`
- **Purpose:** `strtoll`/`strtoull` counterpart to `tst-strtol.c` with 64-bit focus and similar coverage style.
- **Key symbols/config:** large table with overflow thresholds around `LLONG_MAX/MIN` and base-2..36 representations.
- **Dependencies/integration:** uses libc APIs and `test-skeleton.c`.
- **Risks/study notes:** Includes historical special-case (`99000000001`) and extensive boundary vectors; good for parser cutoff logic.

### `sources/base-system/glibc/stdlib/tst-swapcontext1.c`
- **Purpose:** Exercises repeated `makecontext`/`swapcontext` interaction across two contexts and nested helper calls.
- **Key symbols/config:** `uctx_main/func1/func2`, color-coded traces, optimization barriers on functions.
- **Dependencies/integration:** `<ucontext.h>` API family.
- **Risks/study notes:** Infinite loops in worker contexts rely on main-loop scheduling; mostly behavioral/runtime sanity check.

### `sources/base-system/glibc/stdlib/tst-swapcontext2.c`
- **Purpose:** Verifies `setjmp/longjmp` correctness across user contexts.
- **Key symbols/config:** `jmp_buf`, `setjmp` in one context and `longjmp` from another; stack placement based on `_STACK_GROWS_DOWN`.
- **Dependencies/integration:** `ucontext`, `setjmp`, `stackinfo.h`.
- **Risks/study notes:** Sensitive to stack-direction assumptions and `_longjmp_chk` safety heuristics.

### `sources/base-system/glibc/stdlib/tst-system.c`
- **Purpose:** Comprehensive `system()` behavior test: normal execution, error paths, signals, shell executable state, SIGCHLD masking, RLIMIT_NPROC failure.
- **Key symbols/config:** `call_system`, subprocess capture helpers, temp PATH with max-name cases, thread-based SIGCHLD checks.
- **Dependencies/integration:** Extensive glibc support libs (`capture_subprocess`, `xthread`, `xunistd`, temp files, checks).
- **Risks/study notes:** Environment-dependent branches (root/nobody, shell permissions, resource limits); strong integration coverage.

### `sources/base-system/glibc/stdlib/tst-thread-quick_exit.cc`
- **Purpose:** Regression for bug 20198: `quick_exit` must not run thread-local C++ destructors.
- **Key symbols/config:** `thread_local A` with destructor `abort()`, worker thread calls `quick_exit(0)`.
- **Dependencies/integration:** pthread + C++ TLS/destructor runtime.
- **Risks/study notes:** Pass condition is process quick-exit before destructor invocation; any destructor call aborts immediately.

### `sources/base-system/glibc/stdlib/tst-tininess.c`
- **Purpose:** Validates `tininess.h` compile-time policy (`TININESS_AFTER_ROUNDING`) against runtime underflow behavior.
- **Key symbols/config:** carefully chosen float multiply near boundary; FE_UNDERFLOW probing.
- **Dependencies/integration:** `fenv`, `tininess.h`.
- **Risks/study notes:** Skips meaningful checks if underflow exceptions unsupported at runtime/compile time.

### `sources/base-system/glibc/stdlib/tst-tls-atexit-lib.c`
- **Purpose:** Helper DSO registering TLS destructor via `__cxa_thread_atexit_impl`.
- **Key symbols/config:** thread-local `A b`; `A_dtor` mutates object; `reg_dtor` exports registration entry point.
- **Dependencies/integration:** used by main TLS-atexit tests through `dlopen`/`dlsym`.
- **Risks/study notes:** Minimal logic; correctness depends on loader/lifetime behavior tested externally.

### `sources/base-system/glibc/stdlib/tst-tls-atexit-nodelete.c`
- **Purpose:** Variant config for TLS-atexit test with `RTLD_NODELETE` expectation.
- **Key symbols/config:** `NO_DELETE=1`, `H2_RTLD_FLAGS`, `LOADED_IS_GOOD true`.
- **Dependencies/integration:** Includes shared `tst-tls-atexit.c`.
- **Risks/study notes:** Pure policy wrapper; verifies persistent mapping when NODELETE handle is involved.

### `sources/base-system/glibc/stdlib/tst-tls-atexit.c`
- **Purpose:** Ensures DSOs with pending TLS destructors are not unloaded too early; covers normal and NODELETE modes.
- **Key symbols/config:** `is_loaded` scans `_r_debug.r_map`; `spawn_thread`; `reg_dtor_and_close`.
- **Dependencies/integration:** `xdlopen/xdlsym/xdlclose`, pthread, loader internals (`link_map`).
- **Risks/study notes:** Relies on dynamic linker map behavior and test DSO naming; high integration/regression value for loader lifecycle.

### `sources/base-system/glibc/stdlib/tst-uabs.c`
- **Purpose:** Basic correctness checks for new unsigned-absolute API `uabs(int)`.
- **Key symbols/config:** explicit boundary checks (`INT_MIN` -> `INT_MAX+1`) plus stepped loops (`LARGE_PRIME` stride).
- **Dependencies/integration:** `support/check.h`, libc `uabs`.
- **Risks/study notes:** Loop sampling is not exhaustive but catches broad sign/overflow behavior.

### `sources/base-system/glibc/stdlib/tst-uimaxabs.c`
- **Purpose:** Tests compat symbol `uimaxabs` (GLIBC_2_42) behavior.
- **Key symbols/config:** `compat_symbol_reference`, wide-range sampled checks across `intmax_t`.
- **Dependencies/integration:** `shlib-compat.h`, `support/check.h`.
- **Risks/study notes:** Confirms ABI-compat symbol still maps to expected semantics.

### `sources/base-system/glibc/stdlib/tst-ulabs.c`
- **Purpose:** Validates `ulabs(long)` including `LONG_MIN` unsigned magnitude conversion.
- **Key symbols/config:** boundary + sampled loops for long and int ranges.
- **Dependencies/integration:** check framework + libc function.
- **Risks/study notes:** Architecture width differences influence loop ranges; tests are adaptive by types used.

### `sources/base-system/glibc/stdlib/tst-ullabs.c`
- **Purpose:** Tests `ullabs(long long)` correctness, including boundary and selected bit-pattern cases.
- **Key symbols/config:** explicit constants around 32-bit halves and sign boundaries.
- **Dependencies/integration:** support checks, libc `ullabs`.
- **Risks/study notes:** Includes nontrivial hex pattern assertions useful for catching implementation that mishandles two’s-complement edge behavior.

### `sources/base-system/glibc/stdlib/tst-umaxabs.c`
- **Purpose:** Tests `umaxabs(intmax_t)` generic unsigned absolute.
- **Key symbols/config:** similar to `uimaxabs` but main symbol path.
- **Dependencies/integration:** `inttypes.h`, `support/check.h`.
- **Risks/study notes:** Sampled-range strategy; complements targeted min/max assertions.

### `sources/base-system/glibc/stdlib/tst-unsetenv1.c`
- **Purpose:** Minimal regression: `unsetenv` after `clearenv` should be harmless.
- **Key symbols/config:** just `clearenv(); unsetenv("FOO");`.
- **Dependencies/integration:** `test-skeleton.c`.
- **Risks/study notes:** Tiny smoke test for no-crash/no-error path.

### `sources/base-system/glibc/stdlib/tst-width-stdint.c`
- **Purpose:** Verifies C integer width macros in `<stdint.h>` and related typedef widths.
- **Key symbols/config:** `CHECK_WIDTH` macro checks top bit position via shifts; many `#ifndef ... #error` guards.
- **Dependencies/integration:** `<stdint.h>`, `<signal.h>`, `<wchar.h>`.
- **Risks/study notes:** Compile-time macro presence and runtime width consistency both covered; failures indicate header definition bugs.

### `sources/base-system/glibc/stdlib/tst-width.c`
- **Purpose:** Similar width verification for fundamental C integer types and `limits.h` width macros.
- **Key symbols/config:** same `CHECK_WIDTH` strategy; checks `CHAR_WIDTH` through `ULLONG_WIDTH`.
- **Dependencies/integration:** `<limits.h>`.
- **Risks/study notes:** Good early indicator for toolchain/headers mismatch on architecture ports.

### `sources/base-system/glibc/stdlib/tst-xpg-basename.c`
- **Purpose:** Tests `__xpg_basename` against XPG behavior for null/empty/slashed paths.
- **Key symbols/config:** static test table with expected output strings.
- **Dependencies/integration:** calls internal symbol from `<libgen.h>`.
- **Risks/study notes:** Ensures corner-case compatibility (`NULL`/`""` -> `"."`, root path behavior).

### `sources/base-system/glibc/stdlib/uabs.c`
- **Purpose:** Implementation of `uabs(int)` returning unsigned magnitude without signed overflow UB.
- **Key symbols/config:** cast to `unsigned int j = i; return i < 0 ? -j : i;`.
- **Dependencies/integration:** exported libc stdlib API.
- **Risks/study notes:** Two’s-complement arithmetic assumption is deliberate for unsigned negation semantics; avoids `-INT_MIN` UB.

### `sources/base-system/glibc/stdlib/ucontext.h`
- **Purpose:** Public declarations for System V user-context APIs.
- **Key symbols/config:** prototypes for `getcontext`, `setcontext`, `swapcontext`, `makecontext`; includes machine `sys/ucontext.h`.
- **Dependencies/integration:** uses glibc visibility/throw macros and `__INDIRECT_RETURN` for control-flow annotations.
- **Risks/study notes:** ABI header surface; changes affect all user-context consumers and tests like `tst-swapcontext*`.

### `sources/base-system/glibc/stdlib/ulabs.c`
- **Purpose:** Implementation of `ulabs(long)` plus aliasing/version-compat glue.
- **Key symbols/config:** unsigned-negation pattern; `weak_alias (ulabs, umaxabs)` when `ULONG_MAX != UINT_MAX`; compat symbol for `uimaxabs`.
- **Dependencies/integration:** `shlib-compat.h` and symbol-version machinery.
- **Risks/study notes:** Integration risk is ABI alias/version correctness, not arithmetic core.

### `sources/base-system/glibc/stdlib/ullabs.c`
- **Purpose:** Implementation of `ullabs(long long)` with alias/version glue variant.
- **Key symbols/config:** alias to `umaxabs` when `ULONG_MAX == UINT_MAX`; compat export for `uimaxabs`.
- **Dependencies/integration:** same shlib-compat mechanisms as `ulabs.c`.
- **Risks/study notes:** Conditional aliasing differs by data model; symbol mapping should be verified on multiple ABIs.

### `sources/base-system/glibc/stdlib/wcstombs.c`
- **Purpose:** Wrapper implementation of `wcstombs` via restartable converter.
- **Key symbols/config:** initializes local `mbstate_t` to zero and calls `__wcsrtombs`.
- **Dependencies/integration:** ties legacy interface to restartable conversion core.
- **Risks/study notes:** Stateless wrapper; correctness mainly depends on `__wcsrtombs` and locale state model.

### `sources/base-system/glibc/stdlib/wctomb.c`
- **Purpose:** Legacy `wctomb` implementation using shared global conversion state.
- **Key symbols/config:** hidden global `__wctomb_state`; `s==NULL` resets state and reports whether encoding is stateful via gconv metadata.
- **Dependencies/integration:** `__wcrtomb`, `wcsmbsload` conversion tables, locale data.
- **Risks/study notes:** Interface is intentionally discouraged (shared global state, thread-unsafety concerns vs restartable APIs).

### `sources/base-system/glibc/stdlib/xpg_basename.c`
- **Purpose:** Internal implementation of XPG `basename` semantics.
- **Key symbols/config:** handles `NULL`/empty -> `"."`, trims trailing slashes, special-cases all-slash path.
- **Dependencies/integration:** used by basename tests and likely exported compat path routines.
- **Risks/study notes:** In-place mutation (`*p = '\0'`) is required by spec style; callers must pass writable buffers when needed.

