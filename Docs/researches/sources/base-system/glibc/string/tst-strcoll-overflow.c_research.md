# Research: sources/base-system/glibc/string/tst-strcoll-overflow.c

Source group: `group-002608-110e9e3ef48d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/string/test-strnlen.c`
- **Purpose:** Multi-impl correctness/stress test for `strnlen`/`wcsnlen`, including default C fallback implementations.
- **Important symbols/config:** `WIDE` switch, `IMPL(...)`, `FOR_EACH_IMPL`, `do_overflow_tests`, `do_page_tests`, `do_page_2_tests`; synthetic inclusion of `string/strnlen.c` or `wcsmbs/wcsnlen.c` as `__*default`.
- **Dependencies:** `test-string.h` harness, page-guarded buffers (`buf1`, `buf2`, `page_size`), `support/test-driver.c`.
- **Integration role:** Validates optimized arch-specific implementations against shared behavior under alignment, page-boundary, and near-`SIZE_MAX` lengths.
- **Risks:** Heavy fuzz/overflow loops can be slow; assumptions around page protection behavior are central.
- **Study notes:** Good reference for boundary-safe scan design and avoiding reads past `maxlen`.

### `sources/base-system/glibc/string/test-strpbrk.c`
- **Purpose:** Correctness/perf-style coverage for `strpbrk`/`wcspbrk`.
- **Important symbols/config:** `STRPBRK_RESULT`, `SIMPLE_STRPBRK` naive oracle, randomized reject-set and haystack generation.
- **Dependencies:** `test-string.h`, random test infra, `IMPL` dispatch.
- **Integration role:** Confirms first-match semantics across alignments and varied reject alphabets.
- **Risks:** Randomized construction must avoid accidental early matches; test explicitly corrects for this.
- **Study notes:** Useful example of creating constrained random inputs with deterministic expected result.

### `sources/base-system/glibc/string/test-strrchr.c`
- **Purpose:** Tests `strrchr`/`wcsrchr`, including generic default implementation path.
- **Important symbols/config:** Includes default `strrchr.c` (and helpers for narrow), `seek_char` coverage including `'\0'`, random alignment up to 63 bytes for narrow case.
- **Dependencies:** `test-string.h`, optional inclusion of `strlen.c`/`memrchr.c`.
- **Integration role:** Ensures “last occurrence” behavior and null-terminator handling across optimized variants.
- **Risks:** Backward-search implementations are sensitive to alignment prologues and signed char handling.
- **Study notes:** Highlights why char-search tests must include `c==0` and long alignment matrixes.

### `sources/base-system/glibc/string/test-strspn.c`
- **Purpose:** Verification of `strspn`/`wcsspn` behavior via directed + random tests.
- **Important symbols/config:** `SIMPLE_STRSPN` oracle, randomized accept-set generation, expected result `min(pos,len)` in fuzz path.
- **Dependencies:** `test-string.h`, `STRCHR` helper for membership checks.
- **Integration role:** Validates prefix-span logic and stopping conditions.
- **Risks:** Empty accept-set handling is critical and covered.
- **Study notes:** Complements `strpbrk` tests by validating dual “prefix-only” semantics.

### `sources/base-system/glibc/string/test-strstr.c`
- **Purpose:** Deep regression/correctness suite for `strstr`/`wcsstr`, plus C reference implementation (`c_strstr`/`c_wcsstr`).
- **Important symbols/config:** `simple_strstr` oracle, targeted regressions `pr23637`, `pr23865`, page-crossing checks (`check2`), periodic-needle false-positive checks (`check3`).
- **Dependencies:** Local inclusion of `strstr.c`/`wcsstr.c`, `test-string.h`, allocator helpers.
- **Integration role:** Guards both correctness and algorithmic complexity of substring search implementations.
- **Risks:** Large `1,000,000`-length cases are expensive; page-boundary tests detect overread bugs.
- **Study notes:** Strong catalog of historical bug-trigger inputs for substring algorithms.

### `sources/base-system/glibc/string/testcopy.c`
- **Purpose:** Focused overlap and clobber test for `memmove`.
- **Important symbols/config:** Iterates `size`, `src_off`, `dst_off`; records guard bytes around destination.
- **Dependencies:** `xmalloc` from support library, `support/test-driver.c`.
- **Integration role:** Exhaustive small-range behavioral validator for overlap correctness.
- **Risks:** `abort()` on first mismatch gives minimal diagnostics.
- **Study notes:** Compact model for destination-neighborhood integrity checking.

