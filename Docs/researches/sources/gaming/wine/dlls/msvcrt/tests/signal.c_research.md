# Research: sources/gaming/wine/dlls/msvcrt/tests/signal.c

Source group: `group-019183-b8b438a00011`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/tests/heap.c`
- **Purpose:** Validates MSVCRT heap semantics in Wine: aligned allocation APIs, small-block heap threshold APIs, zero-size `malloc/realloc/calloc`, and `_get_heap_handle`.
- **Important symbols/config:** `test_aligned*`, `test_sbheap`, `test_malloc`, `test_calloc`, `test__get_heap_handle`; dynamic imports via `GetProcAddress` (`_aligned_*`, `_set/_get_sbh_threshold`); uses `broken()/win_skip/skip` for version-dependent behavior.
- **Dependencies:** `msvcrt.dll` exports, Win32 loader APIs (`GetModuleHandleA`, `GetProcAddress`), Wine test macros (`ok`, `trace`, `winetest_debug`), C runtime (`errno`, `EINVAL`, `ENOMEM`).
- **Integration role:** Acts as behavioral contract for Wine’s CRT heap layer, especially edge-case compatibility with Windows across old/new CRT variants and 32-bit vs 64-bit.
- **Risks:**  
  - Heavy OS/version sensitivity (`broken()` paths, optional exports).  
  - Alignment and offset edge-cases can silently regress if allocator metadata layout changes.  
  - Some assertions depend on exact errno behavior and structure/alignment assumptions.
- **Study notes:** Focus on expected success/failure matrix: power-of-two alignment, `offset < size`, realloc data preservation (`memcmp`), SBH threshold rounding to 16-byte boundaries on 32-bit, and special handling where `_set_sbh_threshold` is effectively unsupported on 64-bit.

## `sources/gaming/wine/dlls/msvcrt/tests/locale.c`
- **Purpose:** Exhaustive locale behavior verification: `setlocale` alias mapping, locale-dependent classification/casing internals, thread locale defaults, and `_locale_t` internals.
- **Important symbols/config:** `init()` loads optional CRT entrypoints (`__crtGetStringTypeW`, `___mb_cur_max_func`, `__p___mb_cur_max`, `_create_locale`, `_wcsicmp_l`); large `test_setlocale` alias table; `_Gettnames` structure validation; `test_locale_info` inspects `pthreadlocinfo` fields directly.
- **Dependencies:** WinNLS APIs (`GetLocaleInfoA`, `GetStringTypeW`, codepage APIs), threading (`_beginthreadex`), CRT locale internals (`_locale_t`, `pthreadlocinfo`), Wine `broken()/win_skip`.
- **Integration role:** Defines compatibility surface for Wine’s locale parser and locale data plumbing, including legacy aliases and codepage resolution.
- **Risks:**  
  - Highly environment-dependent (installed locales, user/system language, Windows version naming changes).  
  - Relies on internal struct layout/semantics (`locinfo` fields), fragile across CRT generations.  
  - Many acceptable alternatives (`broken`) can mask subtle regressions.
- **Study notes:** Prioritize: alias normalization behavior, `.ACP/.OCP` handling, `_Gettnames` payload consistency, multibyte width switching with Chinese locales, and `_locale_t` comparison cases where codepage changes should/shouldn’t alter ctype maps and locale handles.

## `sources/gaming/wine/dlls/msvcrt/tests/misc.c`
- **Purpose:** Covers mixed CRT APIs not grouped elsewhere: secure/errno helpers, `$I10_OUTPUT`, process pipe behavior, sort/search APIs, math edge cases, and thread lifecycle semantics.
- **Important symbols/config:** Function-pointer init for optional exports; large `I10_OUTPUT_tests`; `test__popen` child-mode dispatch via `winetest_get_mainargs`; `test_qsort_s` comparator-trace expectations; NaN bit-preservation checks (`eq_nan`, `eq_nanf`); `_beginthread/_beginthreadex` handle-close behavior tests.
- **Dependencies:** `msvcrt.dll`, file/process/thread APIs, math library behavior (`atan/exp/tanh`, NaN/Inf), low-level CRT globals (`errno`, `_doserrno`), Wine `todo_wine_if`.
- **Integration role:** Regression net for many sharp compatibility edges where app behavior depends on undocumented or legacy CRT quirks.
- **Risks:**  
  - Concurrency/timing sensitivity (`Sleep`, wait semantics).  
  - Bit-pattern NaN expectations may vary by architecture/compiler FP handling.  
  - Child-process tests depend on command-line dispatch correctness.
- **Study notes:** Key high-value cases: invalid-parameter return conventions, `_pclose` status propagation, qsort algorithm-observable comparator order expectations, and distinction between `_beginthread` vs `_beginthreadex` handle ownership semantics.

## `sources/gaming/wine/dlls/msvcrt/tests/printf.c`
- **Purpose:** Conformance suite for `printf`-family behavior across ANSI/wide/secure/positional variants and conversion helpers (`_ecvt/_fcvt` families).
- **Important symbols/config:** `_CRT_NON_CONFORMING_SWPRINTFS` to force legacy signature behavior; huge table-driven `test_sprintf`; dynamic loading of `_vscprintf`, `_vsnwprintf_s`, `_vsprintf_p`, `_set_output_format`; helper wrappers for varargs APIs.
- **Dependencies:** CRT formatting internals, locale (`setlocale` with Japanese codepage), Win32 string structs (`ANSI_STRING`, `UNICODE_STRING`), file I/O for `fprintf` roundtrips.
- **Integration role:** Core compatibility guardrail for format-string parsing, numeric rendering, pointer width formatting (32/64-bit), and safe/truncating API semantics.
- **Risks:**  
  - Extremely version-sensitive output text for NaN/Inf, exponent width, and nonstandard specifiers.  
  - Locale/codepage-dependent `%c/%C/%S/%Z` behavior.  
  - Some tests intentionally accept alternative outputs (`broken`, `todo_wine_if`), reducing strictness.
- **Study notes:** Track clusters: legacy length modifiers (`I64`, `I32`, `z/t/j`), alternate form/flags interactions, secure truncation return values, and consistency between legacy and `_s`/`_p` families.

## `sources/gaming/wine/dlls/msvcrt/tests/scanf.c`
- **Purpose:** Verifies `scanf`-family parsing semantics for file/string/wide/secure variants, including many nonstandard and edge tokenization cases.
- **Important symbols/config:** `test_fscanf`, large `test_sscanf`, `test_sscanf_s`, `test_swscanf`, `test_swscanf_s`; uses runtime-resolved `sprintf/sscanf` to bypass compiler builtins.
- **Dependencies:** CRT parser behavior, temporary file I/O, wide-char scanning, secure-scan argument-size rules (`sscanf_s`, `swscanf_s`).
- **Integration role:** Ensures Wine’s input parser matches Windows CRT quirks (pointer parsing, scansets, `%n`, width/length modifier oddities, signed parsing for `%x/%o/%u` paths).
- **Risks:**  
  - Tests rely on historically quirky behavior that is not strictly ISO C.  
  - Architecture-dependent pointer-width expectations in `%p/%jx` paths.  
  - Some legacy Windows deviations accepted via `broken()`.
- **Study notes:** High-impact areas: `%p` acceptance rules, scanset range parsing (`%[...]` edge forms), `%n` conversion-count semantics, secure API truncation/failure behavior, and unusual width-modifier parsing (`%02hd`, `%h02d`, etc.).

## `sources/gaming/wine/dlls/msvcrt/tests/signal.c`
- **Purpose:** Minimal signal-layer verification, especially handler installation/raising and `__pxcptinfoptrs()` behavior under different signals.
- **Important symbols/config:** Global `test_value`; `sighandler` inspects `__pxcptinfoptrs()` contents for `SIGABRT` vs `SIGSEGV`; tests `signal`, `raise`, and pointer persistence.
- **Dependencies:** CRT signal implementation, Win32 base types, Wine test framework.
- **Integration role:** Confirms Wine CRT bridges signal delivery and exception-pointer state in a Windows-compatible way.
- **Risks:**  
  - Signal semantics are implementation-specific and easy to diverge from native CRT behavior.  
  - Assumes specific `__pxcptinfoptrs` state transitions that may differ across CRT versions.
- **Study notes:** Main contract here: `SIGSEGV` handler sees `*__pxcptinfoptrs()==NULL`, `SIGABRT` sees preserved marker, and explicit raises should not clobber stored pointer unexpectedly.

