# Research: sources/gaming/wine/dlls/msvcrt/locale.c

Source group: `group-019178-6baeba755b6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcrt/locale.c`

- **Purpose**: Core MSVCRT locale engine (`setlocale`, `_create_locale`, `localeconv`, LC category state, locale-name/codepage resolution, time/numeric/monetary tables).
- **Important symbols/configuration**:
  - Globals: `MSVCRT_locale`, `MSVCRT__pctype`, `MSVCRT___lc_codepage`, `MSVCRT___lc_handle[]`, `MSVCRT___mb_cur_max`, `initial_locale`.
  - Static C-locale defaults: `cloc_time_data`, `cloc_lconv`, `cloc_clmap`, `cloc_cumap`.
  - Locale parsing/matching: `_country_synonyms`, `remap_synonym()`, `locale_to_sname()`, `find_best_locale_proc()`.
  - Build/version gates: heavy `_MSVCR_VER` branching (notably locale-name behavior and UTF-8 support from newer CRT versions).
- **Dependencies**: Win32 NLS (`GetLocaleInfoEx`, `EnumSystemLocalesEx`, `LocaleNameToLCID`, `LCMapStringW`, `MultiByteToWideChar`), lock layer (`_lock/_unlock`), thread TLS locale structs from `mtdll.h`, MBCS layer (`create_mbcinfo`).
- **Integration role**: Source of truth for per-process/per-thread locale state; feeds character classification/maps, collation, `lconv`, LC_TIME strings, and codepage decisions used by string/multibyte/math formatting APIs.
- **Risks**:
  - Very high refcount/memory ownership complexity across shared category fragments (`free_locinfo()` paths are error-prone).
  - Static return buffers (`construct_lc_all`, `_wsetlocale` temp) are non-reentrant.
  - Partial stubs/FIXMEs around `__crt*` wrappers may diverge from native CRT edge behavior.
  - Locale/codepage parsing corner cases (e.g., UTF-8 handling differs by `_MSVCR_VER`).
- **Study notes**: Read flow in order: `locale_to_sname()` -> `create_locinfo()` -> `setlocale()` -> `update_thread_locale()`; then inspect free paths (`free_locinfo/free_mbcinfo`) to understand lifetime model.

## FILE: `sources/gaming/wine/dlls/msvcrt/lock.c`

- **Purpose**: Internal CRT lock table implementation for `_lock/_unlock` and lock lifecycle.
- **Important symbols/configuration**:
  - `lock_table[_TOTAL_LOCKS]` of `CRITICAL_SECTION` + init flag.
  - Table lock `_LOCKTAB_LOCK` is initialized eagerly; others are lazy-initialized on first `_lock`.
  - `_MSVCR_VER == 110` special `shared_ptr` spin lock helpers.
- **Dependencies**: Win32 sync primitives (`InitializeCriticalSectionEx`, `Enter/LeaveCriticalSection`, `InterlockedCompareExchange`, `Sleep`).
- **Integration role**: Concurrency foundation used by locale, mbcs, stdio, and other CRT shared state.
- **Risks**:
  - No bounds validation on `locknum`.
  - `_unlock` does no ownership/existence checks.
  - Lazy init uses non-atomic `bInit` read; race is mitigated by second check under table lock, but still delicate.
- **Study notes**: Verify lock IDs in headers (`mtdll.h`) and audit callers for balanced `_lock/_unlock`.

## FILE: `sources/gaming/wine/dlls/msvcrt/main.c`

- **Purpose**: DLL entrypoint and subsystem bootstrap/teardown for msvcrt.
- **Important symbols/configuration**:
  - TLS index `msvcrt_tls_index`, helpers `msvcrt_init_tls/free_tls/free_tls_mem`.
  - `DllMain` orchestrates init order: heap -> TLS -> locks -> locale -> optional handler4 -> math/io/args/signals/etc.
  - Version/arch-conditional init blocks (`_MSVCR_VER`, `__x86_64__`).
- **Dependencies**: All major CRT subsystems (`locale`, locks, heap, io, args, signals, math, concurrency), Win32 TLS/heap APIs.
- **Integration role**: Global lifecycle coordinator ensuring thread/process attach/detach hooks connect per-thread buffers and locale/mbc state.
- **Risks**:
  - Heavy work inside `DllMain` (loader-lock-sensitive by nature).
  - Failure cleanup paths are complex and must stay consistent with partial init state.
  - Thread-detach memory cleanup correctness depends on TLS object validity.
- **Study notes**: Track each init function’s inverse in detach path; mismatches here cause leaks or teardown crashes.

