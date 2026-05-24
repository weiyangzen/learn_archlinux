# Research: sources/base-system/glibc/string/test-endian-sign-conversion.c

Source group: `group-002607-5e8071f876e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/string/strxfrm_l.c`
- **Purpose:** Locale-aware transform backend for `strxfrm_l` (`__strxfrm_l`), generating collation keys used by `strcoll`-style ordering.
- **Key symbols/config:** `locale_data_t`; `find_idx`, `find_position`; `do_xfrm` (direct path), `do_xfrm_cached` (small-string cache path); `SMALL_STR_SIZE` threshold; `utf8_encode` for position weights in narrow-char mode; macro-parameterized for narrow/wide builds.
- **Dependencies/integration:** Pulls collation tables/rules from `locale_t` (`LC_COLLATE` locale data, `_NL_COLLATE_*` items), uses locale `weight.h`/`findidx`, aliases to `strxfrm_l`.
- **Risks/study notes:** Complex forward/backward/position-rule state machine; off-by-one around `needed`/NUL/pass separators is subtle; cache cutoff is performance-tuned and must stay aligned with `localedata/xfrm-test.c`.

## `sources/base-system/glibc/string/swab.c`
- **Purpose:** Implements `swab` (byte-pair swapping copy).
- **Key symbols/config:** `n &= ~1` forces even byte count; reverse-index loop writes swapped adjacent bytes.
- **Dependencies/integration:** Simple libc API implementation in `<unistd.h>` space.
- **Risks/study notes:** No overlap handling guarantees beyond historical semantics; odd tail byte is intentionally ignored.

## `sources/base-system/glibc/string/test-Xncmp-nonarray.c`
- **Purpose:** Skeleton test for `strncmp`/`wcsncmp`-family non-array safety: stop at first NUL without touching faulting next page.
- **Key symbols/config:** `TEST_IDENTIFIER`, `CHAR`; helpers `string_length`, `maximum_length`; exhaustive nested loops over zero placement/start offsets/length argument.
- **Dependencies/integration:** Uses `support_next_to_fault_allocate`, `test-string.h` impl iteration macros.
- **Risks/study notes:** Very combinatorial; correctness focus is bounds/termination behavior, not speed.

## `sources/base-system/glibc/string/test-Xnlen-nonarray.c`
- **Purpose:** Skeleton test for `strnlen`/`wcsnlen` non-array safety and first-NUL termination.
- **Key symbols/config:** Buffer model (`A...A 0...0` before protected page); verifies result model for all `zero_count/start_offset/length_argument`.
- **Dependencies/integration:** `support_next_to_fault`, `test-string.h`.
- **Risks/study notes:** Boundary-condition heavy; validates “legal max length” handling to avoid page-cross overread.

## `sources/base-system/glibc/string/test-bcopy.c`
- **Purpose:** Runs `bcopy` tests by reusing memmove test logic.
- **Key symbols/config:** `#define TEST_BCOPY` then include `test-memmove.c`.
- **Dependencies/integration:** Shares all memmove coverage patterns with reversed argument order semantics.
- **Risks/study notes:** Wrapper correctness depends entirely on shared harness behavior.

## `sources/base-system/glibc/string/test-bzero.c`
- **Purpose:** Runs `bzero` tests via memset harness.
- **Key symbols/config:** `#define TEST_BZERO` then include `test-memset.c`.
- **Dependencies/integration:** Reuses memset tests with return-value checks adapted out.
- **Risks/study notes:** Ensures zero-fill and boundary preservation only.

## `sources/base-system/glibc/string/test-endian-file-scope.c`
- **Purpose:** Compile-time check that endian conversion macros are valid at file scope (`sizeof(...)` contexts).
- **Key symbols/config:** `htobe*`, `htole*`, `be*toh`, `le*toh` used in global initializers.
- **Dependencies/integration:** `<endian.h>`, support test driver.
- **Risks/study notes:** No runtime semantics tested; purely macro-expansion validity.

## `sources/base-system/glibc/string/test-endian-sign-conversion.c`
- **Purpose:** Compile test that endian macros are warning-clean under sign-conversion-sensitive builds.
- **Key symbols/config:** Assign conversions directly to `uint16_t/32_t/64_t`.
- **Dependencies/integration:** `<endian.h>`, `<stdint.h>`.
- **Risks/study notes:** Confirms type discipline; no value-level assertions.

