# Research: sources/base-system/glibc/stdlib/test-dlclose-exit-race-helper.c

Source group: `group-002601-6e65c94b8b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_ones_uc.c`
- **Purpose:** Out-of-line entry point for counting trailing 1-bits in `unsigned char`.
- **Important symbols/config:** `(stdc_trailing_ones_uc)` definition uses parenthesized name to avoid macro substitution at definition site.
- **Dependencies:** `<stdbit.h>` provides the actual operation (likely macro/builtin).
- **Integration role:** Part of C23 `stdbit` function surface in glibc.
- **Risks/study notes:** If `stdbit.h` does not map call to builtin/helper, body would recurse infinitely.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_ones_ui.c`
- **Purpose:** Out-of-line `unsigned int` trailing-ones helper.
- **Important symbols/config:** `(stdc_trailing_ones_ui)` with self-call pattern relying on header macro expansion.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Typed wrapper for C23 bit-ops API.
- **Risks/study notes:** Same recursion hazard if macro indirection is absent/broken.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_ones_ul.c`
- **Purpose:** Out-of-line trailing-ones for `unsigned long`.
- **Important symbols/config:** `(stdc_trailing_ones_ul)` and macro/builtin dispatch pattern.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** ABI-visible typed entry point.
- **Risks/study notes:** Correctness tied to architecture width and header mapping.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_ones_ull.c`
- **Purpose:** Out-of-line trailing-ones for `unsigned long long`.
- **Important symbols/config:** `(stdc_trailing_ones_ull)` wrapper form.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Completes unsigned integer family.
- **Risks/study notes:** Same macro-to-implementation dependency.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_ones_us.c`
- **Purpose:** Out-of-line trailing-ones for `unsigned short`.
- **Important symbols/config:** `(stdc_trailing_ones_us)` wrapper.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Small-width typed API coverage.
- **Risks/study notes:** Behavior depends on consistent promotion/masking in backend.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_zeros_uc.c`
- **Purpose:** Out-of-line trailing-zeros for `unsigned char`.
- **Important symbols/config:** `(stdc_trailing_zeros_uc)` self-call pattern.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** C23 bit API symbol emission.
- **Risks/study notes:** Infinite recursion if macro indirection fails.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_zeros_ui.c`
- **Purpose:** Out-of-line trailing-zeros for `unsigned int`.
- **Important symbols/config:** `(stdc_trailing_zeros_ui)` wrapper.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Standard typed API endpoint.
- **Risks/study notes:** Backend builtin availability is critical.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_zeros_ul.c`
- **Purpose:** Out-of-line trailing-zeros for `unsigned long`.
- **Important symbols/config:** `(stdc_trailing_zeros_ul)` pattern.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Width-dependent integer support.
- **Risks/study notes:** Ensure width-specific semantics are preserved across ABIs.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_zeros_ull.c`
- **Purpose:** Out-of-line trailing-zeros for `unsigned long long`.
- **Important symbols/config:** `(stdc_trailing_zeros_ull)` wrapper.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Large unsigned type coverage.
- **Risks/study notes:** Same recursion/macro coupling risk.

### FILE: `sources/base-system/glibc/stdlib/stdc_trailing_zeros_us.c`
- **Purpose:** Out-of-line trailing-zeros for `unsigned short`.
- **Important symbols/config:** `(stdc_trailing_zeros_us)` wrapper.
- **Dependencies:** `<stdbit.h>`.
- **Integration role:** Completes short-width API.
- **Risks/study notes:** Depends on proper handling of promoted operands.

### FILE: `sources/base-system/glibc/stdlib/stdint.h`
- **Purpose:** glibc `<stdint.h>`: fixed-width integer types, limits, constant macros, C23 width macros.
- **Important symbols/config:** `__WORDSIZE` drives `int_fast*`, pointer types, `INT64_C/UINT64_C`; `__GLIBC_USE(ISOC23)` gates `__STDC_VERSION_STDINT_H__`; IEC C23 gates `*_WIDTH`.
- **Dependencies:** `bits/types.h`, `bits/stdint-intn.h`, `bits/stdint-uintn.h`, `bits/stdint-least.h`, wordsize headers.
- **Integration role:** Fundamental integer ABI contract for userland and libc headers.
- **Risks/study notes:** High sensitivity to architecture macros; wrong `__WORDSIZE`/suffix macros break constants and ABI assumptions.

