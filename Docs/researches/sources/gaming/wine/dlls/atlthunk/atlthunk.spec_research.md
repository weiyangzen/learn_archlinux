# Research: sources/gaming/wine/dlls/atlthunk/atlthunk.spec

Source group: `group-018485-2f25ef6302aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/atlthunk/Makefile.in`
- **Purpose**: Build definition for Wine’s `atlthunk` DLL shim.
- **Important symbols/configuration**:
  - `MODULE = atlthunk.dll`
  - `IMPORTLIB = atlthunk`
  - `SOURCES = atlthunk.c`
- **Dependencies**: Implicitly depends on Wine build system conventions for `dlls/*/Makefile.in`.
- **Integration role**: Declares this component as a standalone DLL exporting thunk helper APIs consumed via `atlthunk.spec`.
- **Risks**:
  - Minimal file-level risk; build breakage mainly if source/spec names diverge.
- **Study notes**:
  - Confirms single-source implementation; most behavior complexity is in `atlthunk.c`.

### `sources/gaming/wine/dlls/atlthunk/atlthunk.c`
- **Purpose**: Runtime thunk generator for ATL-style callback adaptation: generated code replaces first argument with stored `arg` and jumps to stored target `proc`.
- **Important symbols/configuration**:
  - `AtlThunkData_t`: per-thunk metadata (`pool`, `proc`, `arg`).
  - `struct thunk_code`: architecture-specific machine-code template (`__i386__`, `__x86_64__`, `__aarch64__`).
  - `THUNK_POOL_SIZE = 4096 / sizeof(struct thunk_code)`.
  - `struct thunk_pool`: executable thunk code page + allocator state + data array.
  - `alloc_thunk_pool()`: allocates RW memory, writes opcodes/relocations, flips code region to `PAGE_EXECUTE_READ`.
  - `current_pool`, `thunk_alloc_cs`: global pool pointer + critical section for allocation.
  - Exported APIs:
    - `AtlThunk_AllocateData()`
    - `AtlThunk_DataToCode()`
    - `AtlThunk_FreeData()`
    - `AtlThunk_InitData()`
  - `DllMain`: disables thread notifications; conditionally frees `current_pool` at detach.
- **Dependencies**:
  - Windows/Wine APIs: `VirtualAlloc`, `VirtualProtect`, `VirtualFree`, `InterlockedIncrement`, `CRITICAL_SECTION`.
  - Headers: `windows.h`, `atlthunk.h`, `wine/debug.h`.
  - Assumes exact instruction encodings and pointer math per target ISA.
- **Integration role**:
  - Provides executable trampoline addresses (`WNDPROC`) to callers that need callback ABI adaptation.
  - Acts as a low-level helper DLL for ATL-related behavior in Wine.
- **Risks**:
  - **Memory safety/lifetime**: `AtlThunk_FreeData()` frees whole pool when all entries are counted free; misuse/double-free by caller can corrupt pool lifecycle assumptions.
  - **W^X/security surface**: writes code then marks executable; correctness depends on strict bounds/offset math.
  - **Concurrency edge cases**: allocation is lock-protected, free is interlocked-only; design is simple but relies on caller discipline and monotonic pool usage (no per-slot reuse).
  - **Architecture coverage**: unsupported arch path is stubbed (`FIXME`, returns `NULL`), so functionality silently unavailable outside listed ISAs.
  - **Type truncation concern (i386)**: casts pointers to `DWORD`; valid for 32-bit but architecture-specific and non-portable by design.
- **Study notes**:
  - Key pattern: data/code colocated in one pool so code can load nearby per-thunk fields.
  - `first_free` only increments; no freelist reuse within a pool.
  - `C_ASSERT(FIELD_OFFSET(..., first_free) == 4096)` enforces one-page executable thunk block layout assumption.

### `sources/gaming/wine/dlls/atlthunk/atlthunk.spec`
- **Purpose**: Declares exported stdcall ABI for the DLL.
- **Important symbols/configuration**:
  - Exports:
    - `AtlThunk_AllocateData()`
    - `AtlThunk_DataToCode(ptr)`
    - `AtlThunk_FreeData(ptr)`
    - `AtlThunk_InitData(ptr ptr long)`
- **Dependencies**:
  - Must match function signatures/ABI implemented in `atlthunk.c` and declared in `atlthunk.h`.
- **Integration role**:
  - Contract boundary for consumers linking/loading `atlthunk.dll`.
- **Risks**:
  - ABI drift risk if C signatures change without spec update (especially arg sizes like `long` vs pointer-sized values across platforms).
- **Study notes**:
  - Spec is minimal and tightly coupled to exactly four lifecycle functions (allocate/init/convert/free).

