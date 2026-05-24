# Research: sources/gaming/wine/dlls/ucrtbase/tests/threaddll.spec

Source group: `group-019522-17ce0840d261`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ucrtbase/tests/Makefile.in`
- **Purpose**: Declares the `ucrtbase.dll` test target and compiles the listed unit-test sources into the Wine test module.
- **Important symbols/config**:
  - `TESTDLL = ucrtbase.dll`
  - `IMPORTS = ucrtbase` (tests link against the UCRT runtime)
  - `SOURCES` includes core test files plus `threaddll.spec` for helper DLL exports.
- **Dependencies**: Wine test build system + UCRT import library.
- **Integration role**: Build manifest tying all CRT behavior tests together.
- **Risks**: Missing source entries or bad order can silently drop coverage areas.
- **Study notes**: Use this file first to map test coverage domains (`cpp`, `environ`, `file`, `misc`, `printf`, `scanf`, `string`, `thread`).

## `sources/gaming/wine/dlls/ucrtbase/tests/cpp.c`
- **Purpose**: Validates UCRT C++-adjacent runtime internals and exception/typeinfo helpers.
- **Important symbols/config**:
  - Dynamic imports via `GetProcAddress`: `__std_exception_copy/destroy`, `__std_type_info_*`, `__unDName`, `malloc`.
  - Tests for `__DestructExceptionObject`, and on x64 `__C_specific_handler`.
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`) enforce callback/control-flow assertions.
- **Dependencies**: `ucrtbase.dll`, Windows exception structs (`EXCEPTION_RECORD`, `DISPATCHER_CONTEXT`, `SCOPE_TABLE`), COM-style `IUnknown`.
- **Integration role**: Ensures Wine’s UCRT mirrors MSVC exception ABI behavior and demangling outputs.
- **Risks**:
  - Heavy ABI/architecture sensitivity (`__i386__`, `__x86_64__` branches).
  - Some known version differences marked `broken(...)`; fragile across Windows builds.
- **Study notes**: Focus on mangled-name expectations and exception-record layout assumptions; these are high-regression areas.

## `sources/gaming/wine/dlls/ucrtbase/tests/environ.c`
- **Purpose**: Tests narrow/wide environment APIs, parameter validation, caching behavior, and child process env propagation.
- **Important symbols/config**:
  - Resolved exports: `__p__environ`, `__p__wenviron`, `_putenv_s`, `_wputenv_s`, `getenv_s`, initial-environment getters.
  - Custom invalid parameter handler checks `EINVAL` paths.
  - Includes pointer-stability checks for entries inside `_environ`.
- **Dependencies**: UCRT env APIs, Win32 process creation (`CreateProcessA`, `CREATE_UNICODE_ENVIRONMENT`), Unicode conversion.
- **Integration role**: Verifies CRT-visible environment cache semantics vs OS process environment.
- **Risks**:
  - Locale/codepage-dependent Unicode assertions.
  - Assumes specific `_environ` mutation behavior (important for compatibility but implementation-sensitive).
- **Study notes**: The “cache not auto-refreshed from kernel env” test documents key CRT behavior many apps implicitly rely on.

## `sources/gaming/wine/dlls/ucrtbase/tests/file.c`
- **Purpose**: Covers file/stdio behavior: buffering, `FILE` layout expectations, locale/UTF-8 path handling, and argument/env encoding across child process launch.
- **Important symbols/config**:
  - Tests `stdout/stderr/stdin` buffering defaults and reopen semantics.
  - Uses internal `_get_stream_buffer_pointers` and direct `FILE` field assumptions (`_ptr/_base/_cnt/...`).
  - UTF-8 suite exercises `_mkdir`, `_chdir`, `_findfirst*`, `_mktemp*`, `_searchenv`, `_w*` variants, `_spawnle`.
- **Dependencies**: UCRT I/O and filesystem APIs, locale switching, Win32 ACP/UTF-8 interactions.
- **Integration role**: Validates cross-layer file/path correctness, especially non-ASCII behavior in mixed narrow/wide paths.
- **Risks**:
  - Internal `FILE` layout checks are brittle across CRT versions.
  - Locale availability gates skip parts; coverage may vary by test host.
  - Contains `todo_wine` for known divergences.
