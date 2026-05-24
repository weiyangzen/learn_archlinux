# Research: sources/gaming/wine/dlls/msvcp90/msvcp_main.c

Source group: `group-019157-e6e61fdc2fdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcp90/misc.c`

**Purpose**
- Implements a large set of MSVCP “misc/runtime glue” behaviors: locking primitives, thread/condition wrappers, time helpers, error-category plumbing, Win32-to-`errno` mapping, iterator/container ABI shims, and exported CRT helper forwards.
- Acts as version-gated compatibility code across MSVCP generations (`_MSVCP_VER` branches heavily).

**Important symbols / configuration**
- Error mapping tables: `syserror_map[]`, `winerror_map[]`, plus `_Syserror_map`, `_Winerror_map`, `_Winerror_map_str`.
- Locking/runtime init: `_Init_locks__Init_locks_ctor/dtor`, `_Lockit_*`, `mutex_*`, static `lockit_cs[_MAX_LOCK]`, `init_locks_cs`.
- C11-ish threading layer (`_MSVCP_VER >= 110`): `_Mtx_*`, `_Cnd_*`, `_Thrd_*`, `_Pad` helpers, `_Call_once*`.
- Time helpers: `_Xtime_get_ticks`, `xtime_get`, `_Xtime_diff_to_millis*`.
- Error categories (`_MSVCP_VER >= 100`): `iostream/system/generic_category`, vtables + RTTI init via `init_misc`.
- Global lifecycle: `init_misc(void *base)` and `free_misc()`.

**Dependencies**
- Internal APIs from `msvcp90.h`: `operator_new/delete`, `cs_*`, `cv_*`, `basic_string_*`, RTTI/vtable macros, exception helpers.
- Win32 synchronization/time/thread APIs: critical sections, SRW/cv abstractions (through wrappers), threadpool, `InitOnceExecuteOnce`, `QueryPerformanceCounter`, etc.
- C runtime facilities: `strerror`, `rand_s`, `malloc/free`, `memmove`, `errno` constants.

**Integration role**
- Provides many stdlib ABI entry points that other MSVCP translation units expect to link against.
- Bridges STL/concurrency semantics to Wine/Windows primitives and ABI-specific symbol shapes (notably multiple mangled forms per version/arch).
- Supplies runtime type metadata and category singletons consumed by `<system_error>`-style code paths.

**Risks / pitfalls**
- High ABI fragility: function signatures/mangling and struct layout vary by `_MSVCP_VER`; wrong branch breaks binary compatibility.
- Concurrency edge cases:
  - `_Mtx_clear_owner/_reset_owner` manually adjust `count`; misuse can desync ownership state.
  - `broadcast_at_thread_exit` global list uses manual realloc/memmove; prone to subtle races/leaks if lifecycle assumptions change.
- Partial implementations/stubs (`FIXME` in `custom_category_*`) may diverge from native behavior.
- Error mapping completeness/order assumptions (binary search in `_Winerror_map`) depend on table sort correctness.

**Study notes**
- Read this file by feature clusters: (1) lock primitives, (2) condition/thread APIs, (3) error categories/maps, (4) CRT wrapper exports.
- Track `_MSVCP_VER` guards first; they are the main key to behavior.
- Verify global init/destroy paths against `msvcp_main.c` (`init_misc`/`free_misc` call order).


## FILE: `sources/gaming/wine/dlls/msvcp90/msvcp90.h`

**Purpose**
- Central internal header defining MSVCP ABI types, class-layout structs, function prototypes, version-conditional compatibility shims, and cross-file contracts.

**Important symbols / configuration**
- Version gates everywhere via `_MSVCP_VER` (core compatibility mechanism).
- Core runtime contracts:
  - Allocation/exception interfaces: `operator_new/delete`, `_X*` throw helpers, `_CxxThrowException`.
  - Concurrency abstraction types (`cs`, `cv`, `critical_section`, `_Condition_variable`) and `cs_*`/`cv_*` APIs (`>=110`).
  - IO/locale/facet/codecvt/ctype structs and method declarations.
  - Error category/types (`error_category`, `error_code`, `std_*_category`, `_Winerror_map_str`) (`>=100`).