### FILE: `sources/base-system/glibc/stdlib/stdlib.h`
- **Purpose:** Main public `<stdlib.h>` declarations/macros for conversion, memory, process termination, env, temp files, sorting/searching, random APIs.
- **Important symbols/config:** Feature-test gating (`__USE_*`, `__GLIBC_USE(...)`) controls API visibility and C23 redirects (e.g., `strtol` to `__isoc23_strtol`); declares newer `free_sized`/`free_aligned_sized`, `call_once`, `memalignment`.
- **Dependencies:** Many internal bits headers, locale types, fortify wrappers.
- **Integration role:** Central libc user API surface; ties standards modes to symbol selection/versioning.
- **Risks/study notes:** Macro redirections can surprise tooling/debugging; visibility differs strongly by feature macros and language mode.

### FILE: `sources/base-system/glibc/stdlib/strfmon.c`
- **Purpose:** Variadic front-end `strfmon` using current locale.
- **Important symbols/config:** Calls `__vstrfmon_l_internal(..., _NL_CURRENT_LOCALE, ..., flags=0)`; `ldbl_strong_alias`.
- **Dependencies:** `<monetary.h>`, locale internals, long-double aliasing support.
- **Integration role:** Thin ABI wrapper over locale-aware core in `strfmon_l.c`.
- **Risks/study notes:** Most logic is delegated; correctness/security depends on internal formatter.

### FILE: `sources/base-system/glibc/stdlib/strfmon_l.c`
- **Purpose:** Core locale-aware monetary formatting engine (`strfmon_l` and shared internal worker).
- **Important symbols/config:** `__vstrfmon_l_buffer`, `__vstrfmon_l_internal`; parses flags (`=`, `^`, `+`, `(`, `!`, `-`), width/precisions, `L`; handles sign placement rules and grouping.
- **Dependencies:** locale monetary items (`_NL_CURRENT`), `printf_buffer`, `__printf_fp_l_buffer`, grouping iterator.
- **Integration role:** Implements both `strfmon` and `strfmon_l`, including long-double/float128 handling.
- **Risks/study notes:** Complex locale/sign-spacing matrix is regression-prone; many `EINVAL`/`E2BIG` failure paths and buffer movement logic.

### FILE: `sources/base-system/glibc/stdlib/strfrom-skeleton.c`
- **Purpose:** Template implementation for `strfrom*` family (float-to-string with format control).
- **Important symbols/config:** `STRFROM`, `FLOAT` macros; strict parsing of format (`%[.prec][aAeEfFgG]`), uses internal printf FP backends.
- **Dependencies:** printf internals (`__printf_fp_l_buffer`, `__printf_fphex_l_buffer`), locale, parse helper.
- **Integration role:** Shared code included by `strfromd/f/l` variants to avoid duplication.
- **Risks/study notes:** Invalid format triggers `abort()`, so callers must provide trusted/validated format strings.

### FILE: `sources/base-system/glibc/stdlib/strfromd.c`
- **Purpose:** Instantiates skeleton for `double` (`strfromd`).
- **Important symbols/config:** `#define FLOAT double`, alias-hiding/weak-alias logic for non-distinct `_Float64`/`_Float32x`.
- **Dependencies:** `bits/floatn.h`, `<stdlib.h>`, `strfrom-skeleton.c`.
- **Integration role:** Provides ABI entry and type aliases where binary-compatible.
- **Risks/study notes:** Alias correctness depends on `__HAVE_DISTINCT_*` configuration.

### FILE: `sources/base-system/glibc/stdlib/strfromf.c`
- **Purpose:** Instantiates `strfromf` for `float`.
- **Important symbols/config:** `FLOAT float`; optional alias to `strfromf32` when non-distinct.
- **Dependencies:** floatn feature macros + skeleton.
- **Integration role:** Single-precision variant of shared `strfrom` logic.
- **Risks/study notes:** Converts via double in skeleton; precision behavior relies on backend expectations.

### FILE: `sources/base-system/glibc/stdlib/strfroml.c`
- **Purpose:** Instantiates `strfroml` for `long double`.
- **Important symbols/config:** optional aliases to `strfromf128`/`strfromf64x` when representation matches.
- **Dependencies:** floatn macros + skeleton.
- **Integration role:** Extended-precision front-end using shared implementation.
- **Risks/study notes:** Architecture-dependent long-double model affects ABI and alias map.

### FILE: `sources/base-system/glibc/stdlib/strtod.c`
- **Purpose:** Front wrappers for decimal FP parsing (`strtod` or templated variants).
- **Important symbols/config:** Macro-driven (`FLOAT`, `STRTOF`, `USE_WIDE_CHAR`), internal/grouped variants call `__*strtod_l_internal`.
- **Dependencies:** locale internals; companion heavy parser in `strtod_l.c`.
- **Integration role:** Public entry points, symbol hiding, compat aliases (`strtold` historical compatibility).
- **Risks/study notes:** Behavior split between internal grouped and normal modes; aliasing across floatn variants must match ABI.