- **Study notes**: The UTF-8 env/argv propagation cases are critical for real-world Unicode CLI compatibility.

## `sources/gaming/wine/dlls/ucrtbase/tests/misc.c`
- **Purpose**: Broad conformance suite for many UCRT subsystems: onexit tables, invalid-parameter handlers, math errno/`_matherr`, time formatting, exit/quick_exit behavior, floating-point env, heap/time/thread storage, and more.
- **Important symbols/config**:
  - Internal/alternate exports (`_o__initialize_onexit_table`, `_o_malloc`, etc.) compared against public API.
  - Extensive `strftime/_Strftime` matrix including locale/time-format edge cases.
  - Child-process orchestration to validate `exit` vs `quick_exit` callbacks and exit codes.
  - FPU/fenv APIs: `__fpe_flt_rounds`, `__control87_2`, `fe*` functions.
- **Dependencies**: UCRT internals, Win32 process/events/shared-memory, locale APIs, math/fenv runtime.
- **Integration role**: Acts as high-surface regression net for runtime semantics not isolated to one subsystem.
- **Risks**:
  - Very platform/version sensitive (`broken`, `todo_wine`, architecture guards).
  - Large matrix means failures can be noisy without precise triage.
- **Study notes**: Treat as reference for expected MSVC quirks, not only ISO C behavior.

## `sources/gaming/wine/dlls/ucrtbase/tests/printf.c`
- **Purpose**: Verifies formatted output behavior across narrow/wide/common-internal printf entry points, including legacy compatibility modes.
- **Important symbols/config**:
  - Wrappers over `__stdio_common_*` APIs (`vsprintf`, `vswprintf`, `vfprintf`, `vfwprintf`, `*_snprintf_s`).
  - Tests mode flags:
    - `_CRT_INTERNAL_PRINTF_LEGACY_VSPRINTF_NULL_TERMINATION`
    - `_CRT_INTERNAL_PRINTF_STANDARD_SNPRINTF_BEHAVIOR`
    - `_CRT_INTERNAL_PRINTF_LEGACY_WIDE_SPECIFIERS`
    - `_CRT_INTERNAL_PRINTF_LEGACY_MSVCRT_COMPATIBILITY`
    - `_CRT_INTERNAL_PRINTF_LEGACY_THREE_DIGIT_EXPONENTS`
    - `_CRT_INTERNAL_PRINTF_STANDARD_ROUNDING`
- **Dependencies**: UCRT stdio internals, locale/Unicode conversion helpers.
- **Integration role**: Ensures compatibility with both C99 and legacy MSVCRT formatting semantics used by old binaries.
- **Risks**:
  - Floating-point string expectations can vary by implementation details and rounding mode.
  - Mixed legacy flags can cause subtle regressions.
- **Study notes**: The FP-format table is a key spec artifact for emulation correctness.

## `sources/gaming/wine/dlls/ucrtbase/tests/scanf.c`
- **Purpose**: Conformance tests for internal scanf engine (`__stdio_common_vsscanf`) across flags and specifiers.
- **Important symbols/config**:
  - Tests with options `0`, `_CRT_INTERNAL_SCANF_LEGACY_WIDE_SPECIFIERS`, `_CRT_INTERNAL_SCANF_LEGACY_MSVCRT_COMPATIBILITY`.
  - Exercises `%p/%x/%i/%d/%o/%u/%f/%lf/%Lf/%n/%[...]`, width/parsing stop behavior, and length modifiers (`%I64d`, `%I32d`, `%Ix`, `%jx`, `%zd`).
- **Dependencies**: UCRT scanning internals and C floating-point parser.
- **Integration role**: Captures parsing edge behavior relied upon by config parsers and legacy input code.
- **Risks**:
  - EOF/partial-token behavior is subtle and easy to regress.
  - Includes `todo_wine` expectations for known mismatches.
- **Study notes**: Keep an eye on pointer parsing forms (`0x...`, signed forms) and `%n` position accounting.

