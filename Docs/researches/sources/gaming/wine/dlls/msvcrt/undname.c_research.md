# Research: sources/gaming/wine/dlls/msvcrt/undname.c

Source group: `group-019180-882c01415ef4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/string.c`

**Purpose**
- Implements a large share of MSVCRT string/memory/text-number APIs: classic C string/memory ops, “secure” `_s` variants, locale-aware collation/case ops, numeric parsing/formatting, and low-level optimized `memmove/memset/memcmp`.
- Also includes internal floating-point parsing/normalization pipeline used by `strtod`-family and long-double conversion helpers.

**Important symbols / configuration**
- `struct fpnum`, `fpnum_parse*`, `fpnum_double`, `fpnum_ldouble`: core decimal/hex float parse + rounding + conversion logic.
- `_MSVCR_VER` gates behavior/features (`strtof`, hex float parse, NaN/Inf tokens, `__strncnt` behavior, etc.).
- `_locale_t`, `pthreadlocinfo`, `get_locinfo()`: locale-sensitive branches for case folding, compare, parse decimal separator.
- `MSVCRT_CHECK_PMT`, `MSVCRT_INVALID_PMT`, `_errno()`, `_invalid_parameter`: parameter validation/error contract.
- x86/x64 SSE2 `sse2_memmove` assembly fast path; generic fallback path otherwise.

**Dependencies**
- Internal runtime headers/types (`msvcrt.h`, `bnum.h`), locale/NLS APIs (`CompareStringA`, `LCMapStringA`), ctype helpers (`_tolower_l`, `_isspace_l`), thread-local data (`msvcrt_get_thread_data`).
- Win32/architecture glue via `wine/asm.h`, `wine/debug.h`.

**Integration role**
- Foundational implementation file: many higher-level CRT entry points route through these helpers (`strtod_helper`, `_strtoi64_l`, conversion helpers, case/compare wrappers).
- Tight coupling to thread-local CRT state (`strtok`, shared buffers) and locale subsystem.

**Risks**
- Behavior divergence risk across `_MSVCR_VER` branches and locale/no-locale fast paths.
- Security/compat subtlety in `_s` APIs (`ERANGE/EINVAL`, destination zeroing rules, truncation semantics).
- Numeric corner cases (subnormals, overflow/underflow, NaN/Inf handling, exponent clamping) are intricate and easy to regress.
- Architecture-specific asm path can hide platform-specific bugs.

**Study notes**
- Trace shared helper call graph first: `strtod/_atof* -> strtod_helper -> fpnum_parse + fpnum_double`.
- Audit `_s` functions as a family for consistent invalid-parameter behavior.
- For performance/portability work, compare SSE2 `memmove` path vs generic path invariants (overlap handling, alignment).

---

## `sources/gaming/wine/dlls/msvcrt/thread.c`

**Purpose**
- Implements CRT thread lifecycle APIs (`_beginthread`, `_beginthreadex`, `_endthread`, `_endthreadex`) and thread-local CRT data bootstrap (`msvcrt_get_thread_data`).

**Important symbols / configuration**
- `thread_data_t *msvcrt_get_thread_data(void)`: lazy TLS allocation/initialization; preserves Win32 last-error.
- `_beginthread_trampoline_t` + trampolines: copy startup payload, store thread handle/module into TLS, invoke user routine, terminate via CRT end-thread function.
- `_MSVCR_VER >= 140`: tracks module handle in TLS and uses `FreeLibraryAndExitThread` for correct module refcount behavior.

**Dependencies**
- Win32 threading/TLS/heap APIs: `CreateThread`, `TlsGetValue/SetValue`, `HeapAlloc`, `ExitThread`, `CloseHandle`, `GetModuleHandleExW`, `FreeLibrary`.
- CRT globals (`msvcrt_tls_index`, `MSVCRT_locale`) and error helpers (`_amsg_exit`, `msvcrt_set_errno`).

**Integration role**
- Provides per-thread runtime state used broadly by other CRT components (locale caches, per-thread buffers, `strtok_next`, etc.).
- Ensures CRT thread creation APIs establish expected runtime bookkeeping before user code runs.