### FILE: `sources/base-system/glibc/stdlib/strtod_l.c`
- **Purpose:** Core locale-aware floating-point string parser with correct rounding for decimal/hex input.
- **Important symbols/config:** Big macro-templated engine over `FLOAT`; handles INF/NAN, grouping, exponent parsing, GMP mpn arithmetic, rounding modes/tininess, overflow/underflow errno.
- **Dependencies:** GMP internals (`mpn_*`, tables), locale numeric metadata, math rounding/tininess helpers, `stdbit`.
- **Integration role:** Shared implementation for `strtod/strtof/strtold` and wide-char equivalents.
- **Risks/study notes:** Very high complexity; correctness depends on subtle exponent bounds, limb shifts, and round-half decisions. Prime target for precision, locale, and perf regressions.

### FILE: `sources/base-system/glibc/stdlib/strtod_nan.c`
- **Purpose:** Binds NaN-payload parser for narrow `double` (`__strtod_nan`).
- **Important symbols/config:** Includes narrow config + double math-type macros, then template main.
- **Dependencies:** `strtod_nan_main.c`, type-macro headers.
- **Integration role:** Specialized helper used by `strtod_l` NaN path.
- **Risks/study notes:** Payload interpretation is implementation-defined and architecture-sensitive.

### FILE: `sources/base-system/glibc/stdlib/strtod_nan_main.c`
- **Purpose:** Generic NaN payload parser for `nan(...)` suffix across string widths/types.
- **Important symbols/config:** Accepts ISO n-char-sequence, parses payload via `STRTOULL`, applies `SET_NAN_PAYLOAD`.
- **Dependencies:** math/ieee headers, locale-neutral conversion helper via macros.
- **Integration role:** Shared template for `double`, `float`, `long double`, narrow/wide builds.
- **Risks/study notes:** If payload parse partially fails, falls back to default NaN; preserves caller `errno`.

### FILE: `sources/base-system/glibc/stdlib/strtod_nan_narrow.h`
- **Purpose:** Template config for narrow-char NaN payload parsing.
- **Important symbols/config:** `STRING_TYPE char`; `STRTOULL` mapped to `____strtoull_l_internal(..., _nl_C_locobj_ptr)`.
- **Dependencies:** internal integer parser.
- **Integration role:** Plugs narrow conversion into `strtod_nan_main.c`.
- **Risks/study notes:** Uses C locale explicitly; avoids locale-dependent digit interpretation.

### FILE: `sources/base-system/glibc/stdlib/strtod_nan_wide.h`
- **Purpose:** Template config for wide-char NaN payload parsing.
- **Important symbols/config:** `STRING_TYPE wchar_t`; `STRTOULL` mapped to wide internal parser.
- **Dependencies:** internal wide integer parser.
- **Integration role:** Wide-char counterpart of narrow header.
- **Risks/study notes:** Same C-locale fixed parsing behavior.

### FILE: `sources/base-system/glibc/stdlib/strtof.c`
- **Purpose:** Instantiates `strtof` via `strtod.c` template.
- **Important symbols/config:** sets `FLOAT float`, names for narrow/wide variants, alias to `strtof32` when not distinct.
- **Dependencies:** `strtod.c`.
- **Integration role:** Float API generated from shared parser front-end.
- **Risks/study notes:** Template coupling means bugs in shared code affect all FP widths.

### FILE: `sources/base-system/glibc/stdlib/strtof_l.c`
- **Purpose:** Instantiates locale-aware `strtof_l` via `strtod_l.c`.
- **Important symbols/config:** binds `FLOAT/FLT/MPN2FLOAT/FLOAT_HUGE_VAL`; wide/narrow naming macros.
- **Dependencies:** `strtod_l.c`.
- **Integration role:** Float-specific locale parser with shared algorithm.
- **Risks/study notes:** Correct `MPN2FLOAT` mapping is essential for final binary representation.

### FILE: `sources/base-system/glibc/stdlib/strtof_nan.c`
- **Purpose:** Binds NaN payload parser for narrow `float` (`__strtof_nan`).
- **Important symbols/config:** includes narrow config + float type-macro header.
- **Dependencies:** `strtod_nan_main.c`.
- **Integration role:** Helper for `strtof_l` NaN handling.
- **Risks/study notes:** Payload bit-width differs from double; macro header controls that mapping.