## `sources/gaming/wine/dlls/ucrtbase/tests/string.c`
- **Purpose**: Tests numeric/string conversion, case mapping, locale behavior, multibyte helpers, and secure string APIs.
- **Important symbols/config**:
  - `strtod/strtof` edge coverage (INF/NAN/hex-float/subnormals/overflow-underflow).
  - Invalid-parameter checks for `_memicmp`, `_strnicmp`, `_mbsncpy_s`.
  - Locale-sensitive case APIs (`tolower/toupper`, wide/localized variants, Turkish special casing).
  - MBCS APIs: `_mbsspn`, `_mbbtype_l`, `_mbsncpy_s`; tokenization via `wcstok`.
- **Dependencies**: UCRT locale/MBCS layers, invalid-parameter handler mechanism.
- **Integration role**: Protects compatibility in text handling and secure CRT behavior.
- **Risks**:
  - Strong codepage/locale dependence; may skip or vary by environment.
  - `_mbsncpy_s` has many edge/error branches prone to behavioral drift.
- **Study notes**: The tests distinguish strict handler/error contracts from pure return-value correctness.

## `sources/gaming/wine/dlls/ucrtbase/tests/thread.c`
- **Purpose**: Validates `_beginthread/_beginthreadex` semantics, especially module lifetime behavior when thread proc resides in a DLL freed by caller.
- **Important symbols/config**:
  - Dynamically writes and loads helper `threaddll.dll` from embedded `TESTDLL` resource.
  - `test_thread_library_reference()` checks detach timing across thread start/exit methods.
  - `test_thread_invalid_params()` verifies invalid-parameter callback + `errno=EINVAL`.
- **Dependencies**: Win32 threading/events/module loading, helper DLL exports from `threaddll`.
- **Integration role**: Ensures CRT thread startup code keeps module references correctly until thread completion.
- **Risks**:
  - Timing-sensitive waits (`200ms`) can be flaky on overloaded environments.
  - External file creation/loading in temp path can fail due to permissions/AV interference.
- **Study notes**: This is a key regression test for use-after-free class bugs around thread bootstrap.

## `sources/gaming/wine/dlls/ucrtbase/tests/threaddll.c`
- **Purpose**: Helper test DLL used by `thread.c` to model thread entrypoints and observe detach events.
- **Important symbols/config**:
  - Exported procs: `set_detach_event`, `stdcall_thread_proc`, `cdecl_thread_proc`.
  - `internal_thread_proc` synchronizes with events and optionally calls `_endthread/_endthreadex`.
  - `DllMain` signals on `DLL_PROCESS_DETACH`.
- **Dependencies**: Win32 DLL lifecycle + CRT thread termination APIs.
- **Integration role**: Controlled fixture to test whether CRT preserves DLL lifetime while thread proc runs.
- **Risks**:
  - Behavior depends on accurate event sequencing between host test and DLL worker.
- **Study notes**: Minimal by design; acts as deterministic probe for detach timing.

## `sources/gaming/wine/dlls/ucrtbase/tests/threaddll.h`
- **Purpose**: Shared contract between `thread.c` and `threaddll.c`.
- **Important symbols/config**:
  - `enum thread_exit_method` (`return`, `_endthread`, `_endthreadex` paths).
  - `struct threaddll_args` with synchronization handles and exit-mode selector.
- **Dependencies**: Windows `HANDLE` types.
- **Integration role**: Keeps caller/DLL ABI consistent for thread-proc argument payload.
- **Risks**: Any layout mismatch breaks synchronization logic silently.
- **Study notes**: Small but critical ABI boundary for the thread lifetime tests.

## `sources/gaming/wine/dlls/ucrtbase/tests/threaddll.spec`
- **Purpose**: Wine spec file declaring exported symbols of the helper test DLL.
- **Important symbols/config**:
  - `@ stdcall set_detach_event(ptr)`
  - `@ stdcall stdcall_thread_proc(ptr)`
  - `@ cdecl cdecl_thread_proc(ptr)`
- **Dependencies**: Wine DLL export generation/tooling.
- **Integration role**: Ensures `GetProcAddress` lookups in `thread.c` resolve with correct calling conventions.
- **Risks**: Wrong calling convention here can produce stack corruption in tests.
- **Study notes**: Validate spec and C signatures together whenever modifying thread helper APIs.