## FILE: `sources/gaming/wine/dlls/msvcrt/math.c`

- **Purpose**: Large compatibility layer for CRT math APIs, FP environment control, math error handling, and arch-specific assembly glue.
- **Important symbols/configuration**:
  - Error pipeline: `_matherr`, `math_error()`, `__setusermatherr`, thread `errno`/`fpecode`.
  - FP control/status core: `_setfp`, `_setfp_sse`, `_control87/_controlfp/_controlfp_s`, `_statusfp`, `_clearfp`, `_fpreset`.
  - C99 fenv bridge: `fegetenv/fesetenv/feclearexcept/...`, `fenv_encode/decode`.
  - SIMD/CPU toggles: `sse2_supported`, `sse2_enabled`, `_set_SSE2_enable`.
  - Many `_MSVCR_VER` and arch (`i386/x64/arm/aarch64`) branches.
- **Dependencies**: libc math/fenv, Win exceptions (`RaiseException`), CPU feature APIs, inline/standalone assembly via `wine/asm.h`, TLS/thread error state.
- **Integration role**: Ensures runtime-compatible math semantics across CRT versions and architectures, including ABI quirks (`_CI*`, i386 return conventions, SSE wrappers).
- **Risks**:
  - Numerous `FIXME`/partial stubs (`__crt*`, FMA toggles, old FDIV workaround stubs).
  - Extremely branch-heavy arch/version matrix is regression-prone.
  - Fixed-size conversion buffers in `_ecvt/_fcvt` family may differ from native limits/rounding corner cases.
- **Study notes**: Separate analysis by subsystem: (1) error semantics, (2) FP env ops, (3) per-function wrappers, (4) legacy ABI stubs.

## FILE: `sources/gaming/wine/dlls/msvcrt/mathf.c`

- **Purpose**: Lightweight float helper/import-lib shims for older CRTs and platforms lacking native float symbol coverage.
- **Important symbols/configuration**:
  - Float wrappers (`sinf/cosf/...`) delegating to double versions under `__i386__` or old `_MSVCR_VER`.
  - Compat functions for older CRTs: `exp2/exp2f`, `trunc/truncf`.
  - `__ASM_GLOBAL_IMPORT` exports for import-lib symbol plumbing.
- **Dependencies**: libm scalar functions, `corecrt.h`, Wine asm import macros.
- **Integration role**: ABI/link-time compatibility layer, not a full algorithm implementation unit.
- **Risks**:
  - Precision/behavior may differ slightly when float funcs forward to double funcs.
  - Behavior is highly conditional on build target/version macros.
- **Study notes**: Treat as symbol-compat glue; correctness mostly depends on underlying math.c/libm behavior.

## FILE: `sources/gaming/wine/dlls/msvcrt/mbcs.c`

- **Purpose**: MBCS runtime implementation (codepage state, char classification, mb-string operations, conversions, secure `_s` variants).
- **Important symbols/configuration**:
  - Global tables/state: `MSVCRT_mbctype[257]`, `g_cpextrainfo` (trail-byte ranges), CP932 mapping tables (`mbbtombc_932`, etc.).
  - Core builder: `create_mbcinfo()` computes per-codepage lead/trail/classification/case maps.
  - Runtime switch: `_setmbcp/_getmbcp`, plus large API surface for `_mbs*`, `_mbc*`, `_ismb*`, `mbtowc/mbrtowc/mbstowcs/...`.
  - Mixed semantics: many APIs use MBCS codepage (`mbcinfo`), others intentionally use locale codepage (`locinfo`).
- **Dependencies**: Locale layer (`get_locinfo/get_mbcinfo`, `locale_to_sname`, locks), Win32 NLS transforms (`MultiByteToWideChar`, `LCMapStringW`, `GetStringTypeW`, `CompareStringA`), CRT PMT/errno handling.
- **Integration role**: Provides legacy multibyte behavior required by Windows apps, especially DBCS and CP932-specific compatibility.
- **Risks**:
  - CP-specific hardcoded behavior (notably CP932) and fallback assumptions for unknown DBCS trail bytes.
  - Many boundary-sensitive routines (lead/trail splitting, byte vs char counts) are easy to break.
  - Some functions intentionally emulate native bugs; refactors can accidentally “fix” expected behavior.
  - Mixed use of locale vs mbcp can cause surprising behavior differences.
- **Study notes**: Start with `create_mbcinfo()` and `_setmbcp()`; then group APIs by category (classification, copy/concat, compare/collate, conversion) and track whether they key off `mbcinfo` or `locinfo`.

