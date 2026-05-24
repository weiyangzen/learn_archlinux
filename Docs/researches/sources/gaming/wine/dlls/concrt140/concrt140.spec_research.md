# Research: sources/gaming/wine/dlls/concrt140/concrt140.spec

Source group: `group-018555-de6c8d2721b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/concrt140/Makefile.in`
- **Purpose:** Build definition for Wine’s `concrt140.dll` module (MSVC Concurrency Runtime compatibility layer).
- **Important config/symbols:**
  - `MODULE = concrt140.dll`
  - `PARENTSRC = ../msvcrt` (shares build/runtime infrastructure with msvcrt family)
  - `EXTRADEFS = -D_CONCRT=` (enables `_CONCRT`-gated code paths)
  - `SOURCES`: `concrt140.c`, `concurrency.c`, `details.c`, `exception_ptr.c`
- **Dependencies/integration role:** Ties together core entry/RTTI/exception wiring (`concrt140.c`) and container/runtime internals (`details.c`) into one DLL surface.
- **Risks/study notes:** Source list implies split ownership; ABI correctness depends on coordination with `.spec` exports and C++ name-mangled signatures.

## FILE: `sources/gaming/wine/dlls/concrt140/concrt140.c`
- **Purpose:** DLL bootstrap and C++ runtime glue for `concrt140`; provides allocation helpers, exception type/vtable setup, and process attach init.
- **Important symbols/configuration:**
  - Global resolved hooks from `msvcp140.dll`: `_Xmem`, `_Xout_of_range`
  - `operator_new`/`operator_delete` with `_callnewh` retry loop and `_Xmem()` failure path
  - Exception/RTTI machinery via `CREATE_*`, `DEFINE_RTTI_DATA`, `DEFINE_CXX_TYPE`, `_CxxThrowException`
  - Throw helpers: `throw_range_error`, `throw_exception`
  - `DllMain`: `init_cxx_funcs`, `INIT_RTTI`, `INIT_CXX_TYPE`, `msvcrt_init_concurrency`, `init_concurrency_details`
- **Dependencies:** `msvcrt.h`, `cppexcept`-style runtime pieces, Wine loader/debug APIs, and dynamically-loaded `msvcp140.dll` symbols.
- **Integration role:** Central initializer that makes C++ exception semantics and Concurrency runtime internals usable by exported APIs.
- **Risks/study notes:**
  - Hard dependency on decorated symbols in `msvcp140.dll`; mismatch breaks load.
  - `DllMain` does dynamic loading and symbol resolution under loader constraints.
  - Type/vtable/RTTI layout must remain ABI-accurate across arch variants.

## FILE: `sources/gaming/wine/dlls/concrt140/concrt140.spec`
- **Purpose:** Export table mapping mangled MSVC Concurrency Runtime symbols to Wine implementations/stubs across `arm`, `i386`, `win64`.
- **Important symbols/configuration:**
  - Heavy use of per-arch calling conventions (`cdecl`, `thiscall`, `stdcall`, `varargs`).
  - Large surface for scheduler/context/task/lock/event/concurrent containers.
  - Many entries are `stub`; many others bind to concrete C implementations (e.g., `_Concurrent_queue_base_v4__*`, `_Concurrent_vector_base_v4__*`, scheduler/context APIs).
- **Dependencies:** Must match exact mangled names and signatures expected by MSVC-built binaries.
- **Integration role:** ABI contract layer; controls what applications can link/call and whether behavior is implemented vs placeholder.
- **Risks/study notes:**
  - High regression risk if any signature/calling convention drifts.
  - Numerous stubs mean partial runtime behavior; app compatibility depends on which symbols are actually exercised.
  - Best read alongside implementations to identify “exported but unimplemented” gaps.

## FILE: `sources/gaming/wine/dlls/concrt140/details.c`
- **Purpose:** Implements core `Concurrency::details` internals, notably `_Concurrent_queue_base_v4` and `_Concurrent_vector_base_v4`, plus several context/task/threadpool helpers.
- **Important symbols/configuration:**
  - Queue internals: `_Page`, `threadsafe_queue`, `queue_data`, `QUEUES_NO=8`
  - Queue methods: ctor/dtor, `_Internal_push`, `_Internal_move_push`, `_Internal_pop_if_present`, `_Internal_empty`, `_Internal_size`, `_Internal_finish_clear`
  - Vector internals: segmented storage (`storage[3]`, dynamic `segment` up to `SEGMENT_SIZE`), growth/copy/assign/resize/compact functions
  - Error paths: `_vector_base_v4__Internal_throw_exception` uses `_Xout_of_range`/`throw_range_error`
  - Runtime object: `_Runtime_object` with incrementing id
  - Misc runtime hooks: `_Schedule_chore`/`_Reschedule_chore`/`_Release_chore`, context callback shims, task-event logger stubs
  - RTTI/vtable init via `init_concurrency_details`
  - Exported data: `byte_reverse_table[256]`
- **Dependencies:** Wine atomics/interlocked APIs, SEH macros (`__TRY/__FINALLY/__EXCEPT_ALL`), threadpool API, exception hooks from `concrt140.c`.
- **Integration role:** Provides much of the concrete behavior behind exported `.spec` symbols for containers and scheduling utilities.
- **Risks/study notes:**
  - Multiple `TODO`/`FIXME` and stubbed methods indicate incomplete exception/edge handling.
  - Spin-wait loops (`Sleep(0)` fallback) can cause contention/perf issues under load.
  - Bitmask logic uses shifts on literal `1`; width/signedness assumptions are fragile.
  - Concurrency correctness depends on subtle interlocked ordering and mixed atomic/non-atomic field access.

## FILE: `sources/gaming/wine/dlls/concrt140/details.h`
- **Purpose:** Shared declarations for `concrt140` internals and cross-file exception/runtime hooks.
- **Important symbols/configuration:**
  - Allocation API: `operator_new`, `operator_delete` with Wine alloc annotations
  - Exception/runtime hooks: `_CxxThrowException`, `_Xmem`, `_Xout_of_range`, `throw_range_error`
  - Cancellation probe: `Context_IsCurrentTaskCollectionCanceling`
  - Init entry: `init_concurrency_details(void*)`
- **Dependencies:** `windef.h`, `winternl.h`, `cppexcept.h`, standard `stdbool.h`/`stdlib.h`.
- **Integration role:** Contract header linking `concrt140.c` and `details.c` so container/runtime code can raise MSVC-compatible exceptions and initialize RTTI.
- **Risks/study notes:** Small but critical ABI surface; any signature mismatch here propagates into runtime faults across multiple exported entrypoints.