## `sources/base-system/glibc/string/test-endian-types.c`
- **Purpose:** Verifies endian macros return correct result types.
- **Key symbols/config:** `extern __typeof(...)` declarations against fixed-width unsigned vars.
- **Dependencies/integration:** `<endian.h>`, `<stdint.h>`.
- **Risks/study notes:** Strictly compile-time ABI/type contract validation.

## `sources/base-system/glibc/string/test-explicit_bzero.c`
- **Purpose:** Tests `explicit_bzero` behavior via memset/bzero harness.
- **Key symbols/config:** `TEST_EXPLICIT_BZERO` + `TEST_BZERO` includes `test-memset.c`.
- **Dependencies/integration:** Shared test machinery from memset suite.
- **Risks/study notes:** Functional coverage inherited; compiler-elision resistance is not directly proven here.

## `sources/base-system/glibc/string/test-ffs.c`
- **Purpose:** Functional tests for `ffs`, `ffsl`, `ffsll`.
- **Key symbols/config:** `TEST` macro checks zero, each single-bit case, shifted all-ones windows, and specific mixed pattern.
- **Dependencies/integration:** `<support/check.h>` failure recording.
- **Risks/study notes:** Good bit-position coverage across type widths; little stress on undefined shift edges avoided by loop limits.

## `sources/base-system/glibc/string/test-memccpy.c`
- **Purpose:** Correctness and robustness tests for `memccpy`.
- **Key symbols/config:** `simple_memccpy`; deterministic and random alignment/length tests; sentinel checks for untouched regions.
- **Dependencies/integration:** `test-string.h` impl iteration and protected-page buffers.
- **Risks/study notes:** Strong over/underwrite detection; return-pointer correctness heavily exercised.

## `sources/base-system/glibc/string/test-memchr.c`
- **Purpose:** Tests `memchr`/`wmemchr` implementations, including generic default.
- **Key symbols/config:** local inclusion of `string/memchr.c` or `wmemchr.c` as `*_default`; overflow-size stress tests and random cases.
- **Dependencies/integration:** `test-string.h`, page-boundary buffers, `SIZE_MAX` path checks.
- **Risks/study notes:** Specifically targets overflow math bugs and near-page-end overreads.

## `sources/base-system/glibc/string/test-memcmp.c`
- **Purpose:** Comprehensive tests for `memcmp`/`wmemcmp` semantics and safety.
- **Key symbols/config:** `SIMPLE_MEMCMP`, `BAD_RESULT`; targeted regressions (`check1`, `check2`) plus random/alignment sweeps.
- **Dependencies/integration:** `test-string.h`; dual signedness handling for wide vs byte comparisons.
- **Risks/study notes:** Sign-only result checking (not exact delta) matches API contract; contains crafted historical bug patterns.

## `sources/base-system/glibc/string/test-memcmpeq.c`
- **Purpose:** Tests `__memcmpeq` (boolean equality-style memcmp variant).
- **Key symbols/config:** Overrides `BAD_RESULT` to compare zero/nonzero equivalence; reuses `test-memcmp.c`.
- **Dependencies/integration:** Compile-time specialization of generic memcmp harness.
- **Risks/study notes:** Intentionally ignores ordering magnitude/sign semantics.

## `sources/base-system/glibc/string/test-memcpy-large.c`
- **Purpose:** Large-copy stress/perf-style tests for `memcpy`.
- **Key symbols/config:** Uses shared support header; `do_random_large_tests` spans multi-MB and page-alignment variants.
- **Dependencies/integration:** `test-memcpy-support.h`, `test-string.h`.
- **Risks/study notes:** Heavy runtime; useful for large-transfer algorithm regressions.

## `sources/base-system/glibc/string/test-memcpy-support.h`
- **Purpose:** Shared memcpy test infrastructure for normal and large suites.
- **Key symbols/config:** `MEMCPY_RESULT` override hook; `do_test`, `do_test1`, `simple_memcpy`; guarded-page mmap/mprotect setups.
- **Dependencies/integration:** Included by `test-memcpy.c`, `test-memcpy-large.c`, and mempcpy variants via macro overrides.
- **Risks/study notes:** Central reusable harness; typo in comment (“fail” vs “file”) only cosmetic.

## `sources/base-system/glibc/string/test-memcpy.c`
- **Purpose:** Main memcpy correctness suite across alignments, sizes, and random patterns.
- **Key symbols/config:** Reuses support header; adds random copy checks and large-region `do_test1` calls.
- **Dependencies/integration:** `test-string.h` + support header shared logic.
- **Risks/study notes:** Strong guard-byte checks catch clobber before/after destination.