### `sources/base-system/glibc/string/tester.c`
- **Purpose:** Broad legacy regression suite covering many string/memory APIs in one binary.
- **Important symbols/config:** `check`/`equal` framework, numerous function-specific tests, warning suppressions for fortify/diagnostics, optional inline-disable via `DO_STRING_INLINES`.
- **Dependencies:** libc headers, `libc-diag.h`, many libc entry points.
- **Integration role:** Baseline behavioral compatibility guard across classic APIs.
- **Risks:** Monolithic test can be harder to triage; locale-dependent pieces assume C locale where stated.
- **Study notes:** Valuable for expected edge semantics and historical API behavior guarantees.

### `sources/base-system/glibc/string/tst-bswap.c`
- **Purpose:** Verifies `bswap_16/32/64` for constant and non-constant inputs.
- **Important symbols/config:** `wash()` forces runtime path to avoid full constant folding.
- **Dependencies:** `<byteswap.h>`, support test driver.
- **Integration role:** Sanity check for byte-swap macros/functions across compile-time/runtime use.
- **Risks:** Minimal coverage (single pattern per width).
- **Study notes:** Demonstrates testing macro behavior under optimizer influence.

### `sources/base-system/glibc/string/tst-cmp.c`
- **Purpose:** Alignment/padding robustness test for compare family (`strcmp`, `strcasecmp`, `strncmp`, `strncasecmp` variants).
- **Important symbols/config:** multiple wrapper functions (`*_64`, `*_max`, terminator/no-terminator), exhaustive loops over alignments/pad bytes/string pairs.
- **Dependencies:** `memalign`, `libc-diag.h`, case-insensitive compares.
- **Integration role:** Regression for misalignment/padding sensitivity and bug 20327-class issues.
- **Risks:** Assumes lexical ordering implied by `strings[]` index differences.
- **Study notes:** Good template for cross-product fuzzing of alignment + padding contamination.

### `sources/base-system/glibc/string/tst-const.c`
- **Purpose:** Compile-time type correctness test for const-generic `<string.h>` macros.
- **Important symbols/config:** `CHECK_TYPE` using `_Generic` + `_Static_assert`; includes null-pointer call forms and function-pointer form `(memchr)` etc.
- **Dependencies:** `<string.h>`, `<libc-diag.h>`.
- **Integration role:** Ensures API macros preserve constness and expected result pointer types.
- **Risks:** Pure compile-time; no runtime behavior coverage.
- **Study notes:** Strong reference for validating C11 generic macro type contracts.

### `sources/base-system/glibc/string/tst-endian.c`
- **Purpose:** Validates `htobe*`, `htole*`, `be*toh`, `le*toh` round-trips and byte-order expectations.
- **Important symbols/config:** iterative pseudo-random growth loop, endian-conditional expected values via `__BYTE_ORDER`.
- **Dependencies:** `<endian.h>`, `<byteswap.h>`, diagnostics suppression for tautological compare on native-endian no-op macros.
- **Integration role:** Confirms endian conversion macros are consistent across widths.
- **Risks:** Macro identities may trigger compiler warnings; handled explicitly.
- **Study notes:** Shows portable test pattern for host/network-style conversion macros.

### `sources/base-system/glibc/string/tst-inlcall.c`
- **Purpose:** Ensures inline string functions are callable and semantically correct when `__USE_STRING_INLINES` is enabled.
- **Important symbols/config:** Direct increment-side-effect call patterns (`cp++`, `ch++`) to catch macro/inlining evaluation bugs.
- **Dependencies:** standard string APIs, support test driver.
- **Integration role:** Validates inline wrappers don’t alter observable semantics.
- **Risks:** Narrow scope; only a few APIs touched.
- **Study notes:** Good for sequence-point/argument-evaluation regression checks.

### `sources/base-system/glibc/string/tst-memmove-overflow.c`
- **Purpose:** Regression for bug 25620 (signed comparison/overflow behavior in huge `memmove`).
- **Important symbols/config:** 2 GiB+ mapping via `support_blob_repeat_allocate_shared`, selective private remaps, deterministic `expected_value`.
- **Dependencies:** `test-string.h`, `support/blob_repeat.h`, `xmmap`, `TEST_COMPARE_BLOB`, page-size checks.
- **Integration role:** High-stakes correctness test for very large moves and overflow-prone arithmetic.
- **Risks:** Memory pressure and platform limits; may be unsupported on constrained systems.
- **Study notes:** Advanced technique: combine shared repeated mapping + small private windows for massive logical regions.

