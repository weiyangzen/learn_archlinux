# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_exposed_functions_list.h

Source group: `group-024595-6dc4fd3ee0d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/libmfx.def`
- **Purpose:** Windows export map for the dispatcher DLL; defines ABI-visible entry points.
- **Important symbols/config:** Exports legacy Media SDK init/session/video APIs, newer oneVPL loader/config/session APIs (`MFXLoad`, `MFXCreateSession`, etc.), and API 2.x memory/decode+VPP helpers.
- **Dependencies:** Must stay aligned with implemented symbols in `main.cpp` and function tables.
- **Integration role:** Contract boundary for apps/GStreamer QSV plugin linking to dispatcher.
- **Risks/study notes:** Export drift (missing/extra names) breaks runtime linking; ordering/name stability matters for consumers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/main.cpp`
- **Purpose:** Main dispatcher entrypoint implementation (init/close/session orchestration + generic passthroughs).
- **Important symbols/config:** `implTypes`/`implTypesRange` selection matrix, global `dispGuard`, `MFXInitEx`, `MFXInitEx2`, `MFXClose`, `MFXCloneSession`, `HandleSort`.
- **Dependencies:** `MFXLibraryIterator`, `MFX_DISP_HANDLE(_EX)`, logging macros, load helpers, function pointer tables.
- **Integration role:** Chooses candidate runtime DLLs from multiple storages, ranks them, initializes session, and forwards most APIs via tables.
- **Risks/study notes:** Complex fallback logic; behavior differs for UWP/non-UWP; close/re-init workaround is subtle; sorting policy (oneVPL/HW/iGPU/API/load status) directly affects selected backend.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_critical_section.cpp`
- **Purpose:** Minimal spinlock-based critical section implementation.
- **Important symbols/config:** `mfxEnterCriticalSection`, `mfxLeaveCriticalSection`, interlocked CAS/exchange wrappers, `SwitchToThread` wait.
- **Dependencies:** Windows intrinsics and `mfxCriticalSection` typedef.
- **Integration role:** Serializes global dispatcher operations (notably init/close paths).
- **Risks/study notes:** Busy-wait lock can contend under heavy multithreaded init/teardown; no fairness/backoff beyond thread yield.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_critical_section.h`
- **Purpose:** Lock type and RAII guard declaration.
- **Important symbols/config:** `typedef volatile mfxL32 mfxCriticalSection`, `MFXAutomaticCriticalSection`.
- **Dependencies:** `vpl/mfxdefs.h`.
- **Integration role:** Common synchronization primitive used across dispatcher code.
- **Risks/study notes:** Copy intentionally disabled; lock state is raw integer, so initialization discipline is important.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dispatcher.cpp`
- **Purpose:** Dispatcher handle lifecycle + runtime DLL loading/unloading + adapter query helpers.
- **Important symbols/config:** `MFX_DISP_HANDLE::LoadSelectedDLL/UnLoadSelectedDLL/Close`, `MFX_DISP_HANDLE_EX`, `MFXQueryAdapters*`, API 1.x vs 2.x init path (`MFXInitEx` vs `MFXInitialize`).
- **Dependencies:** Function description tables, DLL loader helpers, DXVA/DXGI probing, `MFXVideoSession` helper.
- **Integration role:** Core implementation behind session object state and dynamic symbol binding.
- **Risks/study notes:** Missing required symbols by API version causes rejection; clone path bypasses full init intentionally; adapter capability probing depends on successful dummy sessions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dispatcher.h`
- **Purpose:** Central dispatcher types/enums/function-table declarations.
- **Important symbols/config:** `eFunc`, `eVideoFunc2`, `_mfxSession`, `MFX_DISP_HANDLE`, `MFX_DISP_HANDLE_EX`, `APIFunc`/`APIVideoFunc2`.
- **Dependencies:** oneVPL headers and generated exposed-function list include.
- **Integration role:** ABI and internal structure definition shared across loader/dispatch units.
- **Risks/study notes:** Member order compatibility warning is critical; extending base session structs can break binary interoperability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dispatcher_defs.h`
- **Purpose:** Shared low-level constants/types/macros for dispatcher.
- **Important symbols/config:** `mfxModuleHandle`, `mfxFunctionPointer`, plugin path limits, `MFX_TRACER_WA_FOR_DS`.
- **Dependencies:** `vpl/mfxdefs.h`; optional logging headers.
- **Integration role:** Common definitions used by loader, iterator, logging.
- **Risks/study notes:** `MFX_TRACER_WA_FOR_DS` changes storage search ordering semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dispatcher_log.cpp`
- **Purpose:** Logging backend implementation (printf sink + optional ETW/file sinks).
- **Important symbols/config:** code-to-string tables, `DispatchLog` singleton, sink attach/detach/exchange, helper wrappers.
- **Dependencies:** Enabled only with `MFX_DISPATCHER_LOG`; optional ETW APIs.
- **Integration role:** Diagnostics for runtime discovery, selection, and load failures.
- **Risks/study notes:** Variadic formatting and sink fanout are performance-sensitive; compile-time flags heavily alter behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dispatcher_log.h`
- **Purpose:** Logging macros, levels, sink interfaces, singleton utilities.
- **Important symbols/config:** `DISPATCHER_LOG_*` macros, `IMsgHandler`, `DispatchLog`, `DSSingleTone`, ETW/File sink feature toggles.
- **Dependencies:** Active behavior gated by `MFX_DISPATCHER_LOG`.
- **Integration role:** Uniform instrumentation surface across dispatcher code.
- **Risks/study notes:** Macro-heavy API; disabled build strips logs entirely, impacting observability.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_driver_store_loader.cpp`
- **Purpose:** Resolve Intel graphics runtime location from Windows DriverStore via cfgmgr32 and registry keys.
- **Important symbols/config:** `DriverStoreLoader::GetDriverStorePath`, Intel device-id parsing (`VEN_8086`, `DEV_`), dynamic cfgmgr API binding.
- **Dependencies:** `cfgmgr32.dll`, registry APIs, dispatcher DLL loading helpers.
- **Integration role:** Enables secure/system-provided runtime discovery for hardware paths.
- **Risks/study notes:** String parsing is brittle; incorrect key names (`DriverStorePathForMediaSDK`/`...ForVPL`) or missing cfgmgr exports cause fallback/failure.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_driver_store_loader.h`
- **Purpose:** DriverStore loader interface and cfgmgr function pointer types.
- **Important symbols/config:** `Func_CM_*` typedefs, `DriverStoreLoader` members.
- **Dependencies:** `windows.h`, `cfgmgr32.h`, `devguid.h`; MinGW compatibility defines.
- **Integration role:** Header contract used by library iterator for storage probing.
- **Risks/study notes:** Compatibility shims indicate cross-toolchain fragility.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dxva2_device.cpp`
- **Purpose:** GPU adapter probing via D3D9/DXGI to obtain vendor/device IDs, LUID, adapter count.
- **Important symbols/config:** `DXDevice`, `D3D9Device`, `DXGI1Device`, `DXVA2Device`, `GetAdapterList`.
- **Dependencies:** `d3d9.dll`, `dxgi.dll`, COM interfaces, dynamic loading.
- **Integration role:** Supplies hardware identity for implementation/interface selection and adapter query APIs.
- **Risks/study notes:** Many failure branches depend on runtime graphics stack availability; remote desktop fallback logic (`UseAlternativeWay`) is a corner case.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_dxva2_device.h`
- **Purpose:** Declarations for DX adapter abstraction and probing helpers.
- **Important symbols/config:** `MFX_D3D9_ENABLED` policy, `DXDevice` hierarchy, `DXVA2Device`.
- **Dependencies:** Windows/DX types and VPL dispatcher adapter info.
- **Integration role:** Shared probing interface used by iterator/adapter query logic.
- **Risks/study notes:** Build-time D3D9 toggling changes code paths and behavior on older environments.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_exposed_functions_list.h`
- **Purpose:** Canonical macro list of exposed API 1.x video/core functions and intro API versions.
- **Important symbols/config:** `FUNCTION(...)` entries and `API_VERSION` blocks (1.0 and 1.19 for `MFXVideoCORE_QueryPlatform`).
- **Dependencies:** Included multiple times with different macro definitions.
- **Integration role:** Single source for function enum/dispatch/pseudo-table generation.
- **Risks/study notes:** No include guard by design; accidental edits can desync enums/tables/exported wrappers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_function_table.cpp`
- **Purpose:** Builds function metadata tables (`APIFunc`, `APIVideoFunc2`) and pseudo fallback stubs.
- **Important symbols/config:** macro expansion of `mfx_exposed_functions_list.h`, pseudo `MFX_ERR_UNKNOWN` functions.
- **Dependencies:** `mfx_dispatcher.h`.
- **Integration role:** Lets loader validate symbol presence per requested API level.
- **Risks/study notes:** If API version metadata is wrong, valid runtimes may be rejected or incompatible runtimes accepted.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_library_iterator.cpp`
- **Purpose:** Enumerates candidate runtime libraries across storages (registry, DriverStore, app/module paths).
- **Important symbols/config:** `MFXLibraryIterator::Init/SelectDLLVersion`, `SelectImplementationType`, merit-based registry selection, `GetImplPath`.
- **Dependencies:** DXVA2 probing, DriverStore loader, WinReg wrapper, DLL-name helpers.
- **Integration role:** Primary discovery engine feeding `MFXInitEx` candidate list.
- **Risks/study notes:** Storage-specific behavior is complex; merit/index tie logic controls selected runtime; Intel vendor/device matching can exclude otherwise loadable libraries.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_library_iterator.h`
- **Purpose:** Iterator/storage API declarations and storage ID taxonomy.
- **Important symbols/config:** storage enum (`MFX_DRIVER_STORE`, registry keys, app folder, oneVPL-specific IDs), `MFXLibraryIterator` state members.
- **Dependencies:** dispatcher types, driver store loader, optional win-reg wrapper.
- **Integration role:** Defines search-order abstraction used by main init flow.
- **Risks/study notes:** Compile-time `MFX_TRACER_WA_FOR_DS` changes enum values/order, so consistent compilation across units is required.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_load_dll.cpp`
- **Purpose:** Central DLL naming and dynamic loading helpers.
- **Important symbols/config:** default DLL name tables (`libmfxhw*`, `libvplswref*`, `libmfx*-gen`), `mfx_dll_load/get_addr/free`.
- **Dependencies:** Windows loader APIs; UWP/ARM conditionals.
- **Integration role:** Used by dispatcher, iterator, driver-store loader, DX probing.
- **Risks/study notes:** Hardcoded names are architecture-dependent; loader error-mode handling is important for silent probing behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_load_dll.h`
- **Purpose:** Public declarations for DLL-name and dynamic-loader helpers.
- **Important symbols/config:** `mfx_get_default_*` functions and raw load/get/free APIs.
- **Dependencies:** `mfx_dispatcher.h` types.
- **Integration role:** Shared utility interface across Windows dispatcher components.
- **Risks/study notes:** Declares `mfx_get_rt_dll_name` though not shown implemented here; worth verifying usage/definition elsewhere.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_vector.h`
- **Purpose:** Lightweight custom vector/iterator implementation used instead of STL vector in parts of dispatcher.
- **Important symbols/config:** `MFXVector<T>`, `iterator_tmpl`, manual `insert/push_back/erase/resize`.
- **Dependencies:** `vpl/mfxstructures.h`.
- **Integration role:** Used for handle and adapter collections in iterator/init code.
- **Risks/study notes:** `empty()` checks pointer, not size; frequent reallocation; no move semantics/allocator controls; potential performance and exception-safety limitations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_win_reg_key.cpp`
- **Purpose:** RAII wrapper around Windows registry key operations and value/key enumeration.
- **Important symbols/config:** `Open`, `Query`, `EnumKey`, `EnumValue`, null-termination safeguards for `REG_SZ`/`REG_MULTI_SZ`.
- **Dependencies:** Windows registry APIs; dispatcher logging.
- **Integration role:** Backend for registry-based runtime discovery (`MFXLibraryIterator`).
- **Risks/study notes:** Disabled for UWP builds; careful buffer-size handling is present but still error-prone in callers passing byte/char counts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfx_win_reg_key.h`
- **Purpose:** Registry wrapper declarations + typed `QueryKey` helpers.
- **Important symbols/config:** `RegKey<T>` type mapping, `WinRegKey` class, template overload for `bool`.
- **Dependencies:** Windows APIs, VPL common types.
- **Integration role:** Simplifies typed access in iterator and related code.
- **Risks/study notes:** Type mapping coverage is limited; misuse of size units in callers remains possible.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/mfxvideo++.h`
- **Purpose:** C++ convenience wrappers over C oneVPL/MediaSDK session and component APIs.
- **Important symbols/config:** `MFXVideoSession`, `MFXVideoENCODE`, `MFXVideoDECODE`, `MFXVideoVPP`.
- **Dependencies:** `vpl/mfxvideo.h` exported C API.
- **Integration role:** Used internally (e.g., dummy sessions for adapter capability probing) and potentially by C++ consumers.
- **Risks/study notes:** Destructors call `Close`; ownership/lifetime assumptions need care to avoid double-close patterns in copied/misused objects.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/dispatcher/windows/version.rc.in`
- **Purpose:** Windows version resource template for dispatcher binary metadata.
- **Important symbols/config:** `VER_FILEVERSION` from API version vars; product version from CMake project vars; string resources (“oneVPL Dispatcher”).
- **Dependencies:** CMake variable substitution and Windows RC toolchain.
- **Integration role:** Embeds build/version identity into produced DLL.
- **Risks/study notes:** File vs product version come from different variable sets; mismatches can confuse diagnostics/package validation.

