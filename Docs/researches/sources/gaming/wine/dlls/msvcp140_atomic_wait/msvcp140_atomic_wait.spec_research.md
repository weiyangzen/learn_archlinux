# Research: sources/gaming/wine/dlls/msvcp140_atomic_wait/msvcp140_atomic_wait.spec

Source group: `group-019148-2953ed74b46c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcp140_atomic_wait/Makefile.in`
- **Purpose**: Declares a Wine DLL module `msvcp140_atomic_wait.dll` and its build inputs.
- **Important symbols/configuration**:
  - `MODULE = msvcp140_atomic_wait.dll`
  - `IMPORTS = kernelbase msvcp140`
  - `SOURCES = main.c`
- **Dependencies**: Links against Wine’s `kernelbase` and `msvcp140` import libs.
- **Integration role**: Build-system entry that wires this compatibility DLL into Wine’s MSVC runtime surface.
- **Risks**: Minimal at this layer; correctness depends on exported symbol coverage in `.spec` and implementations in `main.c`.
- **Study notes**: The explicit import of `kernelbase` matches heavy usage of threadpool/WaitOnAddress APIs in code.

---

### `sources/gaming/wine/dlls/msvcp140_atomic_wait/main.c`
- **Purpose**: Implements part of Microsoft STL/CRT helper ABI for atomic wait, threadpool helpers, shared-mutex instance mapping, CRT alloc wrappers, and partial timezone DB APIs.
- **Important symbols/configuration**:
  - Thread/parallel APIs: `__std_parallel_algorithms_hw_threads`, `__std_*threadpool*`.
  - Atomic wait/notify wrappers: `__std_atomic_notify_*_direct`, `__std_atomic_wait_direct`, `__std_execution_*`.
  - Shared mutex registry keyed by instance pointer:
    - `shared_mutex`, `shared_mutex_elem`
    - global `shared_mutex_cs`, `shared_mutex_list`
    - `__std_acquire_shared_mutex_for_instance`, `__std_release_shared_mutex_for_instance`
  - CRT alloc wrappers: `__std_calloc_crt`, `__std_free_crt`.
  - TZDB structs/APIs: `tzdb_time_zones`, `tzdb_current_zone`, `tzdb_leap_second` and corresponding get/delete functions.
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(msvcp)`.
- **Dependencies**:
  - Win32 sync/threadpool/timezone APIs: `WaitOnAddress`, `WakeByAddress*`, `Create/Submit/Close/WaitForThreadpoolWorkCallbacks`, `EnumDynamicTimeZoneInformation`, `GetDynamicTimeZoneInformation`.
  - Wine internals: `wine/debug.h`, `wine/list.h`.
  - External symbol: `_Thrd_hardware_concurrency()` from MSVC runtime side.
- **Integration role**:
  - Acts as ABI shim so binaries expecting `msvcp140_atomic_wait.dll` can resolve STL runtime entry points.
  - Bridges MSVC-facing names to Wine/Windows primitives.
  - Provides partial timezone support with Windows zone names (not full IANA tzdb fidelity).
- **Risks**:
  - **Behavioral gaps**: Several TZDB paths are incomplete (`FIXME`, leap seconds stub).
  - **Encoding/data fidelity**: timezone names copied from wide chars to `char` byte-by-byte; non-ASCII likely lossy.
  - **Null-safety**: `__std_tzdb_get_leap_seconds` dereferences `new_size` without null check.
  - **OOM robustness**: multiple `malloc/calloc` calls unchecked.
  - **API parity**: returns Windows timezone names while interface name suggests tzdb semantics; potential app-level mismatch.
- **Study notes**:
  - `TZDB_ERROR_SUCCESS` is zero and relies on `calloc` zero-init.
  - `links` array is allocated/freed but not populated.
  - Shared mutex lifetime is refcounted by caller protocol; misuse can leave dangling pointers in consumers.

---

### `sources/gaming/wine/dlls/msvcp140_atomic_wait/msvcp140_atomic_wait.spec`
- **Purpose**: Export table for the DLL, defining stdcall entry points and marking unimplemented ones as `stub`.
- **Important symbols/configuration**:
  - Implemented exports include threadpool, atomic direct wait/notify, shared mutex acquire/release, CRT alloc/free, tzdb get/delete, hw thread query.
  - Stubbed exports include:
    - atomic helpers (`__std_atomic_compare_exchange_128`, indirect wait/notify variants, mutex/api-level helpers)
    - tzdb sys-info APIs (`__std_tzdb_get_sys_info`, `__std_tzdb_delete_sys_info`)
- **Dependencies**: Must stay consistent with implementations in `main.c` and loader expectations from MSVC-linked programs.
- **Integration role**: ABI contract layer; controls what external applications can resolve and what fails at runtime as stub.
- **Risks**:
  - Stubbed exports can break apps that require full STL atomic/tzdb behavior.
  - Signature drift risk if upstream MSVC ABI changes and `.spec` is not kept aligned.
- **Study notes**:
  - Good quick map for implemented vs missing coverage; useful starting point for prioritizing compatibility work.

