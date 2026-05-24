# Research: sources/gaming/wine/libs/c++/src/support/win32/thread_win32.cpp

Source group: `group-020011-38e15c1af296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/c++/src/support/win32/locale_win32.cpp`
- **Purpose**: Implements Windows-side libc++ locale compatibility wrappers (`*_l` behavior) when POSIX-style locale APIs are missing/incomplete.
- **Important symbols/config**:
  - `newlocale(int mask, const char* locale, locale_t base)`: currently ignores `mask` and `base`; always uses `_create_locale(LC_ALL, locale)`.
  - `MB_CUR_MAX_L(locale_t)`: uses `___mb_cur_max_l_func` on `_LIBCPP_MSVCRT`, otherwise swaps active locale via `__libcpp_locale_guard`.
  - Wrapper funcs (`localeconv_l`, `mbrlen_l`, `mbsrtowcs_l`, `wcrtomb_l`, `mbrtowc_l`, `mbsnrtowcs_l`, `wcsnrtombs_l`, `btowc_l`, `wctob_l`) all run under locale guard.
  - Formatting wrappers: `snprintf_l`, `asprintf_l`, `vasprintf_l` with locale guard + `__libcpp_vasprintf`.
  - Non-MS VCRT fallbacks for `strtof_l`, `strtold_l`.
- **Dependencies**:
  - `locale_win32.h` declarations/macros.
  - libc++ internal `std::__libcpp_locale_guard`.
  - CRT locale APIs (`_create_locale`, `MB_CUR_MAX`, conversion/formatting funcs).
- **Integration role**: Bridge layer used by libc++ internals to provide uniform locale-aware primitives on Win32.
- **Risks/limitations**:
  - `newlocale` semantic mismatch (ignores mask/base); explicitly marked FIXME.
  - Correctness depends on temporary locale switching behavior in guard; potential thread/partial-locale edge cases on Windows.
  - Variadic formatting reliability tied to underlying CRT behavior.
- **Study notes**:
  - Track where `newlocale` mask/base semantics are expected by callers.
  - Verify `_LIBCPP_MSVCRT` vs non-`_LIBCPP_MSVCRT` build paths in this Wine tree.

---

### `sources/gaming/wine/libs/c++/src/support/win32/locale_win32.h`
- **Purpose**: Declares and maps Win32 locale APIs to libc++ expected interfaces/macros.
- **Important symbols/config**:
  - Locale mask macros (`LC_*_MASK`, `LC_ALL_MASK`) mapped to MS CRT `_M_*`.
  - `freelocale` macro to `_free_locale`; custom `newlocale` declaration.
  - Windows prefixed mappings (`mbtowc_l`, `strtoll_l`, `strtod_l`, etc.).
  - Conditional `strtof_l`/`strtold_l`: macro map on `_LIBCPP_MSVCRT`, local declarations otherwise.
  - Variadic macro shims with argument reordering (`sscanf_l`, `sprintf_l`, `vsnprintf_l`) to match libc++ call shape.
  - libc++ adapter macros (`__libcpp_*`) used by internal code.
  - Inline fallbacks: `isblank_l`, `iswblank_l` ignore locale (FIXME comment).
- **Dependencies**:
  - `__config`, CRT headers/types (`locale_t`, `mbstate_t`, `va_list`, etc.).
  - Implementations in `locale_win32.cpp` and `support.cpp` for missing functions.
- **Integration role**: Central compatibility header that normalizes Windows CRT naming/signatures to libc++ internal expectations.
- **Risks/limitations**:
  - Macro-heavy indirection can hide ABI/signature mismatches.
  - `isblank_l`/`iswblank_l` are locale-insensitive by design here.
  - Correctness depends on toolchain/CRT version differences (`_LIBCPP_MSVCRT` split).
- **Study notes**:
  - Good anchor file for tracing all locale-related portability hooks in this subtree.
  - Validate macro argument order carefully when debugging formatting/scan issues.

---

### `sources/gaming/wine/libs/c++/src/support/win32/support.cpp`
- **Purpose**: Supplies missing utility implementations for Win32 libc++ support (`__libcpp_vasprintf`, `mbsnrtowcs`, `wcsnrtombs`).
- **Important symbols/config**:
  - `__libcpp_vasprintf`: two-pass `_vsnprintf` allocation path; returns allocated `char*` via `malloc`.
  - `mbsnrtowcs`: incremental `mbrtowc` conversion with bounded source bytes/destination chars.
  - `wcsnrtombs`: incremental `wcrtomb_s` conversion with source-char and dest-byte limits; maps errors to `errno`.
- **Dependencies**:
  - CRT conversion/formatting (`_vsnprintf`, `mbrtowc`, `wcrtomb_s`), C memory/error facilities.
  - Declarations consumed from `locale_win32.h`.
- **Integration role**: Fills libc++ portability gaps where Win32 CRT lacks direct POSIX equivalents.
- **Risks/limitations**:
  - `__libcpp_vasprintf` reuses one `va_list` twice; on many ABIs this is unsafe without `va_copy`.
  - `_vsnprintf(NULL,0,...)` behavior can be CRT-version-sensitive.
  - Conversion routines have subtle state/error behavior; edge-case regressions likely around incomplete multibyte sequences.
- **Study notes**:
  - High-value target for tests around non-ASCII and stateful encodings.
  - Audit `va_list` handling against current compiler/CRT guarantees.

---

### `sources/gaming/wine/libs/c++/src/support/win32/thread_win32.cpp`
- **Purpose**: Implements libc++ threading backend on Windows (`mutex`, `condvar`, `once`, threads, TLS).
- **Important symbols/config**:
  - ABI/layout guards: `static_assert` size/alignment checks between libc++ opaque types and Win32 primitives (`SRWLOCK`, `CRITICAL_SECTION`, etc.).
  - Mutex/recursive mutex wrappers over SRW lock and critical section APIs.
  - Condvar wrappers using `SleepConditionVariableSRW`; timed wait computes timeout from absolute `timespec`.
  - `__libcpp_execute_once` via `InitOnceExecuteOnce`.
  - Thread create path wraps `_beginthreadex` with thunk that marshals `void*(*)(void*)`.
  - Join/detach manage `HANDLE` lifetime via `CloseHandle`.
  - TLS built on FLS (`FlsAlloc/FlsGetValue/FlsSetValue`) with destructor callback support.
- **Dependencies**:
  - libc++ internal `<__threading_support>`, namespace macros.
  - Win32 APIs (`windows.h`, `process.h`, `fibersapi.h`), chrono types.
- **Integration role**: Core platform backend enabling `std::thread`, `std::mutex`, `std::condition_variable`, `thread_local` destructors on Win32.
- **Risks/limitations**:
  - `__libcpp_thread_create`: if `_beginthreadex` fails, allocated thunk data is leaked.
  - Error mapping often returns raw `GetLastError()` values, mixing Win32 and POSIX-style expectations.
  - Timed wait math depends on `system_clock`/`timespec` assumptions; potential overflow/sign issues in extreme values.
  - Sleep-for note indicates non-alertable sleep FIXME.
- **Study notes**:
  - Review how callers interpret nonzero error codes (Win32 vs errno domain).
  - Add focused tests for create-failure path, condvar timeout boundary behavior, and TLS destructor execution.