### FILE: `sources/base-system/glibc/stdlib/strtol.c`
- **Purpose:** Public wrappers for integer parsing (`strtol` family template).
- **Important symbols/config:** macro-parameterized by `UNSIGNED`, `QUAD`, `USE_WIDE_CHAR`; provides both legacy and C23 binary-prefix behavior (`__isoc23_*`).
- **Dependencies:** locale + `strtol_l` internal worker.
- **Integration role:** ABI entry points and symbol aliases across signed/unsigned and width variants.
- **Risks/study notes:** Behavior differences between legacy and C23 paths can be subtle for `0b` prefixes.

### FILE: `sources/base-system/glibc/stdlib/strtol_l.c`
- **Purpose:** Core locale-aware integer parsing implementation for all strto* integer variants.
- **Important symbols/config:** handles base detection, optional grouping checks, overflow cutoff tables, optional `0b` support (via `bin_cst`), signed/unsigned templating.
- **Dependencies:** ctype/wctype locale APIs, grouping helpers, precomputed max/rem tables.
- **Integration role:** Single parsing engine reused by `strtol/strtoul/strtoll/strtoull` and wide-char forms.
- **Risks/study notes:** Overflow boundary logic and grouping parsing are key correctness hotspots; base-prefix no-conversion edge cases explicitly handled.

### FILE: `sources/base-system/glibc/stdlib/strtold.c`
- **Purpose:** Instantiates `strtold` via `strtod.c`.
- **Important symbols/config:** long-double optional-math handling (`__LONG_DOUBLE_MATH_OPTIONAL`), aliasing to `strtof128`/`strtof64x` when applicable.
- **Dependencies:** `strtod.c`, long-double option machinery.
- **Integration role:** Extended-precision parse entry with compatibility symbol plumbing.
- **Risks/study notes:** Architecture-specific long-double semantics and symbol versioning are easy to misconfigure.

### FILE: `sources/base-system/glibc/stdlib/strtold_l.c`
- **Purpose:** Fallback locale-aware `strtold_l` implementation when `long double` equals `double`.
- **Important symbols/config:** forwards to internal `__strtod_l` worker.
- **Dependencies:** locale + double parser internals.
- **Integration role:** Avoids duplicate algorithm when long double has no extra precision.
- **Risks/study notes:** If architecture unexpectedly has distinct long double, this forwarding would be incorrect (guarded by build config).

### FILE: `sources/base-system/glibc/stdlib/strtold_nan.c`
- **Purpose:** Binds NaN payload parser for narrow `long double` when distinct.
- **Important symbols/config:** skipped under `__NO_LONG_DOUBLE_MATH`.
- **Dependencies:** narrow NaN template + long-double type macro header.
- **Integration role:** Completes NaN parsing support for long-double parser.
- **Risks/study notes:** Conditionally compiled; dead code risk on platforms where unused.

### FILE: `sources/base-system/glibc/stdlib/strtoll.c`
- **Purpose:** Instantiates signed 64-bit parser (`strtoll`) by including `strtol.c` with `QUAD=1`.
- **Important symbols/config:** compatibility alias `strtoq`; aliases to `strtoimax` and C23 equivalents.
- **Dependencies:** `strtol.c` template and shared libc compatibility framework.
- **Integration role:** 64-bit signed integer API and legacy compatibility.
- **Risks/study notes:** Symbol-compat blocks are ABI-critical for old binaries.

### FILE: `sources/base-system/glibc/stdlib/strtoll_l.c`
- **Purpose:** Instantiates locale-aware `strtoll_l` from `strtol_l.c` (`QUAD=1`).
- **Important symbols/config:** external declaration for internal worker signature incl. `bool` C23 flag.
- **Dependencies:** `strtol_l.c`.
- **Integration role:** Locale-specific 64-bit signed parser.
- **Risks/study notes:** Template reuse means any strtol core bug propagates.

### FILE: `sources/base-system/glibc/stdlib/strtoul.c`
- **Purpose:** Instantiates unsigned long parser from `strtol.c` (`UNSIGNED=1`).
- **Important symbols/config:** minimal wrapper include.
- **Dependencies:** `strtol.c`.
- **Integration role:** Provides `strtoul` and related internal symbols.
- **Risks/study notes:** Shares all edge-case behavior with signed engine except range semantics.

### FILE: `sources/base-system/glibc/stdlib/strtoul_l.c`
- **Purpose:** Instantiates locale-aware `strtoul_l` from `strtol_l.c` (`UNSIGNED=1`).
- **Important symbols/config:** internal worker declaration with grouping/C23 flag.
- **Dependencies:** `strtol_l.c`.
- **Integration role:** Unsigned locale parsing endpoint.
- **Risks/study notes:** Overflow and prefix behavior should be validated against unsigned expectations.

