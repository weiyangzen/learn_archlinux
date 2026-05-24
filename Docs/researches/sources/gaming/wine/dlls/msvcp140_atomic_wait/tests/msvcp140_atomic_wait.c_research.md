# Research: sources/gaming/wine/dlls/msvcp140_atomic_wait/tests/msvcp140_atomic_wait.c

Source group: `group-019149-338bc0d5cc38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcp140_atomic_wait/tests/Makefile.in`
- **Purpose:** Declares the Wine test target for `msvcp140_atomic_wait` and its single C source file.
- **Important symbols/configuration:**
  - `TESTDLL = msvcp140_atomic_wait.dll` ties this test module to that DLL’s test suite.
  - `SOURCES = msvcp140_atomic_wait.c` defines the only compilation unit.
- **Dependencies:** Relies on Wine’s test build system conventions for `TESTDLL`/`SOURCES`.
- **Integration role:** Build glue that registers and compiles the conformance test executable for this DLL.
- **Risks:** Minimal; changes here mostly affect whether tests are built/discovered.
- **Study notes:** Useful as the entry point to locate test coverage for this DLL in the Wine tree.

## `sources/gaming/wine/dlls/msvcp140_atomic_wait/tests/msvcp140_atomic_wait.c`
- **Purpose:** Conformance tests for exported `msvcp140_atomic_wait.dll` helper APIs used by MSVC STL/runtime features (threadpool, atomic wait/wake, execution sync, shared mutex instance mapping, tzdb access).
- **Important symbols/configuration:**
  - `init()` dynamically `LoadLibraryA()` + `GetProcAddress()` for many `__std_*` exports; `SET` asserts export presence.
  - ABI mirror types: `shared_mutex`, `tzdb_error`, `tzdb_time_zones`, `tzdb_current_zone`, `tzdb_leap_second`.
  - Export function pointers like:
    - `p___std_parallel_algorithms_hw_threads`
    - `p___std_*threadpool*`
    - `p___std_atomic_wait_direct` / `p___std_atomic_notify_one_direct`
    - `p___std_execution_wait_on_uchar` / `p___std_execution_wake_by_address_all`
    - `p___std_acquire/release_shared_mutex_for_instance`
    - `p___std_tzdb_*`
  - Test entry: `START_TEST(msvcp140_atomic_wait)` calls each focused test function.
- **Dependencies:**
  - Win32 threading/sync APIs (`SRWLOCK`, threadpool APIs, events, interlocked ops, wait APIs).
  - CRT threading (`_beginthread`, `_beginthreadex`).
  - Wine test framework (`ok`, `win_skip`, `trace`, `broken`).
  - Runtime availability checks (e.g., `WaitOnAddress` in `kernelbase`).
- **Integration role:**
  - Verifies Wine’s implementation/forwarding behavior of `msvcp140_atomic_wait` against expected Windows semantics, including error codes and callback behavior.
  - Exercises both normal and edge paths: invalid params, timeout behavior, callback environment versions, and optional timezone database behavior.
- **Risks / fragility:**
  - Timing-sensitive checks (`Sleep(100)`, waits with 1000ms) can be flaky on slow/loaded systems.
  - Some crash-on-Windows cases are documented but disabled (`if (0)`), so unsafe-call behavior remains unexercised.
  - Struct/ABI assumptions for tzdb-related types must match DLL export contract; drift could break tests.
  - `tzdb` behavior is environment-dependent and partially tolerated (`broken(...)`, skip paths).
- **Study notes:**
  - This file is a good map of `__std_*` surface area exposed by `msvcp140_atomic_wait`.
  - Error-code assertions (`ERROR_INVALID_PARAMETER`, `ERROR_TIMEOUT`) are key semantic checkpoints.
  - The `TP_CALLBACK_ENVIRON` v1/v3 cases capture subtle Windows compatibility expectations (including `LastError` preservation/setting).

