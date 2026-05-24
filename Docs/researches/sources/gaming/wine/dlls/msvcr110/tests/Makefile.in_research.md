# Research: sources/gaming/wine/dlls/msvcr110/tests/Makefile.in

Source group: `group-019163-37eef652951d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcr110/tests/Makefile.in`

- **Purpose**
  - Declares the Wine test module for `msvcr110` runtime tests.
  - Wires a single test source file into the test DLL build.

- **Important symbols / configuration**
  - `TESTDLL = msvcr110.dll`: test target is associated with the `msvcr110` runtime.
  - `IMPORTS = msvcr110`: links/imports against the runtime under test.
  - `SOURCES = msvcr110.c`: only one test translation unit is compiled.

- **Dependencies**
  - Build-system dependency on Wine test infrastructure and `msvcr110` import library/exports.

- **Integration role**
  - Entry point for including this test set in Wine’s `dlls/msvcr110/tests` build+test pipeline.

- **Risks**
  - Minimal file, but any rename/move of `msvcr110.c` or DLL naming mismatch will silently break test coverage inclusion.

- **Study notes**
  - This file is pure build wiring; behavior is entirely in `msvcr110.c`.


## `sources/gaming/wine/dlls/msvcr110/tests/msvcr110.c`

- **Purpose**
  - Validates `msvcr110.dll` behavior for Concurrency APIs, locale parsing/normalization, string routines, and heap handle semantics against expected Windows behavior (including version-specific quirks).

- **Important symbols / configuration**
  - Dynamic export loading via `GetProcAddress` in `init()` with decorated C++ symbols:
    - `CurrentScheduler::GetNumberOfVirtualProcessors`, `CurrentScheduler::Id`
    - internal `_CurrentScheduler` variants
    - `Context::CurrentContext`, `_Context::_CurrentContext`
  - Architecture-specific symbol selection for `Context::CurrentContext` (x64 vs x86 mangled name).
  - `SET`/`SETNOFAIL` macros enforce presence of required exports.
  - Test ordering constraint in `START_TEST`: `test_CurrentScheduler()` must run first for Concurrency state assumptions.

- **Dependencies**
  - CRT / libc APIs: `setlocale`, `strcmp`, `strncmp`, `__strncnt`, `_get_heap_handle`.
  - Win32 APIs: `GetModuleHandleA`, `GetProcAddress`, `GetSystemInfo`, `GetProcessHeap`, `GetACP`.
  - Wine test macros: `ok`, `broken`, `todo_wine`, `ARRAY_SIZE`, `START_TEST`.

- **Integration role**
  - Acts as ABI/behavior regression guard for Wine’s `msvcr110` implementation, especially:
    - lazy scheduler creation behavior (`CurrentScheduler` vs `_CurrentScheduler`)
    - locale alias handling and historical Windows-version return string differences
    - bytewise string-compare expectations
    - heap handle identity contract.

- **Risks**
  - **Brittleness to platform/version variance**: many assertions depend on exact locale return strings and codepage behavior; mitigated partly with `broken`/`todo_wine`.
  - **ABI fragility**: hard-coded mangled names can break if export naming differs.
  - **Stateful test coupling**: scheduler tests rely on side effects and required execution order.
  - `__strncnt(NULL,1)` crash behavior is documented but not exercised (guarded by `if (0)`), so null-safety remains untested by execution.

- **Study notes**
  - Concurrency tests intentionally probe pre/post scheduler-initialization states.
  - Locale tests are a high-value map of accepted aliases (`chs`, `cht`, `zh-Hans`, etc.) and expected canonicalization drift across Vista/7+.
  - `strcmp`/`strncmp` expectations here assume raw unsigned-byte lexical behavior for extended bytes.
  - `_get_heap_handle()` is expected to exactly equal `GetProcessHeap()`, a simple but important CRT contract check.

