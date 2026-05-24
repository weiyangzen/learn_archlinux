# Research: sources/gaming/wine/dlls/msvcp90/Makefile.in

Source group: `group-019156-02f3b43043e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvcp90/Makefile.in`
- **Purpose**: Build recipe for `msvcp90.dll` in Wine’s `dlls` tree.
- **Key configuration**:
  - `MODULE = msvcp90.dll`
  - `IMPORTS = msvcr90` (hard runtime dependency for CRT/throw/alloc primitives).
  - `EXTRADEFS = -D_MSVCP_VER=90` (drives heavy `#if` branching across sources).
  - `SOURCES`: `details.c`, `exception.c`, `ios.c`, `locale.c`, `math.c`, `memory.c`, `misc.c`, `msvcp_main.c`, `string.c`.
- **Integration role**: Defines the exact compilation unit set and version macro that determines ABI surface for the VC++ 9.0 STL runtime emulation.
- **Risks**:
  - Wrong `_MSVCP_VER` changes exported behavior/layouts.
  - Missing `msvcr90` import compatibility breaks exception/memory semantics.

---

### FILE: `sources/gaming/wine/dlls/msvcp90/cxx.h`
- **Purpose**: Core ABI header for C++ exception/RTTI/vtable interop with MSVC binaries.
- **Important symbols/config**:
  - ABI feature flags: `CXX_USE_RVA`, `RTTI_USE_RVA` (arch/build dependent).
  - RTTI/C++ metadata generators: `DEFINE_RTTI_DATA`, `DEFINE_CXX_TYPE`, `INIT_RTTI`, `INIT_CXX_TYPE`.
  - Vtable assembly helpers: `__ASM_VTABLE`, `VTABLE_ADD_FUNC`.
  - Dispatch macro: `CALL_VTBL_FUNC` (`__thiscall` wrapper vs direct table indexing).
  - Core structs: `exception`, `type_info`, `rtti_*`, `cxx_type_info`, `cxx_exception_type`.
  - `CREATE_TYPE_INFO_VTABLE` macro defines vector dtor + `type_info` RTTI/vtable block.
- **Dependencies**: Wine asm helpers, NT runtime (`RtlPcToFileHeader`), Win32 types.
- **Integration role**: Shared contract used by `exception.c` and other class implementations to match MSVC object model and throw/catch mechanics.
- **Risks**:
  - Extremely ABI-sensitive; wrong offsets/signatures break C++ EH across module boundaries.
  - RVA/non-RVA paths can diverge subtly by target/PE build mode.
- **Study notes**:
  - Track which macro path is active for `msvcp90` (32-bit vs 64-bit, PE build).
  - Validate generated RTTI/vtable symbols against native exports when debugging catch failures.

---

### FILE: `sources/gaming/wine/dlls/msvcp90/details.c`
- **Purpose**: Implements Concurrency/details internals (concurrent queue/vector, task/chore helpers, misc concurrency shims).
- **Version gating impact**:
  - Most content is under `#if _MSVCP_VER >= 100` and/or higher.
  - With `_MSVCP_VER=90` (from Makefile), this file is largely inactive for `msvcp90.dll`.
- **Important symbols (for shared code understanding)**:
  - `_Concurrent_queue_base_v4` methods: push/pop helpers, size/empty, clear.
  - `_Concurrent_vector_base_v4` segmented growth/reserve/assign/resize logic.
  - Threadpool chore helpers (`_Schedule_chore`, `_Reschedule_chore`, `_Release_chore`) in higher-version blocks.
  - RTTI/vtable init entrypoint: `init_concurrency_details`.
- **Dependencies**: Win32 atomics/interlocked ops, threadpool API, Wine exception macros (`__TRY/__FINALLY`), memory allocators.
- **Integration role**: Shared implementation base across newer `msvcp` versions; likely compiled-in behavior for `msvcp100+`, not core to v90 runtime.
- **Risks**:
  - Contains multiple `FIXME`/stub paths (`_Internal_swap`, `_GetCombinableSize`, etc.) for higher versions.
  - Lock/spin logic is delicate; potential contention/starvation bugs if enabled.
- **Study notes**:
  - For strict `msvcp90` analysis, treat this as mostly dormant.
  - For cross-version bug hunts, focus on segmented vector math and queue page lifecycle.

---

