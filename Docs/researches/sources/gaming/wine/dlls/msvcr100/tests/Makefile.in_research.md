# Research: sources/gaming/wine/dlls/msvcr100/tests/Makefile.in

Source group: `group-019161-f4ac878286d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcr100/tests/Makefile.in`
- **Purpose**
  - Declares the Wine test module for `msvcr100.dll` and includes a single test source file.
- **Important symbols/configuration**
  - `TESTDLL = msvcr100.dll`: binds tests to that CRT DLL.
  - `IMPORTS = msvcr100`: links test binary against the target runtime.
  - `SOURCES = msvcr100.c`: only compilation unit.
- **Dependencies**
  - Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- **Integration role**
  - Minimal build manifest that wires `msvcr100.c` into Wine’s conformance test harness.
- **Risks**
  - Very low; changes here mostly affect test discovery/linkage, not behavior.
- **Study notes**
  - Use as the entry point to understand how Wine maps one DLL test suite to one source file.

### `sources/gaming/wine/dlls/msvcr100/tests/msvcr100.c`
- **Purpose**
  - Conformance/regression tests for `msvcr100` behavior, including safe CRT APIs, memory/string routines, and C++ Concurrency Runtime internals exposed via mangled exports.
- **Important symbols/configuration**
  - Expectation macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` validate callback/handler call paths.
  - `_set_invalid_parameter_handler` is central for validating invalid-parameter behavior.
  - Architecture handling:
    - `__i386__`: runtime-generated `thiscall` thunk via `VirtualAlloc` to call C++ instance methods.
    - `__thiscall` remapped (`__stdcall` on x86, `__cdecl` elsewhere) to normalize invocation.
  - Dynamic export binding in `init()`:
    - `GetProcAddress` on many mangled names, split by 32-bit vs 64-bit decorations.
    - Loads Concurrency types/functions: `_SpinWait`, `reader_writer_lock`, blocking locks, `event`, `Context`, `Scheduler`, `SchedulerPolicy`.
- **Dependencies**
  - Windows APIs: threading/events/memory (`CreateThread`, `WaitForSingleObject`, `CreateEventW`, `VirtualAlloc`, etc.).
  - Wine test framework (`wine/test.h`, `ok`, `skip`, `todo_wine`, `START_TEST`).
  - CRT functions under test (`wmemcpy_s`, `wmemmove_s`, `fread_s`, `_aligned_msize`, `_memicmp`, etc.).
- **Integration role**
  - Acts as compatibility oracle between native MSVCR100 semantics and Wine implementation.
  - Covers both plain C APIs and C++ runtime/concurrency ABI-level behavior (via mangled symbol lookup and vtable calls).
- **Risks**
  - **ABI fragility:** hardcoded mangled names are compiler/arch/version sensitive.
  - **Timing sensitivity:** multi-thread/event tests may be flaky under slow or unusual schedulers.
  - **Global handler state:** invalid-parameter handler is process-global; test isolation/order matters.
  - **Implementation assumptions:** tests encode Windows-observed quirks (e.g., specific `errno`, return codes, partial buffer zeroing); may fail on subtle runtime differences.
- **Study notes**
  - Read in clusters:
    1. Init/binding layer (`init`, thunk setup).
    2. Safe CRT parameter-validation tests (`wmemcpy_s`, `wmemmove_s`, `fread_s`, `_memicmp*`).
    3. Concurrency Runtime object behavior (`SpinWait`, locks, `event`, `Context`, `Scheduler`).
    4. Misc behavior probes (`atoi` overflow clamp, `setlocale`, `strcmp/strncmp`, `_get_heap_handle`).
  - `todo_wine` marks known divergence (`_aligned_msize` case), useful for implementation backlog.