### `sources/base-system/glibc/string/tst-strcoll-overflow.c`
- **Purpose:** Verifies `strcoll` does not crash/overflow on enormous input (`SIZE = 0x40000000`).
- **Important symbols/config:** locale set to `en_GB.UTF-8`; unsupported exit if allocation fails.
- **Dependencies:** locale APIs, support check/test-driver.
- **Integration role:** Guards collation path against integer/buffer overflow.
- **Risks:** Very long runtime and large memory demand; explicitly timeout-bound.
- **Study notes:** Focuses on robustness (no crash), not detailed ordering semantics.

### `sources/base-system/glibc/string/tst-strerror-fail.c`
- **Purpose:** Regression for bug 30555: `strerror`/`strerror_l` must not return `NULL` on allocation failure.
- **Important symbols/config:** interposed `malloc`, `fail_malloc` switch, subprocess isolation for clean state.
- **Dependencies:** `xdlsym(RTLD_NEXT, "malloc")`, locale APIs, support isolate helpers.
- **Integration role:** Validates fallback string path under internal allocation failure.
- **Risks:** Relies on symbol interposition behavior; subprocess isolation mitigates side effects.
- **Study notes:** Good pattern for deterministic fault-injection of allocator failures.

### `sources/base-system/glibc/string/tst-strerror.c`
- **Purpose:** Functional test for `strerror`, `strerror_r`, `strerror_l` in C and `pt_BR.UTF-8` locales.
- **Important symbols/config:** unsets `LANGUAGE`, uses `xsetlocale`/`xuselocale`; verifies truncation behavior of `strerror_r`.
- **Dependencies:** support helpers for locale and assertions.
- **Integration role:** Validates localization + buffer-size semantics.
- **Risks:** Requires locale availability (`pt_BR.UTF-8`) in test environment.
- **Study notes:** Clear examples of expected truncated outputs for bounded buffers.

### `sources/base-system/glibc/string/tst-strfry.c`
- **Purpose:** Smoke test that `strfry` is callable.
- **Important symbols/config:** no assertions; just executes `strfry`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Link/ABI presence check for GNU extension.
- **Risks:** No semantic verification.
- **Study notes:** Minimal existence test only.

### `sources/base-system/glibc/string/tst-strlcat.c`
- **Purpose:** Directed unit tests for `strlcat` semantics.
- **Important symbols/config:** fixed struct with two buffers, `TEST_COMPARE_BLOB` for exact memory image, tests size=0 and non-NUL-terminated destination cases.
- **Dependencies:** support check macros.
- **Integration role:** Confirms return value and truncation/no-write behavior.
- **Risks:** Only narrow `char` API coverage here.
- **Study notes:** Strong examples for exact expected buffer state, not just resulting string.

### `sources/base-system/glibc/string/tst-strlcat2.c`
- **Purpose:** Generic multi-impl stress tests for `strlcat`/`wcslcat` with random/overflow/alignment/page scenarios.
- **Important symbols/config:** `SIMPLE_STRLCAT` oracle, `IMPL` matrix, large `SIZE_MAX`/address-arithmetic edge cases.
- **Dependencies:** `test-string.h`, wide/narrow macro layer.
- **Integration role:** Cross-validates optimized and reference implementations under extreme bounds.
- **Risks:** Overflow tests are complex and expensive; false assumptions in oracle would affect all checks.
- **Study notes:** Companion to `tst-strlcat.c`; this one is implementation-hardening focused.

### `sources/base-system/glibc/string/tst-strlcpy.c`
- **Purpose:** Directed correctness tests for `strlcpy`.
- **Important symbols/config:** `TEST_COMPARE_BLOB` memory-state checks, truncation/return-length validation.
- **Dependencies:** support check macros.
- **Integration role:** Ensures BSD-like semantics for copy + size handling.
- **Risks:** No randomized/alignment stress here.
- **Study notes:** Simple canonical behavior contract examples.