## `sources/base-system/glibc/string/test-memmem.c`
- **Purpose:** Tests `memmem` matching behavior and edge cases.
- **Key symbols/config:** `simple_memmem` oracle; deterministic insertion tests, random self-substring tests, dedicated `check1`.
- **Dependencies/integration:** `test-string.h`, `memcmp`.
- **Risks/study notes:** Exercises needle/haystack length interplay and near-boundary behavior.

## `sources/base-system/glibc/string/test-memmove.c`
- **Purpose:** Extensive `memmove` (and `bcopy` when macro-enabled) correctness/safety tests.
- **Key symbols/config:** `simple_memmove`; random overlap/copy windows; huge mmap tests (`do_test2/3/4`) for large/overlap stress.
- **Dependencies/integration:** `test-string.h`, optional `TEST_BCOPY`.
- **Risks/study notes:** High-value overlap regression coverage; very large mappings may be unsupported on constrained environments.

## `sources/base-system/glibc/string/test-mempcpy.c`
- **Purpose:** Tests `mempcpy` via memcpy harness semantics.
- **Key symbols/config:** `MEMCPY_RESULT(dst,len)=(dst)+(len)` and `simple_mempcpy`; includes `test-memcpy.c`.
- **Dependencies/integration:** Macro-specialized reuse of memcpy test matrix.
- **Risks/study notes:** Ensures return-pointer contract beyond raw copy correctness.

## `sources/base-system/glibc/string/test-memrchr.c`
- **Purpose:** Tests reverse search `memrchr`, including generic C default.
- **Key symbols/config:** Includes `string/memrchr.c` as `__memrchr_default`; deterministic + random alignment tests.
- **Dependencies/integration:** `test-string.h`.
- **Risks/study notes:** Validates reverse-direction behavior and boundary handling.

## `sources/base-system/glibc/string/test-memset.c`
- **Purpose:** Unified tests for `memset`, `wmemset`, `bzero`, `explicit_bzero`, `memset_explicit`.
- **Key symbols/config:** Macro-driven function selection; sentinel checks above/below target; random robustness tests (except bzero mode).
- **Dependencies/integration:** Central harness included by several wrappers.
- **Risks/study notes:** Good clobber detection; bzero variants skip random path here.

## `sources/base-system/glibc/string/test-memset_explicit.c`
- **Purpose:** Runs `memset_explicit` through shared memset test suite.
- **Key symbols/config:** `#define TEST_MEMSET_EXPLICIT` include `test-memset.c`.
- **Dependencies/integration:** Harness reuse.
- **Risks/study notes:** Functional equivalence checked; side-effect preservation vs optimization not deeply probed.

## `sources/base-system/glibc/string/test-memswap.c`
- **Purpose:** Tests internal `__memswap` routine correctness.
- **Key symbols/config:** `do_one_test` swaps and compares against reference buffers; deterministic + random runs.
- **Dependencies/integration:** `memswap.h`, `test-string.h`.
- **Risks/study notes:** Uses shared buffers carefully (`ref1/ref2` carved from `buf1`); covers alignment/size diversity.

## `sources/base-system/glibc/string/test-rawmemchr.c`
- **Purpose:** Tests `rawmemchr` (unbounded search) correctness and bug regressions.
- **Key symbols/config:** `simple_rawmemchr`, `do_test_bz29234` for page-edge false-positive behavior.
- **Dependencies/integration:** `test-string.h`, `support/xunistd.h` mmap helpers.
- **Risks/study notes:** Since `rawmemchr` assumes match exists, tests must guarantee one; includes tricky pre-page bait bytes.

## `sources/base-system/glibc/string/test-sig_np.c`
- **Purpose:** Verifies GNU extensions `sigabbrev_np`/`sigdescr_np` against generated signal table.
- **Key symbols/config:** Builds expected cases from `<siglist.h>` macro expansion.
- **Dependencies/integration:** `<signal.h>`, support check macros.
- **Risks/study notes:** Table-coupled validation; catches mismatches between API and canonical signal metadata.

## `sources/base-system/glibc/string/test-stpcpy.c`
- **Purpose:** Tests `stpcpy`/`wcpcpy` including generic default implementations.
- **Key symbols/config:** `STRCPY_RESULT(dst,len)=dst+len`; includes and reuses `test-strcpy.c` after macro setup.
- **Dependencies/integration:** Pulls default C impl (`string/stpcpy.c` or `wcsmbs/wcpcpy.c`) into test list.
- **Risks/study notes:** Good coverage inherited from strcpy suite, with return-pointer semantics checked.

