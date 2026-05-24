# Research: sources/gaming/wine/dlls/msvcrtd/tests/Makefile.in

Source group: `group-019188-5649974bd301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcrtd/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `msvcrtd` debug-function tests.
- **Important symbols/config**:
  - `TESTDLL = msvcrtd.dll`: binds this test set to the `msvcrtd` runtime.
  - `SOURCES = debug.c`: only one test source is compiled into this test target.
- **Dependencies**: Wine test build system conventions (`TESTDLL`, `SOURCES`) and availability of `msvcrtd.dll` at runtime.
- **Integration role**: Minimal registration point that includes `debug.c` in automated Wine test runs for the `msvcrtd` DLL.
- **Risks**:
  - Single-source test coverage suggests narrow surface area (only debug/new-delete behavior here).
- **Study notes**:
  - If expanding coverage, additional `*.c` files would be added here; this file is the manifest hook for that growth.

---

### `sources/gaming/wine/dlls/msvcrtd/tests/debug.c`
- **Purpose**: Unit test suite for debug allocation exports in `msvcrtd.dll`, specifically debug `operator new` and matching `operator delete`.
- **Important symbols/config**:
  - Function pointers:
    - `pMSVCRTD_operator_new_dbg(size_t, int, const char*, int)`
    - `pMSVCRTD_operator_delete(void*)`
  - Export-resolution macros:
    - `SETNOFAIL` (best-effort `GetProcAddress`)
    - `SET` (asserts export presence via `ok(...)`)
  - `init_functions()`:
    - `LoadLibraryA("msvcrtd.dll")`
    - Resolves different mangled names for 32-bit vs 64-bit (`sizeof(void*)` check).
  - `test_new()`:
    - Calls debug `new` with `_NORMAL_BLOCK` and `_CRT_BLOCK`
    - Verifies non-NULL allocation and frees via delete.
  - `START_TEST(debug)` entrypoint gates on successful init.
- **Dependencies**:
  - Win32 APIs/types: `LoadLibraryA`, `GetProcAddress`, `GetLastError`, `HMODULE`, `BOOL`.
  - CRT debug constants/header: `crtdbg.h` (`_NORMAL_BLOCK`, `_CRT_BLOCK`).
  - Wine test framework: `wine/test.h` (`ok`, `win_skip`, `START_TEST`).
- **Integration role**: Runtime ABI/behavior compatibility check for C++-mangled debug allocation exports in Wine’s `msvcrtd` implementation.
- **Risks**:
  - ABI fragility: hardcoded mangled names are compiler/arch/version sensitive.
  - Limited behavioral assertions: only checks allocation succeeds (no metadata/debug-heap semantics validated).
  - Optional-export handling is mixed: macro comment notes later-version variability, but `SET` enforces required presence for these two symbols.
  - `LoadLibraryA` module handle is not freed in this test (usually acceptable for short-lived test process, but worth noting).
- **Study notes**:
  - Compare with native MSVCRTD symbol sets across toolchain versions to confirm mangled-name stability assumptions.
  - Inspect corresponding Wine `msvcrtd` implementation to see whether `_CRT_BLOCK`/`_NORMAL_BLOCK` are semantically distinguished beyond successful allocation.


