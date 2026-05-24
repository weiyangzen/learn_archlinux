# Research: sources/gaming/wine/dlls/msvcr120/tests/Makefile.in

Source group: `group-019165-671e8c05655b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcr120/tests/Makefile.in`

### Purpose
Build manifest for the `msvcr120` Wine test module.

### Important symbols/configuration
- `TESTDLL = msvcr120.dll`: binds this test binary to the MSVCR120 target runtime.
- `IMPORTS = msvcr120`: links tests against the `msvcr120` import library.
- `SOURCES = msvcr120.c`: single translation unit containing all test logic.

### Dependencies
- Wine test build system conventions (`Makefile.in` variables consumed by Wine build scripts).
- Runtime dependency on `msvcr120.dll` exports.

### Integration role
- Entry point for wiring this test suite into Wine’s DLL test infrastructure.
- Ensures `msvcr120.c` is compiled and executed in the standard Wine test runner flow.

### Risks
- Minimal direct risk; mostly build-coupling risk if variable naming/build conventions change upstream.

### Study notes
- This file confirms there is no split test architecture; all behavior coverage sits in one large C file.


## FILE: `sources/gaming/wine/dlls/msvcr120/tests/msvcr120.c`

### Purpose
Comprehensive ABI/behavior compatibility tests for `msvcr120.dll`, with emphasis on:
- C runtime math/locale/time/string functions.
- Concurrency Runtime (`Concurrency::` and `details::`) internals and mangled exports.
- Platform-specific calling conventions and binary layout expectations.

### Important symbols/configuration
- Dynamic export binding:
  - `SET` / `SETNOFAIL` + `GetProcAddress` resolve mangled C++ symbols at runtime.
  - `init()` chooses different mangled names by architecture (`x64`, `x86`, `arm`).
- Calling convention bridge:
  - i386 `thiscall` thunk (`init_thiscall_thunk`, `call_func{1,2,3}`) to invoke C++ instance methods from C test code.
- Internal struct mirrors used for ABI probing:
  - `critical_section`, `_Condition_variable`, `_StructuredTaskCollection`, `_UnrealizedChore`, `_Cancellation_beacon`, `Context`, `_Context`.
- Test entrypoint:
  - `START_TEST(msvcr120)` sequences all test functions.

### Dependencies
- CRT headers/functions: locale, time, math/fenv, wctype, complex, scanf, file I/O.
- Win32 threading/sync APIs: `CreateThread`, `_beginthreadex`, `WaitForSingleObject`, events, `VirtualAlloc`.
- Wine test framework macros: `ok`, `todo_wine_if`, `win_skip`, `skip`, `broken`.
- Assumes `msvcr120.dll` is loaded (`GetModuleHandleA`).

### Integration role
- Regression net for Wine’s MSVCR120 implementation, especially ABI-sensitive and edge-case behavior.
- Validates compatibility against Windows-observed behavior, including known divergences marked `todo_wine_if`/`broken`.

### Risks
- ABI fragility: hardcoded mangled names and hand-modeled private struct layouts may break with compiler/runtime variation.
- Timing sensitivity: thread/event tests use short waits (`100ms`, `500ms`) and may be flaky under load.
- Locale/environment dependence: many tests skip/fail depending on installed locales and system language.
- Arch-specific behavior branches (notably 32-bit errno/fenv differences) can hide gaps across platforms.
- Some tests intentionally encode Windows quirks (including “crashes on Windows” comments), requiring careful interpretation.

### Study notes
- Concurrency tests are the highest-value area for understanding Wine’s C++ runtime interop: `_StructuredTaskCollection`, cancellation beacons, condition variable semantics.
- Locale tests check both multibyte and wide-char locale data consistency (`lconv` + `___lc_locale_name_func`).
- Floating-point environment coverage is deep (`fe*` APIs, `_clearfp`, `_statusfp`, rounding/exception flags).
- File/path encoding test (`test__fsopen`) is useful for ACP-locale filename behavior across scripts/regions.