### FILE: `sources/base-system/glibc/stdlib/strtoull.c`
- **Purpose:** Instantiates unsigned long long parser (`QUAD=1`) via `strtoul.c`.
- **Important symbols/config:** compat alias to `strtouq`, alias to `strtoumax` and C23 pair.
- **Dependencies:** template chain (`strtoul.c`→`strtol.c`).
- **Integration role:** 64-bit unsigned parsing API.
- **Risks/study notes:** Legacy alias stability matters for old applications.

### FILE: `sources/base-system/glibc/stdlib/strtoull_l.c`
- **Purpose:** Instantiates locale-aware unsigned long long parser.
- **Important symbols/config:** `QUAD=1`, `UNSIGNED=1`; includes `strtol_l.c`.
- **Dependencies:** `strtol_l.c`.
- **Integration role:** Locale-aware 64-bit unsigned endpoint.
- **Risks/study notes:** Same shared-core risk profile as other strto* variants.

### FILE: `sources/base-system/glibc/stdlib/sub_n.c`
- **Purpose:** GMP limb routine `mpn_sub_n`: subtract equal-length limb vectors.
- **Important symbols/config:** negative-index loop optimization, carry/borrow tracking via `cy`.
- **Dependencies:** `gmp.h`, `gmp-impl.h`.
- **Integration role:** Low-level arithmetic primitive used by higher mpn operations and FP parsing code.
- **Risks/study notes:** Tight arithmetic loop; any borrow logic bug corrupts big-int computations.

### FILE: `sources/base-system/glibc/stdlib/submul_1.c`
- **Purpose:** GMP routine `mpn_submul_1`: multiply vector by one limb and subtract from result.
- **Important symbols/config:** uses `umul_ppmm`, carry propagation across multiply/add/subtract.
- **Dependencies:** `gmp.h`, `gmp-impl.h`.
- **Integration role:** Core helper for long-division/multiprecision routines.
- **Risks/study notes:** Performance-critical and sensitive to carry correctness on all limb sizes.

### FILE: `sources/base-system/glibc/stdlib/swapcontext.c`
- **Purpose:** Stub `swapcontext` implementation.
- **Important symbols/config:** always sets `errno=ENOSYS`, returns `-1`; `stub_warning`.
- **Dependencies:** `<ucontext.h>`, errno machinery.
- **Integration role:** Placeholder where architecture-specific implementation is absent.
- **Risks/study notes:** Runtime feature absence; callers must handle ENOSYS fallback.

### FILE: `sources/base-system/glibc/stdlib/system.c`
- **Purpose:** Stub `system`/`__libc_system`.
- **Important symbols/config:** `line==NULL` returns 0 (“no command processor”), otherwise ENOSYS/-1; weak alias to `system`.
- **Dependencies:** `<stdlib.h>`, errno.
- **Integration role:** Generic fallback when no real system() backend is present.
- **Risks/study notes:** Security/functionality expectations differ from full implementations; this is intentionally nonfunctional.

### FILE: `sources/base-system/glibc/stdlib/tens_in_limb.c`
- **Purpose:** Defines `_tens_in_limb` lookup table for powers of 10 fitting one GMP limb.
- **Important symbols/config:** `BITS_PER_MP_LIMB` selects table length/constants; compile-time errors for unsupported sizes.
- **Dependencies:** `gmp.h`.
- **Integration role:** Used by decimal-to-mpn conversion (`strtod_l` helpers).
- **Risks/study notes:** Table completeness must match limb width assumptions.

### FILE: `sources/base-system/glibc/stdlib/test-a64l.c`
- **Purpose:** Functional test for `a64l` and `l64a` roundtrip behavior.
- **Important symbols/config:** fixed vector of string/value pairs including edge sizes.
- **Dependencies:** test skeleton, stdlib/stdio/string.
- **Integration role:** Regression guard for base-64 conversion utilities.
- **Risks/study notes:** Uses static storage from `l64a`; serial invocation is expected.

### FILE: `sources/base-system/glibc/stdlib/test-at_quick_exit-race.c`
- **Purpose:** Race reproducer for `at_quick_exit` registration vs `quick_exit`.
- **Important symbols/config:** defines macros consumed by shared race harness.
- **Dependencies:** `test-atexit-race-common.c`.
- **Integration role:** Variant-specific adapter for common stress logic.
- **Risks/study notes:** High-thread stress may expose scheduler/VM limits, not just logic bugs.

### FILE: `sources/base-system/glibc/stdlib/test-atexit-race-common.c`
- **Purpose:** Shared stress test for destructor-registration race bugs (BZ 14333).
- **Important symbols/config:** 1024 detached threads each register 1024 handlers; reduced thread stack to avoid VM exhaustion.
- **Dependencies:** support threading wrappers/test-driver.
- **Integration role:** Core harness reused for `atexit`, `on_exit`, `at_quick_exit`, `__cxa_atexit` tests.
- **Risks/study notes:** Intentionally heavy; failures may be intermittent without enough parallel pressure.