### `sources/base-system/glibc/string/tst-strlcpy2.c`
- **Purpose:** Multi-impl stress test for `strlcpy`/`wcslcpy`.
- **Important symbols/config:** `SIMPLE_STRLCPY` oracle, random tests with guard bytes, page-boundary tests (`do_page_tests`), WIDE mode support.
- **Dependencies:** `test-string.h`, page-protected buffers.
- **Integration role:** Validates robustness against overread/overwrite and boundary mishandling in optimized paths.
- **Risks:** Random mode complexity can make failures harder to reproduce without seed capture.
- **Study notes:** Good demonstration of invariant checks before/after destination region.

### `sources/base-system/glibc/string/tst-strlen.c`
- **Purpose:** Alignment-sensitive validation for `strlen` and `strnlen`.
- **Important symbols/config:** disables string inlines, systematic base-offset and NUL-placement matrix using `lens[]`.
- **Dependencies:** `<string.h>`, support test driver.
- **Integration role:** Catches word-at-a-time scanning bugs around termination detection.
- **Risks:** Focused to 4-word windows; not a full stress test.
- **Study notes:** Compact deterministic test for last-word NUL position cases.

### `sources/base-system/glibc/string/tst-strsignal.c`
- **Purpose:** Locale-aware tests for `strsignal`.
- **Important symbols/config:** checks known signal names in `C` and `pt_BR.UTF-8`; includes unknown signal formatting and optional RT signal checks.
- **Dependencies:** locale/signal APIs, support check helpers.
- **Integration role:** Verifies translation and formatting consistency of signal descriptions.
- **Risks:** Conditional `#ifdef SIGRT...` handling is platform-dependent; one typo-like guard appears (`SIGRTMI`).
- **Study notes:** Useful for expected locale-string outputs and unknown-value formatting behavior.

### `sources/base-system/glibc/string/tst-strtok.c`
- **Purpose:** Regression for `strtok` behavior on empty buffer sequence.
- **Important symbols/config:** two-step call (`strtok(buf, " ")`, then `strtok(NULL, " ")`) must both return `NULL`.
- **Dependencies:** standard string APIs.
- **Integration role:** Tiny targeted behavior guard.
- **Risks:** Very narrow coverage.
- **Study notes:** Ensures internal static tokenizer state handles empty input correctly.

### `sources/base-system/glibc/string/tst-strtok_r.c`
- **Purpose:** Regression for BZ #14229 (`strtok_r` writing beyond `saveptr` storage).
- **Important symbols/config:** places `saveptrp` at page-end boundary from `test-string.h` buffer setup.
- **Dependencies:** `test-string.h` + protected page behavior.
- **Integration role:** Memory-safety guard for reentrant tokenizer state writes.
- **Risks:** Assumes guard-page behavior from harness initialization.
- **Study notes:** Classic boundary-write detection technique with pointer placed at last valid bytes.

### `sources/base-system/glibc/string/tst-strxfrm.c`
- **Purpose:** Checks `strxfrm`/`strxfrm_l` return length equals transformed-string `strlen` for empty source.
- **Important symbols/config:** tests locales `"C"`, `"en_US.ISO-8859-1"`, `"de_DE.UTF-8"`.
- **Dependencies:** locale creation (`newlocale`), transform functions.
- **Integration role:** Verifies length reporting consistency with produced key data.
- **Risks:** Locale availability may vary.
- **Study notes:** Focuses on empty-string transform invariants.

### `sources/base-system/glibc/string/tst-strxfrm2.c`
- **Purpose:** Additional `strxfrm` contract checks for return value stability across destination sizes/locales.
- **Important symbols/config:** compares `l1..l5` under C and `de_DE.UTF-8`; checks that writing with too-small `n` preserves out-of-range sentinel.
- **Dependencies:** `setlocale`, `strxfrm`.
- **Integration role:** Guards truncation semantics and consistent reported transformed length.
- **Risks:** Locale dependency; assumes sentinel byte position valid for computed `l1`.
- **Study notes:** Good example of verifying no-write-past-`n` boundary indirectly.

### `sources/base-system/glibc/string/tst-svc.c`
- **Purpose:** End-to-end sorter test for `strverscmp` using stdin-driven dataset.
- **Important symbols/config:** reads up to `MAX_STRINGS`, sorts with `qsort(compare)`, prints ordered lines.
- **Dependencies:** `strverscmp`, `strdup`.
- **Integration role:** Functional oracle is external `.input` → `.expect` comparison.
- **Risks:** Memory is not freed (acceptable in short-lived test binary).
- **Study notes:** Bridges algorithm test and expected-output golden file workflow.

