# Research: sources/gaming/wine/dlls/msvcp140_1/msvcp140_1.spec

Source group: `group-019144-a529e1a34ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcp140_1/Makefile.in`
- **Purpose**: Declares Wine build metadata for `msvcp140_1.dll`.
- **Important configuration**
  - `MODULE = msvcp140_1.dll`: target DLL name.
  - `PARENTSRC = ../msvcp90`: reuses shared build infrastructure/macros from the `msvcp90` tree.
  - `SOURCES = msvcp140_1.c`: single implementation unit.
- **Dependencies**: Build-time dependency on parent source layout (`../msvcp90`) and Wine build system conventions.
- **Integration role**: Entry point that wires this DLL into Wine’s multi-DLL MSVC runtime compatibility set.
- **Risks**
  - Parent-source coupling can break if shared `msvcp90` assumptions/macros change.
  - Single-source module means no isolation between allocator/RTTI/export logic.
- **Study notes**
  - If behavior diverges from Windows, inspect parent `msvcp90` build helpers first.
  - Confirm symbol export set against `.spec` when adding/removing APIs.

### `sources/gaming/wine/dlls/msvcp140_1/msvcp140_1.c`
- **Purpose**: Implements `msvcp140_1` PMR-style memory resource APIs and related C++ runtime glue (allocation, RTTI, vtables, DLL init).
- **Important symbols/configuration**
  - `NEW_ALIGNMENT (2*sizeof(void*))`: threshold deciding aligned vs normal allocation path.
  - Global `throw_bad_alloc` function pointer resolved from `msvcp140.dll` symbol `?_Xbad_alloc@std@@YAXXZ`.
  - Allocation APIs:
    - `MSVCRT_operator_new/delete`
    - internal aligned variants `MSVCRT_operator_new_aligned/delete_aligned`
    - retry loop via `_callnewh(size)` before throwing.
  - PMR object model:
    - `memory_resource { const vtable_ptr *vtable; }`
    - vtables: `aligned_resource_vtable`, `unaligned_resource_vtable`, `null_resource_vtable`
    - virtual behaviors: `*_do_allocate`, `*_do_deallocate`, `do_is_equal`, `nop_dtor`.
  - Exported resource accessors:
    - `_Aligned_*`, `_Unaligned_*`, `null_memory_resource()`
    - shared mutable `default_resource` managed via `InterlockedExchangePointer`.
  - RTTI setup through Wine macros: `DEFINE_RTTI_DATA`, `INIT_RTTI`, `CREATE_TYPE_INFO_VTABLE`.
  - `DllMain`:
    - `PROCESS_ATTACH`: load `msvcp140.dll`, resolve throw helper, initialize RTTI.
    - `PROCESS_DETACH`: free loaded module unless process teardown (`reserved`).
- **Dependencies**
  - Wine/Win32 headers and debug channel (`windef.h`, `winbase.h`, `winnls.h`, `wine/debug.h`).
  - Wine C++ ABI helper macros/types from `cxx.h`.
  - CRT allocation/new-handler APIs (`malloc/free`, `_aligned_malloc/_aligned_free`, `_callnewh`).
  - Runtime dependency on sibling MSVC DLL `msvcp140.dll` for exception throw routine.
- **Integration role**
  - Bridges `msvcp140_1.dll` exported PMR interfaces to Wine’s CRT behavior while delegating bad_alloc throwing semantics to `msvcp140.dll`, keeping ABI-compatible behavior for apps expecting MSVC’s memory_resource symbols.
- **Risks**
  - Hard dependency on decorated symbol name in `msvcp140.dll`; name/ABI mismatch breaks load.
  - `default_resource` is shared for aligned/unaligned getters/setters; mixed callers may change global default unexpectedly.
  - `null_do_allocate`/unaligned over-alignment paths immediately throw; callers relying on alternate fallback behavior may fail.
  - Alignment policy keyed only to `NEW_ALIGNMENT`; subtle ABI/platform differences could affect correctness/perf.
- **Study notes**
  - Verify conformance against Windows for PMR default-resource semantics (especially shared default pointer behavior).
  - Check whether `throw_bad_alloc` must be thread-safe/reentrant under loader constraints.
  - Review decorated RTTI names for exact ABI matching when updating class names/layout.

### `sources/gaming/wine/dlls/msvcp140_1/msvcp140_1.spec`
- **Purpose**: Defines exported cdecl symbols for the DLL ABI surface.
- **Important symbols**
  - `_Aligned_get_default_resource`
  - `_Aligned_new_delete_resource`
  - `_Aligned_set_default_resource`
  - `_Unaligned_get_default_resource`
  - `_Unaligned_new_delete_resource`
  - `_Unaligned_set_default_resource`
  - `null_memory_resource`
- **Dependencies**: Must match function names/calling conventions implemented in `msvcp140_1.c` and expected by Windows binaries.
- **Integration role**: Contract file used by Wine loader/linking to expose exact runtime entry points.
- **Risks**
  - Any signature/calling-convention drift between `.spec` and C implementation causes runtime crashes or unresolved imports.
  - Missing exports versus native DLL can break app compatibility.
- **Study notes**
  - Keep `.spec` and implementation synchronized during refactors.
  - Compare export list against native `msvcp140_1.dll` when validating compatibility.

