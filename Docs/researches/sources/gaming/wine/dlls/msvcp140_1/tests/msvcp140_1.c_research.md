# Research: sources/gaming/wine/dlls/msvcp140_1/tests/msvcp140_1.c

Source group: `group-019145-125502f75926`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcp140_1/tests/Makefile.in`

- **Purpose**: Registers the Wine test module for `msvcp140_1.dll`.
- **Important configuration**:
  - `TESTDLL = msvcp140_1.dll` binds this test suite to that DLL.
  - `SOURCES = msvcp140_1.c` defines the only test source file compiled for this test target.
- **Dependencies**: Relies on Wine’s test build system conventions for `dlls/*/tests`.
- **Integration role**: Minimal build manifest that ensures `msvcp140_1.c` is built/run as part of DLL conformance/regression testing.
- **Risks**:
  - Single-source manifest means all coverage is concentrated in one C file; missing file updates can silently reduce coverage.
- **Study notes**:
  - Useful as a map entry only; behavioral details are entirely in `msvcp140_1.c`.

## FILE: `sources/gaming/wine/dlls/msvcp140_1/tests/msvcp140_1.c`

- **Purpose**: Validates Wine’s `msvcp140_1` memory resource exports and behavior against expected MSVC/UCRT semantics (allocation mode, deallocation compatibility, equality, and default-resource state sharing).
- **Important symbols/configuration**:
  - `NEW_ALIGNMENT (2*sizeof(void*))`: boundary separating “normal new/delete” vs aligned allocation paths.
  - `memory_resource` + `memory_resource_vtbl`: local ABI model of polymorphic memory resource object used to call `do_allocate`, `do_deallocate`, `do_is_equal`.
  - Dynamic export pointers from `msvcp140_1.dll`:
    - `_Aligned_new_delete_resource`, `_Unaligned_new_delete_resource`
    - `_Aligned_get_default_resource`, `_Unaligned_get_default_resource`
    - `_Aligned_set_default_resource`, `_Unaligned_set_default_resource`
    - `null_memory_resource`
  - Dynamic export pointers from `ucrtbase.dll`: `malloc/free`, `_aligned_malloc/_aligned_free`.
  - x86-only `thiscall` emulation thunk (`VirtualAlloc` + handwritten instruction bytes) to invoke C++-style member functions consistently.
- **Dependencies**:
  - Runtime: `msvcp140_1.dll`, `ucrtbase.dll`.
  - Win32 APIs: `LoadLibraryA`, `GetProcAddress`, `VirtualAlloc`, `FreeLibrary`.
  - Wine test harness: `ok`, `win_skip`, `START_TEST`.
- **Integration role**:
  - Conformance tests for PMR-like resource behavior in Wine’s MSVC runtime compatibility layer.
  - Guards behavior around alignment thresholds and shared default-resource global state across aligned/unaligned accessors.
- **Risks / edge cases highlighted by tests**:
  - Invalid alignment above threshold can crash or throw bad alloc; such calls are intentionally commented out.
  - Deallocation API mismatch (aligned vs non-aligned) is crash-prone; tests explicitly pair allocator/deallocator to verify intended ownership rules.
  - `thiscall` thunk depends on exact x86 calling convention assumptions; architecture-specific fragility if ABI expectations shift.
  - Tests use sentinel pointer `0xdeadbeef` to verify setter/getter behavior; safe in test context but deliberately non-dereferenceable.
- **Study notes**:
  - `test_get_set_default_resource()` shows aligned and unaligned default resources are shared state, not independent.
  - `null_memory_resource` is expected to no-op deallocate and fail allocate (failure path not executed here to avoid exception interruption).
  - `init()` is a strict export-availability gate: missing DLL/export causes skip/failure, making this suite a useful ABI surface checker as well as behavior checker.