### FILE: `sources/base-system/glibc/stdlib/test-atexit-race.c`
- **Purpose:** `atexit`/`exit` race variant.
- **Important symbols/config:** macro binds `CALL_ATEXIT` to `atexit`.
- **Dependencies:** common race harness.
- **Integration role:** Validates standard exit-handler path under contention.
- **Risks/study notes:** Expects clean termination, not specific output.

### FILE: `sources/base-system/glibc/stdlib/test-atexit-recursive.c`
- **Purpose:** Ensures handlers registered by an executing handler are still executed (BZ 27749).
- **Important symbols/config:** `atexit_recursive` adds `atexit_cb` and terminal `_exit(1)` handler; fork loop for repetition.
- **Dependencies:** support check/xunistd, wait macros.
- **Integration role:** Regression for recursive-registration ordering semantics.
- **Risks/study notes:** Uses process isolation to keep each run deterministic.

### FILE: `sources/base-system/glibc/stdlib/test-bz22786.c`
- **Purpose:** Reproduces `realpath` overflow/OOM bug with extremely long input paths (BZ 22786).
- **Important symbols/config:** path length near `INT_MAX`; accepts `ENOMEM` or `ENAMETOOLONG`; can trigger OOM.
- **Dependencies:** support temp-dir/blob tools.
- **Integration role:** Safety regression test for path-length handling.
- **Risks/study notes:** Resource-intensive; explicitly wraps OOM acceptance.

### FILE: `sources/base-system/glibc/stdlib/test-canon.c`
- **Purpose:** Broad `realpath` behavior test suite (normalization, symlinks, loops, ENOENT/ENOTDIR/ELOOP, `resolved=NULL`).
- **Important symbols/config:** table-driven cases; compares against cwd-relative expectations.
- **Dependencies:** temp symlinks/filesystem ops + test skeleton.
- **Integration role:** Core canonicalization correctness/regression coverage.
- **Risks/study notes:** Depends on running in expected directory layout (`stdlib`).

### FILE: `sources/base-system/glibc/stdlib/test-canon2.c`
- **Purpose:** Circular symlink test for `canonicalize_file_name` expecting `ELOOP`.
- **Important symbols/config:** prep creates reciprocal symlinks using `mktemp` names.
- **Dependencies:** test skeleton temp-file helpers.
- **Integration role:** Specific loop-detection regression.
- **Risks/study notes:** Uses `mktemp` (unsafe generally) but acceptable in controlled test harness.

### FILE: `sources/base-system/glibc/stdlib/test-cxa_atexit-race.c`
- **Purpose:** Race test variant for `__cxa_atexit` vs `exit`.
- **Important symbols/config:** custom no-op callback signature `(void*)`.
- **Dependencies:** shared race harness.
- **Integration role:** Covers C++/DSO destructor registration path.
- **Risks/study notes:** Exercises internal API directly; validates thread-safety of low-level destructor list.

### FILE: `sources/base-system/glibc/stdlib/test-cxa_atexit-race2.c`
- **Purpose:** Additional destructor race test ensuring no duplicate callback invocations (BZ 27749 context).
- **Important symbols/config:** atomic counters; background registration; callback checks previous arg uniqueness.
- **Dependencies:** threads, atomics, fork/wait support wrappers.
- **Integration role:** Detects double-call race in destructor execution.
- **Risks/study notes:** Relies on heavy concurrency and process repetition for reproducing rare races.

### FILE: `sources/base-system/glibc/stdlib/test-dlclose-exit-race-helper.c`
- **Purpose:** DSO helper for exit/dlclose race test; registers two `__cxa_atexit` callbacks in constructor.
- **Important symbols/config:** semaphores `order1/order2` coordinate callback ordering; mutex-protected duplicate-call check in `second`.
- **Dependencies:** semaphores, support thread/check utilities, weak `__dso_handle`.
- **Integration role:** Shared object loaded by main test to exercise DSO-specific destructor path.
- **Risks/study notes:** Correct happens-before sequencing is central to catching double-call bugs.

### FILE: `sources/base-system/glibc/stdlib/test-dlclose-exit-race.c`
- **Purpose:** Main race test for concurrent `dlclose` and `exit` (BZ 22180).
- **Important symbols/config:** launches `exit_thread`; loads helper DSO; uses semaphores to force overlap.
- **Dependencies:** xdlopen/xdlclose wrappers, pthread/semaphore, support checks.
- **Integration role:** End-to-end validation of destructor execution once-only under cross-thread teardown races.
- **Risks/study notes:** If thread creation fails, test explicitly avoids deadlock by posting semaphore.

