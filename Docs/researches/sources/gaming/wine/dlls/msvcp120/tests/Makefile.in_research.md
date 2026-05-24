# Research: sources/gaming/wine/dlls/msvcp120/tests/Makefile.in

Source group: `group-019140-1656d6e9f654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcp120/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `msvcp120.dll`.
- **Important symbols/config:** `TESTDLL = msvcp120.dll`; `SOURCES = msvcp120.c`.
- **Dependencies:** Wine test build system conventions for DLL-bound test binaries.
- **Integration role:** Acts as the build entry point so the `msvcp120.c` test suite is compiled and executed against the target runtime.
- **Risks:** Minimal by itself; any breakage here usually means test source rename/move not reflected.
- **Study notes:** Treat this as wiring only; all behavioral contract coverage lives in `msvcp120.c`.

## `sources/gaming/wine/dlls/msvcp120/tests/msvcp120.c`
- **Purpose:** Large conformance/behavior regression suite for `msvcp120.dll` exports, covering CRT/STL internals, threading primitives, filesystem (`std::tr2::sys`-style helpers), locale-sensitive I/O, and Concurrency Runtime internals.
- **Important symbols/configuration:**
  - Dynamic binding via `LoadLibraryA("msvcp120.dll")` + `GetProcAddress` (`SET`/`SETNOFAIL`) with separate decorated names for x86/x64.
  - `__thiscall` emulation thunk on i386 (`init_thiscall_thunk`, `call_funcN`) to invoke C++ instance methods from C tests.
  - Expectation framework using TLS (`expect_idx`, `expect_struct`, `SET_EXPECT`/`CHECK_*`) to validate callback sequencing across threads.
  - Key tested APIs include `_Xtime_diff_to_millis2`, `xtime_get`, `_Getcvt`, `_Call_once`, `_Thrd_*`, `_Mtx_*`, `_Cnd_*`, `_Pad`, `_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `_Fiopen`, `_Syserror_map`, and many `tr2_sys_*` file operations.
- **Dependencies:**
  - Wine test harness (`wine/test.h`, `ok`, `todo_wine`, `win_skip`).
  - Windows APIs (`kernel32`, file/dir/thread/sync/pipe/symlink calls).
  - `msvcr120.dll` helpers (`setlocale`, `_setmbcp`, `_ismbblead`, `fclose`, `_unlink`) used for cross-checks.
  - Runtime environment capabilities (locale availability, symlink privilege/support, filesystem semantics, timing behavior).
- **Integration role:**
  - Serves as an executable contract for Wine’s `msvcp120` implementation parity with native VC++ runtime behavior.
  - Exercises ABI-sensitive C++ exports and low-level data exports (e.g., byte-reverse table, vbtable layouts), helping detect subtle binary-compat regressions.
  - Documents known divergences with `todo_wine`, guiding incremental implementation work.
- **Risks / fragility points:**
  - Highly ABI/name-mangling fragile across architecture/toolset revisions; decorated export names are hardcoded.
  - Concurrency/timing tests (`Sleep`, timed waits, thread interleavings) can be flaky under heavy load or slow CI hosts.
  - Locale and symlink tests are environment-dependent; behavior can vary by privileges and installed locales.
  - Uses some intentionally “would crash on Windows” code paths behind `if (0)` comments; indicates dangerous edge behavior around invalid params.
  - Manual memory/event/handle lifecycle in stress tests is complex; failures can cascade if cleanup paths are skipped.
- **Study notes:**
  - Read in functional clusters: init/export resolution, math/time helpers, filesystem (`tr2_sys`), threading/synchronization, concurrent containers, locale I/O.
  - The test patterns reveal expected error-channel behavior: many APIs should return Win32-style status without mutating `errno`.
  - `_Concurrent_*_v4` tests are especially useful for understanding allocator/callback contracts and page/segment growth semantics.
  - `todo_wine` markers identify highest-value parity gaps for future implementation work.