## `sources/base-system/glibc/string/test-stpncpy.c`
- **Purpose:** Tests `stpncpy`/`wcpncpy`.
- **Key symbols/config:** Provides `SIMPLE_STPNCPY` and `STUPID_STPNCPY` references; includes `test-strncpy.c`.
- **Dependencies/integration:** Macro-driven reuse of strncpy harness.
- **Risks/study notes:** Validates nuanced return pointer (`end of copied src or end of n`) plus zero-padding.

## `sources/base-system/glibc/string/test-strcasecmp.c`
- **Purpose:** Locale-sensitive tests for `strcasecmp`.
- **Key symbols/config:** `simple_strcasecmp`; `test_locale` across C, ISO-8859-1, UTF-8, Turkish locales; random and boundary stress.
- **Dependencies/integration:** `setlocale`, `test-string.h`.
- **Risks/study notes:** Locale behavior is intentionally variable; code includes fallback adjustments when naive lowercase delta assumptions fail.

## `sources/base-system/glibc/string/test-strcasestr.c`
- **Purpose:** Tests case-insensitive substring search `strcasestr` plus C fallback implementation.
- **Key symbols/config:** Includes `strcasestr.c` as `c_strcasestr`; `simple_strcasestr` oracle; fail/success matrix over alignments/lengths.
- **Dependencies/integration:** `test-string.h`.
- **Risks/study notes:** Focused on correctness of match location and no-match handling.

## `sources/base-system/glibc/string/test-strcat.c`
- **Purpose:** Tests `strcat`/`wcscat` correctness and buffer boundaries.
- **Key symbols/config:** `SIMPLE_STRCAT`; deterministic and random tests with guard bytes.
- **Dependencies/integration:** `test-string.h`.
- **Risks/study notes:** Detects pre/post clobber and verifies destination prefix preservation.

## `sources/base-system/glibc/string/test-strchr.c`
- **Purpose:** Tests `strchr`/`wcschr` and optionally `strchrnul` variants; includes default C implementations.
- **Key symbols/config:** `USE_FOR_STRCHRNUL` switch; `NULLRET` abstraction; `check1/check2` targeted edge tests.
- **Dependencies/integration:** `test-string.h`; local inclusion of generic source files.
- **Risks/study notes:** Covers search for both regular chars and NUL terminator, with boundary alignment stress.

## `sources/base-system/glibc/string/test-strchrnul.c`
- **Purpose:** Thin wrapper to run `strchrnul` tests via `test-strchr.c`.
- **Key symbols/config:** `#define USE_FOR_STRCHRNUL 1`.
- **Dependencies/integration:** Entirely depends on shared strchr harness.
- **Risks/study notes:** Same risk profile as `test-strchr.c`, different expected NULL behavior.

## `sources/base-system/glibc/string/test-strcmp.c`
- **Purpose:** Broad `strcmp`/`wcscmp` correctness + regression suite.
- **Key symbols/config:** signedness-specific simple oracles; includes default impl; targeted checks (`check`, `check2`, `check3`) for historical/vector/page issues.
- **Dependencies/integration:** `test-string.h`, mmap boundary setups.
- **Risks/study notes:** Sign-only result validation aligns to API; many crafted cases for architecture-specific bugs.

## `sources/base-system/glibc/string/test-strcpy.c`
- **Purpose:** Tests `strcpy`/`wcscpy` and generic defaults (or acts as include-skeleton for stpcpy variants).
- **Key symbols/config:** `STRCPY_RESULT` hook; `do_test`/`do_random_tests`; optional inclusion of default `__strcpy_default`.
- **Dependencies/integration:** `test-string.h`; reused by `test-stpcpy.c`.
- **Risks/study notes:** Strong guard-byte checks; assumes valid non-overlapping input as per API.

## `sources/base-system/glibc/string/test-strcspn.c`
- **Purpose:** Tests `strcspn`/`wcscspn` by reusing `test-strpbrk.c` framework.
- **Key symbols/config:** `SIMPLE_STRCSPN`, `STUPID_STRCSPN`; defines result-shape macros then includes shared test body.
- **Dependencies/integration:** Macro-polymorphic integration with shared pbrk/cspn harness.
- **Risks/study notes:** Wrapper-style file; coverage quality tied to included shared tests.

## `sources/base-system/glibc/string/test-strdup.c`
- **Purpose:** Tests `strdup`/`wcsdup` correctness including zero-length.
- **Key symbols/config:** `do_zero_len_test`, random/generated input checks, `TEST_COMPARE_STRING(_WIDE)`.
- **Dependencies/integration:** `test-string.h`, allocator/free path.
- **Risks/study notes:** Verifies content equivalence, not allocator internals or OOM behavior.