- Fixed constants and ABI helpers: `CXX_EXCEPTION`, `ALIGNED_SIZE`, `_LOCK_*` ids, `_MAX_LOCK`.

**Dependencies**
- Windows headers (`windef.h`, `winbase.h`), C headers, and Wine C++ support (`cxx.h`).
- Assumes many types/macros defined by toolchain/CRT headers (`vtable_ptr`, calling convention macros, `__int64`, etc.).

**Integration role**
- Shared ABI contract for all `msvcp90` sources; struct layout correctness is critical for binary compatibility with MSVC-compiled apps.
- Declares init/free entry points (`init_exception`, `init_locale`, `init_io`, `init_misc`, etc.) used by process attach/detach flow.

**Risks / pitfalls**
- Layout drift risk: changing field order/size breaks external ABI.
- Version-conditional typedef differences (`streamoff`, `_Mbstatet`, small-string buffers, locale internals) can cause silent mismatch if misapplied.
- Wrapper macros for old versions (`memcpy_s`, etc.) are compatibility fallbacks, not full secure CRT semantics.

**Study notes**
- Treat as authoritative ABI map; when reviewing implementation files, always confirm branch-specific struct/prototype pairings here.
- For debugging crashes, compare expected mangled symbol + struct size for target `_MSVCP_VER` first.


## FILE: `sources/gaming/wine/dlls/msvcp90/msvcp_main.c`

**Purpose**
- DLL entrypoint and bootstrap layer for MSVCP: resolves external CRT/ConCRT symbols dynamically, initializes subsystem modules, and provides shared wrappers (`operator_new/delete`, `cs_*`, `cv_*`, globals like `_BADOFF`).

**Important symbols / configuration**
- `init_cxx_funcs()`:
  - Loads/probes runtime modules (`msvcr*.dll` or `ucrtbase.dll`, and `concrt*.dll` for newer versions).
  - Resolves mangled operator/new-handler/concurrency function pointers with arch/version-specific names.
- `DllMain`:
  - `DLL_PROCESS_ATTACH`: `init_cxx_funcs`, `_Init_locks` ctor, `init_exception/locale/io`, `init_misc`, `init_concurrency_details`.
  - `DLL_PROCESS_DETACH`: reverse teardown (`free_io`, `free_locale`, `_Init_locks` dtor, `free_misc`).
- Concurrency adapters:
  - `_MSVCP_VER 110..120`: thunk calls into Concurrency runtime methods.
  - `_MSVCP_VER >= 140`: direct SRW lock / condition variable wrappers.
- Exported globals/functions: `std_BADOFF`, `std_BADOFF_func`, `std_Fpz`, `std_Fpz_func`.

**Dependencies**
- Internal header `msvcp90.h`, Wine debug infra, Win32 loader APIs (`GetModuleHandleA`, `GetProcAddress`, `LoadLibraryA`).
- Runtime modules presence/compatibility (MSVCRT/UCRT/ConCRT).

**Integration role**
- Orchestrates runtime availability and initialization ordering for all other translation units.
- Provides indirection boundary so the same source can target multiple MSVC runtime generations.

**Risks / pitfalls**
- Dynamic symbol lookup brittleness: mangled names vary by arch and runtime version; missing exports degrade behavior.
- Minimal failure handling (mostly `FIXME` logging) means partial init can proceed with unresolved pointers.
- DllMain-order constraints: invoking complex subsystems during process attach/detach can be sensitive to loader-lock behavior.

**Study notes**
- For startup failures, inspect `init_cxx_funcs` resolution path first (runtime DLL names + symbol names).
- Validate attach/detach ordering when tracing leaks or shutdown crashes.
- Cross-check with `misc.c` for lock and misc runtime init assumptions.