### `sources/base-system/glibc/string/tst-svc.expect`
- **Purpose:** Golden expected sorted output for `tst-svc.c`.
- **Important symbols/config:** captures nuanced version ordering (numeric chunks, leading zeros, mixed alpha).
- **Dependencies:** Used by test harness diffing.
- **Integration role:** Defines correctness target for `strverscmp` ordering.
- **Risks:** Any ordering policy change must update this file intentionally.
- **Study notes:** Useful corpus for understanding `strverscmp` rules.

### `sources/base-system/glibc/string/tst-svc.input`
- **Purpose:** Unsorted input dataset for `tst-svc.c`.
- **Important symbols/config:** includes tricky numeric/version-like and alphanumeric tokens.
- **Dependencies:** piped to `tst-svc` at runtime.
- **Integration role:** Stimulus data paired with `tst-svc.expect`.
- **Risks:** Dataset is finite; may miss some edge classes.
- **Study notes:** Baseline regression fixture for version-string sorting.

### `sources/base-system/glibc/string/tst-svc2.c`
- **Purpose:** Additional `strverscmp` regression with hostname-like strings and symmetry/equality checks.
- **Important symbols/config:** `compare` normalizes sign, tests forward/reverse and `strdupa` copies.
- **Dependencies:** `strverscmp`, stack duplication extension.
- **Integration role:** Covers bug-prone mixed-digit domain-style comparisons.
- **Risks:** Small fixed set; not exhaustive.
- **Study notes:** Confirms antisymmetry and reflexive-equality expectations.

### `sources/base-system/glibc/string/tst-xbzero-opt.c`
- **Purpose:** Verifies `explicit_bzero`-style clearing is not optimized away.
- **Important symbols/config:** coroutine stack (`ucontext`), pattern replication/search, subtests (`no clear`, `ordinary clear`, `explicit clear`), expectations enum.
- **Dependencies:** `swapcontext`, `memmem`, `explicit_bzero` (or `memset_explicit` via macro in sibling file).
- **Integration role:** Security-critical optimization barrier test.
- **Risks:** `ucontext` portability/availability; optimization behavior varies by toolchain.
- **Study notes:** Sophisticated method to observe dead-store elimination effects externally.

### `sources/base-system/glibc/string/tst-xmemset-opt.c`
- **Purpose:** Variant of previous test targeting `memset_explicit`.
- **Important symbols/config:** `#define TEST_MEMSET_EXPLICIT 1` then includes `tst-xbzero-opt.c`.
- **Dependencies:** Same as parent file plus `memset_explicit` availability.
- **Integration role:** Reuses exact harness to test explicit memset API semantics.
- **Risks:** Compile-time feature support differences.
- **Study notes:** Good pattern for parameterized test reuse via include-time macro switch.

### `sources/base-system/glibc/string/wordcopy.c`
- **Purpose:** Core low-level word-copy routines used by memory-copy family internals (`memcpy`/`memmove` machinery).
- **Important symbols/config:** `_wordcopy_fwd_aligned`, `_wordcopy_fwd_dest_aligned`, `_wordcopy_bwd_aligned`, `_wordcopy_bwd_dest_aligned`; heavy unrolled switch/goto scheduling; `MERGE`, `OPSIZ`, `op_t` from `memcopy.h`.
- **Dependencies:** `memcopy.h`, compiler diagnostics control for intentional control-flow/uninitialized-warning patterns.
- **Integration role:** Performance-critical generic backend for architectures not fully handled in asm fast paths.
- **Risks:** Extremely fragile control flow; correctness depends on alignment math and loop invariants.
- **Study notes:** Read with `memcopy.h` together; this is classic hand-unrolled copy kernel with forward/backward overlap handling primitives.

### `sources/base-system/glibc/string/xpg-strerror.c`
- **Purpose:** Implements XPG/POSIX `strerror_r`-style behavior wrapper (`__xpg_strerror_r`).
- **Important symbols/config:** calls internal `__strerror_r`; returns `EINVAL` for invalid errnum path (`estr == buf`), `ERANGE` on truncation, `0` on success.
- **Dependencies:** internal libc symbols (`__strerror_r`, `__mempcpy`), `<sys/param.h>` for `MIN`.
- **Integration role:** Compatibility layer translating GNU/internal behavior to XPG return-code contract.
- **Risks:** Relies on `__strerror_r` pointer-return convention; contract coupling is explicit in comments.
- **Study notes:** Key file for understanding glibc’s dual `strerror_r` semantics (GNU vs XPG).