**Risks**
- Any TLS init mismatch propagates widely (locale, buffers, random seed, handles).
- Module lifetime handling under `_MSVCR_VER >= 140` is correctness-critical for dynamic module thread entrypoints.
- Error-path consistency (`-1` vs `0`, errno mapping) must match MSVCRT expectations.

**Study notes**
- Verify trampoline memory ownership and failure cleanup paths.
- Cross-check `_beginthread` vs `_beginthreadex` semantics (suspended start, return values, thread handle ownership).

---

## `sources/gaming/wine/dlls/msvcrt/time.c`

**Purpose**
- Implements MSVCRT time/date APIs: `localtime/gmtime/mktime`, `ctime/asctime`, `_ftime`, `_time`, timezone globals/config (`_tzset`), and `strftime/wcsftime` formatting (including locale-aware and version-gated specifiers).

**Important symbols / configuration**
- Global timezone state: `MSVCRT___timezone`, `MSVCRT___daylight`, `MSVCRT__dstbias`, `MSVCRT__tzname`, `tzi`.
- `_tzset_init()` lazy one-time setup; `_TIME_LOCK` synchronization.
- Conversion constants (`TICKS_1601_TO_1970`, `TICKSPERSEC`) and `mktime_helper` round-trip via `SYSTEMTIME/FILETIME`.
- `_MSVCR_VER` affects limits and formatting features (`MAX_SECONDS`, `%z/%C/%F/...`, `TIME_UTC` timespec APIs).

**Dependencies**
- Win32/Nt time APIs: `NtQuerySystemTime`, `GetSystemTimeAsFileTime`, `GetSystemTimePreciseAsFileTime`, `SystemTimeToTzSpecificLocalTime`, `FileTimeToSystemTime`, `GetTimeZoneInformation`.
- Locale/time data structures from CRT internals (`__lc_time_data`, locinfo).
- Thread-local buffers from `msvcrt_get_thread_data` for non-`_s` APIs.

**Integration role**
- Supplies both stateful global timezone behavior and reentrant `_s` variants expected by CRT consumers.
- Formatting engine (`strftime_impl`) is a compatibility hotspot used by many user-facing date/time outputs.

**Risks**
- DST logic (`is_dst`, manual rule fallback) is subtle and version/policy sensitive.
- Global timezone mutable state + lazy init can cause ordering/concurrency edge cases.
- `strftime` path has many format branches and strict range checks; easy compatibility regressions.
- 32/64-bit time boundary handling must remain exact.

**Study notes**
- Start from `mktime_helper`, `_localtime64_s`, `_gmtime64_s` to understand canonical conversion flow.
- Then study `strftime_impl` specifier matrix and `_MSVCR_VER` feature toggles.

---

## `sources/gaming/wine/dlls/msvcrt/undname.c`

**Purpose**
- Implements VC++ symbol demangling (`__unDNameEx`, `__unDName`) from mangled names to readable C++ declarations/signatures.

**Important symbols / configuration**
- `struct parsed_symbol`: parser state (input cursor, output, flags, symbol/name/arg stacks, pool allocator hooks).
- Internal pool allocator: `und_alloc` + `und_free_all` for fast parse-time allocations.
- Core parser pipeline: `symbol_demangle`, `demangle_datatype`, `handle_method`, `handle_data`, class/template parsers.
- Flag-driven output shaping via `UNDNAME_*` (access specifiers, member types, returns, MS keywords, complex types).

**Dependencies**
- Public demangle-related types/flags from `imagehlp.h`; CRT helpers and Wine debug infra.
- Caller-provided `malloc_func_t`/`free_func_t` for final output allocation policy.

**Integration role**
- Compatibility layer for MSVC symbol pretty-printing used by debugging/introspection tooling paths.
- Converts both function and data symbols, including operators, RTTI forms, templates, and calling conventions.

**Risks**
- Parser is grammar-heavy and stateful; malformed input/back-reference bounds can break demangling or produce partial output.
- Incomplete/`FIXME` areas (unknown operators/encodings) may differ from native behavior.
- Flag combinations can significantly alter output; regression surface is wide.

**Study notes**
- Read top-down by grammar stages: symbol root -> class/name stack -> type parser -> method/data handlers.
- Pay attention to reference stacks (`names`, `args`, `stack`) and save/restore marks; many correctness issues come from stack state leaks.