## `sources/base-system/glibc/string/test-strerror-errno.c`
- **Purpose:** Regression for BZ#24024: `strerror`/`strerror_l` must preserve `errno`.
- **Key symbols/config:** Interposed `malloc` sets `errno=ENOMEM` to simulate noisy allocator side effects.
- **Dependencies/integration:** `dlsym(RTLD_NEXT)`, locale creation (`xnewlocale`), support checks.
- **Risks/study notes:** Relies on symbol interposition semantics; targets compiler/runtime interaction bug class.

## `sources/base-system/glibc/string/test-string.h`
- **Purpose:** Core string test harness infrastructure used across this directory.
- **Key symbols/config:** `IMPL` registration section, `FOR_EACH_IMPL`, ifunc discovery, randomized seed/iteration CLI options, protected mmap buffers (`buf1`/`buf2`), `CALL` dispatch macro.
- **Dependencies/integration:** `support/` helpers, ifunc list API, test-driver conventions.
- **Risks/study notes:** Central dependency; mistakes here affect all tests. Protected-page setup is key to overread detection.

## `sources/base-system/glibc/string/test-strlen.c`
- **Purpose:** Tests `strlen`/`wcslen`, including generic default implementation.
- **Key symbols/config:** includes default C source as extra impl; deterministic sizes, page-boundary strings, random tests.
- **Dependencies/integration:** `test-string.h`.
- **Risks/study notes:** Boundary-crossing tests are important for vectorized implementations.

## `sources/base-system/glibc/string/test-strncasecmp.c`
- **Purpose:** Locale-sensitive `strncasecmp` correctness and boundary/overflow coverage.
- **Key symbols/config:** `simple_strncasecmp`; `test_locale`; `do_page_tests`; regressions `bz12205`, `bz14195`; varied `n` including huge values.
- **Dependencies/integration:** `test-string.h`, locales, protected pages.
- **Risks/study notes:** Large matrix; locale-specific casefold quirks explicitly handled.

## `sources/base-system/glibc/string/test-strncat.c`
- **Purpose:** Tests `strncat`/`wcsncat` correctness, NUL-termination guarantees, overflow-like `n` values.
- **Key symbols/config:** `SIMPLE_STRNCAT`; random and overflow tests; `do_test_src_no_nullterm_bz30065` for non-NUL-terminated source when `n` bounded.
- **Dependencies/integration:** `test-string.h`.
- **Risks/study notes:** High-value checks for historical bug class around `n` handling and termination.

## `sources/base-system/glibc/string/test-strncmp-nonarray.c`
- **Purpose:** Instantiates non-array skeleton for `strncmp`.
- **Key symbols/config:** `TEST_IDENTIFIER strncmp`, `CHAR char`.
- **Dependencies/integration:** Includes `test-Xncmp-nonarray.c`.
- **Risks/study notes:** Coverage logic resides in included skeleton.

## `sources/base-system/glibc/string/test-strncmp.c`
- **Purpose:** Extensive `strncmp`/`wcsncmp` suite with default-impl comparisons and overflow/boundary regressions.
- **Key symbols/config:** simple oracles by type semantics; `do_test_n`/`do_test_limit`; checks `check1..check5`; `check_overflow` with large masks and page-edge offsets.
- **Dependencies/integration:** `test-string.h`, included default implementation.
- **Risks/study notes:** One of the densest boundary suites; designed to catch vector/page/size_t-overflow issues.

## `sources/base-system/glibc/string/test-strncpy.c`
- **Purpose:** Tests `strncpy`/`wcsncpy` behavior (copy + zero-fill) and serves as reusable body for `stpncpy`.
- **Key symbols/config:** `SIMPLE_STRNCPY`; `STRNCPY_RESULT` override hook; page tests and random clobber checks.
- **Dependencies/integration:** `test-string.h`; included by `test-stpncpy.c`.
- **Risks/study notes:** Confirms zero-padding region correctness, a frequent optimization bug area.

## `sources/base-system/glibc/string/test-strndup.c`
- **Purpose:** Tests `strndup` correctness under bounded duplication.
- **Key symbols/config:** checks copied prefix length `min(len,n)`; includes random and page-edge cases.
- **Dependencies/integration:** `test-string.h`, `TEST_COMPARE_BLOB`.
- **Risks/study notes:** Validates truncation semantics and non-overread behavior at protected boundaries.

