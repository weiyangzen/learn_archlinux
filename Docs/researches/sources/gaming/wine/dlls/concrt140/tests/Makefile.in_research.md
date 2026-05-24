# Research: sources/gaming/wine/dlls/concrt140/tests/Makefile.in

Source group: `group-018556-72336fc3cdbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/concrt140/tests/Makefile.in`
- **Purpose**: Declares a Wine test module targeting `concrt140.dll`, with a single test source file `concrt140.c`.
- **Important symbols/configuration**:
  - `TESTDLL = concrt140.dll` binds tests to that runtime DLL.
  - `SOURCES = concrt140.c` indicates one test translation unit.
- **Dependencies**: Wine build/test infrastructure that interprets `Makefile.in` conventions for DLL test binaries.
- **Integration role**: Entry point for compiling and registering this test suite in Wine’s broader DLL conformance test matrix.
- **Risks**: Minimal file-level risk; if source list or target DLL name drifts from actual implementation, tests may silently stop covering intended behavior.
- **Study notes**: Use this file to confirm test ownership/scope quickly before diving into ABI-level assertions in `concrt140.c`.

### FILE: `sources/gaming/wine/dlls/concrt140/tests/concrt140.c`
- **Purpose**: ABI/conformance tests for selected `concrt140.dll` exports (Concurrency Runtime): context retrieval APIs, internal timer behavior, and exported byte-reverse lookup table integrity.
- **Important symbols/configuration**:
  - Architecture/calling-convention bridge:
    - `thiscall_thunk` + `init_thiscall_thunk()` on `__i386__` to invoke C++ `thiscall`-style methods from C test code.
    - `call_func1` / `call_func3` macros normalize invocation across architectures.
  - Dynamic symbol binding:
    - `SET`/`SETNOFAIL` wrappers around `GetProcAddress`.
    - Explicit mangled names vary by pointer size and `__arm__`, covering x86/x64/ARM decorated exports.
  - Bound function pointers:
    - `p_Context_CurrentContext`, `p__Context__CurrentContext`
    - `_Timer` methods: ctor/dtor/start/stop
    - Data export: `p_byte_reverse_table`
- **Dependencies**:
  - Wine test framework (`wine/test.h`) for `ok`, `win_skip`, `START_TEST`.
  - Win32 APIs: `LoadLibraryA`, `GetProcAddress`, `VirtualAlloc`, events/waits (`CreateEventW`, `SetEvent`, `WaitForSingleObject`, `CloseHandle`), `IsBadWritePtr`.
  - Concrt binary export surface and stable C++ name mangling per architecture.
- **Integration role**:
  - Guards Wine’s `concrt140` compatibility with native behavior at binary interface level.
  - Validates both callable methods and read-only data export semantics.
- **Risks**:
  - **ABI fragility**: hardcoded mangled names are compiler/CRT-version sensitive.
  - **Timing flakiness**: timer tests rely on 100ms/1000ms waits and scheduler behavior.
  - **Low-level thunk assumptions**: x86 thunk writes executable memory and assumes specific register/stack convention.
  - **Deprecated API usage**: `IsBadWritePtr` is historically unreliable; still useful as legacy conformance signal but not robust memory-safety proof.
- **Study notes**:
  - `test_CurrentContext()` checks functional equivalence between public `Context::CurrentContext()` and internal `_Context::_CurrentContext`.
  - `test_Timer()` exercises repeating/non-repeating and zero-elapse edge behavior by overriding vtable callback slot.
  - `test_data_exports()` recomputes bit-reversal (`byte_reverse`) for all `0..255` to verify exact table contents and non-writability.