### FILE: `sources/gaming/wine/dlls/msvcp90/exception.c`
- **Purpose**: Main C++ exception hierarchy implementation (`exception`, `bad_alloc`, `logic_error`, `runtime_error`, etc.), throw helpers, RTTI/CXX metadata, and exception_ptr machinery (version-gated).
- **Important symbols/configuration**:
  - `CREATE_TYPE_INFO_VTABLE` usage from `cxx.h`.
  - Core ctors/dtors/assign/what methods for standard exception classes.
  - Throw helpers: `_Nomemory`, `_Xmem`, `_Xinvalid_argument`, `_Xlength_error`, `_Xout_of_range`, `_Xruntime_error`, plus versioned helpers.
  - RTTI/CXX tables via `DEFINE_RTTI_DATA` and `DEFINE_CXX_TYPE`.
  - `init_exception(void *base)` wires all RTTI/CXX relocations.
  - Vtable assembly block `exception_vtables` defines exported class vtables.
- **Dependencies**:
  - `msvcp90.h` runtime APIs (`operator_new/delete`, `_CxxThrowException`, string/error category helpers).
  - Win32/NT exception record structures and heap APIs.
  - COM `IUnknown` handling in copy paths for WinRT/simple-type flags.
- **Integration role**: Central ABI bridge for thrown/caught STL exceptions between app binaries and Wine runtime.
- **Risks**:
  - ABI correctness is critical: wrong RTTI or vtable order breaks catch matching.
  - Some methods are stubs (`MSVCP_exception__Doraise`), which may diverge from native behavior.
  - Version-heavy conditional code increases regression risk across `_MSVCP_VER`.
- **Study notes**:
  - Verify active codepath for `_MSVCP_VER=90`; many `>=110/140` blocks are excluded.
  - When debugging EH issues, inspect `copy_exception`, `get_this_pointer`, and thrown type tables first.

---

### FILE: `sources/gaming/wine/dlls/msvcp90/math.c`
- **Purpose**: Implements STL math-related exported symbols: `numeric_limits` constants/functions, `_Ctraits` wrappers, complex arithmetic (`complex<float/double/long double>`), floating classification/scaling helpers, and log-gamma helpers.
- **Important symbols**:
  - Global constants encoding IEEE values (`_Inf`, `_Nan`, `_Snan`, `_Eps`, etc.).
  - Large set of `std_numeric_limits_*` constants and functions (`min/max/epsilon/infinity/...`).
  - `_Ctraits` methods wrapping C math library (`sin/cos/exp/log/pow/...`).
  - Complex ops: constructors, arithmetic operators, transcendental functions, `pow`, `sqrt`, etc.
  - Internal fp helpers: `_Dtest`, `_FDtest`, `_Dscale`, `_Exp`, `_FExp`, `dclass`.
- **Dependencies**: C runtime math/float headers and functions (`_fpclass`, `_isnan`, `hypot`, `pow`, trig/hyperbolic APIs), Wine/MSVCP ABI wrapper macros.
- **Integration role**: Supplies many symbol-level ABI endpoints expected by VC9 STL binaries, especially template-instantiated numeric/complex helpers.
- **Risks**:
  - Numerical edge-case differences vs native (NaN/Inf propagation, branch cuts, overflow behavior).
  - `long double` intentionally aliased to `double` (`typedef double LDOUBLE`), potentially differing from environments with extended precision.
- **Study notes**:
  - Prioritize tests around complex division/pow/sqrt and classification helpers.
  - Validate exported symbol names/signatures carefully; file is symbol-density heavy.

---

### FILE: `sources/gaming/wine/dlls/msvcp90/memory.c`
- **Purpose**: Implements allocator specializations (`allocator<char>`, `allocator<wchar_t>`, `allocator<unsigned short>`, `allocator<void>`) for VC9 STL ABI.
- **Important symbols**:
  - Address/ctor/copy/assign methods mostly no-op/pass-through.
  - `allocate`/`deallocate` use `operator_new`/`operator_delete`.
  - Overflow checks in wide/short allocators call `_Xmem()` on size overflow.
  - `construct` writes element value; `destroy` is empty for POD-like types.
  - `max_size` returns `UINT_MAX / sizeof(T)`.
- **Dependencies**: `msvcp90.h` allocation and exception helpers, Win32 basic types.
- **Integration role**: Provides required exported member functions for STL container instantiations used by binaries targeting msvcp90.
- **Risks**:
  - Integer-overflow handling differs by specialization (`char` path lacks explicit overflow guard).
  - Semantics rely on `operator_new/delete` behavior in imported CRT.
- **Study notes**:
  - Good target for ABI-level conformance checks (name mangling + return/throw behavior).
  - Low algorithmic complexity; main concern is exact native-compatible edge behavior.