### FILE: `sources/base-system/glibc/stdlib/test-on_exit-race.c`
- **Purpose:** Race variant for `on_exit` registrations.
- **Important symbols/config:** macro binds `CALL_ATEXIT` to `on_exit`.
- **Dependencies:** shared race harness.
- **Integration role:** Covers legacy `on_exit` path.
- **Risks/study notes:** Same stress characteristics as other race variants.

### FILE: `sources/base-system/glibc/stdlib/testdiv.c`
- **Purpose:** Manual test utility for `div` arithmetic identity (`i == quot*j + rem`).
- **Important symbols/config:** reads integer pairs from stdin.
- **Dependencies:** stdio/stdlib.
- **Integration role:** Simple sanity check, likely historic/local testing aid.
- **Risks/study notes:** No guard for division-by-zero input; assumes valid test data.

### FILE: `sources/base-system/glibc/stdlib/testdiv.input`
- **Purpose:** Input fixture for `testdiv`.
- **Important symbols/config:** two cases: `10 3`, `-10 3`.
- **Dependencies:** consumed by test harness/scripts.
- **Integration role:** Basic positive/negative division coverage.
- **Risks/study notes:** Very limited edge-case coverage.

### FILE: `sources/base-system/glibc/stdlib/testmb.c`
- **Purpose:** Basic multibyte/wide-char conversion smoke test (`mbstowcs`, `wcstombs`, `mblen`, `mbtowc`, `wctomb`).
- **Important symbols/config:** uses `MB_CUR_MAX`; checks success conditions and round-trip for `'x'`.
- **Dependencies:** stdio/stdlib locale-sensitive runtime.
- **Integration role:** Legacy functional test for core multibyte APIs.
- **Risks/study notes:** Locale assumptions are implicit; may be environment-sensitive.

### FILE: `sources/base-system/glibc/stdlib/testmb2.c`
- **Purpose:** UTF-8 conversion test with explicit locale setup (`de_DE.UTF-8`).
- **Important symbols/config:** validates `mbtowc` with finite and huge `n` (`SIZE_MAX`) for same byte sequence.
- **Dependencies:** locale support availability.
- **Integration role:** Regression guard for byte-count handling in `mbtowc`.
- **Risks/study notes:** Fails early if locale missing on test system.

### FILE: `sources/base-system/glibc/stdlib/testrand.c`
- **Purpose:** Verifies C standard requirement: `rand()` initial sequence equals `srand(1)` sequence.
- **Important symbols/config:** compares first two outputs pre/post seeding.
- **Dependencies:** stdlib/stdio RNG.
- **Integration role:** Contract test for `rand` initialization behavior.
- **Risks/study notes:** Only checks first two values and non-negativity.

### FILE: `sources/base-system/glibc/stdlib/testsort.c`
- **Purpose:** Random-string generation + `qsort` exercise.
- **Important symbols/config:** deterministic seed (`srandom(1)`), `compare` uses `strcmp`.
- **Dependencies:** stdlib/string/stdio.
- **Integration role:** Lightweight stress of sorting interface on pointer arrays.
- **Risks/study notes:** Not a strict verifier (prints sorted output, no explicit order assertions).

### FILE: `sources/base-system/glibc/stdlib/tst-abs.c`
- **Purpose:** Systematic tests for `abs` over edge and sampled ranges.
- **Important symbols/config:** checks around `INT_MIN+1`, `INT_MAX`, and stepwise scans by prime stride.
- **Dependencies:** support/check framework.
- **Integration role:** Regression for integer absolute value behavior.
- **Risks/study notes:** Avoids undefined `abs(INT_MIN)` explicitly.

### FILE: `sources/base-system/glibc/stdlib/tst-arc4random-fork.c`
- **Purpose:** Ensures forked processes produce distinct random streams.
- **Important symbols/config:** multiple runs/processes; tests `arc4random`, `arc4random_buf`, `arc4random_uniform`; sorts results to detect duplicates.
- **Dependencies:** shared-memory barrier, fork/wait wrappers, support check utilities.
- **Integration role:** Validates RNG reseeding/stream separation across process boundaries.
- **Risks/study notes:** Statistical false positives are very unlikely but theoretically possible.

### FILE: `sources/base-system/glibc/stdlib/tst-arc4random-stats.c`
- **Purpose:** Statistical sanity test for arc4random family; looks for “stuck” byte values in key positions.
- **Important symbols/config:** generates 12k keys; checks every byte value appears at each position.
- **Dependencies:** support check/logging.
- **Integration role:** Detects gross distribution or state-update bugs.
- **Risks/study notes:** Not full randomness certification; targeted heuristic for catastrophic defects.

### FILE: `sources/base-system/glibc/stdlib/tst-arc4random-thread.c`
- **Purpose:** Concurrency stress test for randomness uniqueness across many threads and concurrent fork activity.
- **Important symbols/config:** dynamic blob collection, duplicate detection via sort/memcmp, includes all-zero guard.
- **Dependencies:** support threading/shared-subprocess utilities.
- **Integration role:** Validates thread/process safety and stream independence under high contention.
- **Risks/study notes:** Heavy/non-deterministic workload; may expose timing/resource issues.

### FILE: `sources/base-system/glibc/stdlib/tst-at_quick_exit.c`
- **Purpose:** Verifies LIFO ordering for `at_quick_exit` handlers.
- **Important symbols/config:** binds generic harness macros `ATEXIT`/`EXIT` to quick-exit APIs.
- **Dependencies:** `tst-atexit-common.c`.
- **Integration role:** Quick-exit variant of shared ordering test.
- **Risks/study notes:** Inherits all expectations from common harness.

### FILE: `sources/base-system/glibc/stdlib/tst-atexit-common.c`
- **Purpose:** Shared correctness test for exit-handler ordering and inheritance across `fork`.
- **Important symbols/config:** expected sequence string, recursive registrations (`fn2` registers `fn1`, etc.), final verifier exits with status.
- **Dependencies:** fork/wait and test-driver support.
- **Integration role:** Reused by `tst-atexit`, `tst-at_quick_exit` (and similar).
- **Risks/study notes:** Sequence is intentionally brittle to detect ordering regressions quickly.

### FILE: `sources/base-system/glibc/stdlib/tst-atexit.c`
- **Purpose:** Verifies LIFO ordering for standard `atexit`.
- **Important symbols/config:** binds common harness macros to `atexit`/`exit`.
- **Dependencies:** `tst-atexit-common.c`.
- **Integration role:** Standard exit-handler ordering regression test.
- **Risks/study notes:** Depends on correct child-process propagation semantics too.

### FILE: `sources/base-system/glibc/stdlib/tst-atof1.c`
- **Purpose:** Checks `atof` accepts hex float syntax (`0x10p-1` -> `8`).
- **Important symbols/config:** compares `%g` rendering.
- **Dependencies:** stdio/stdlib/string + test skeleton.
- **Integration role:** Basic conformance for hex FP input parsing.
- **Risks/study notes:** `%g` formatting differences could affect fragile string comparison if locale or formatting changed.

### FILE: `sources/base-system/glibc/stdlib/tst-atof2.c`
- **Purpose:** Regression set for `atof` around extreme decimal/hex exponents and normalization.
- **Important symbols/config:** table of input/expected `%g` outputs.
- **Dependencies:** stdio/stdlib/string + test skeleton.
- **Integration role:** Protects parser/rounding behavior in near-overflow/underflow regions.
- **Risks/study notes:** Expected strings are exact; formatting engine changes could require updates.

### FILE: `sources/base-system/glibc/stdlib/tst-bsearch.c`
- **Purpose:** Validates `bsearch` correctness and stack alignment assumptions.
- **Important symbols/config:** lookup hit/miss cases; `TEST_STACK_ALIGN` inside comparator.
- **Dependencies:** test skeleton + `tst-stack-align.h`.
- **Integration role:** Regression for functional and ABI-level call alignment behavior.
- **Risks/study notes:** Comparator assumes subtract-based comparison safe for small ints in test range.

### FILE: `sources/base-system/glibc/stdlib/tst-bz20544.c`
- **Purpose:** Ensures `atexit`-family APIs abort/assert on NULL handler pointers (BZ 20544).
- **Important symbols/config:** subprocess capture expects SIGABRT and assertion text.
- **Dependencies:** support subprocess/check framework; alias tricks bypass compiler diagnostics.
- **Integration role:** Hardening test for defensive argument validation.
- **Risks/study notes:** Requires assertions enabled (`!NDEBUG`); otherwise marked unsupported.

### FILE: `sources/base-system/glibc/stdlib/tst-canon-bz26341.c`
- **Purpose:** Verifies `realpath` does not consume path-dependent excessive stack in deep symlink chains (BZ 26341).
- **Important symbols/config:** creates up to `MIN_ELOOP_THRESHOLD` symlinks; runs in small-stack thread with deliberate stack pressure.
- **Dependencies:** support temp/thread utilities, `min-eloop-threshold.h`.
- **Integration role:** Regression for previous alloca-per-symlink stack blowup behavior.
- **Risks/study notes:** Sensitive to platform `PATH_MAX` and thread stack sizing assumptions.

