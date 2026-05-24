# Research: sources/gaming/wine/dlls/dpvoice/dvoice_private.h

Source group: `group-018782-0f7e971781ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dpvoice/Makefile.in`
- **Purpose:** Build recipe for `dpvoice.dll` (Wine DirectPlay Voice module).
- **Important symbols/config:**  
  - `MODULE = dpvoice.dll`  
  - `IMPORTS = dxguid uuid` (GUID support dependencies)  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL if present)  
  - Version metadata identifies XP-era DirectPlay Voice product version.
  - `SOURCES`: `client.c`, `dpvoice.idl`, `main.c`, `server.c`.
- **Integration role:** Declares this DLL as a COM-style Wine component with IDL/class registration inputs.
- **Risks:** `--prefer-native` can mask Wine implementation gaps and produce host-dependent behavior.
- **Study notes:** Confirm how often fallback-to-native occurs in target game workloads.

### `sources/gaming/wine/dlls/dpvoice/client.c`
- **Purpose:** Implements `IDirectPlayVoiceClient` and `IDirectPlayVoiceTest` COM objects.
- **Important symbols/config:**  
  - `IDirectPlayVoiceClientImpl`, `IDirectPlayVoiceTestImpl` with `ref` counting.  
  - Vtables: `DirectPlayVoiceClient_Vtbl`, `DirectPlayVoiceTest_Vtbl`.  
  - Factories: `DPVOICE_CreateDirectPlayVoiceClient`, `DPVOICE_CreateDirectPlayVoiceTest`.
  - Only nontrivial API path: `dpvclient_GetCompressionTypes()` delegates to `DPVOICE_GetCompressionTypes()`.
- **Dependencies:** Win32 COM/runtime (`objbase`, `HeapAlloc`, `Interlocked*`), Wine debug logging, public `dvoice.h`, private `dvoice_private.h`.
- **Integration role:** Client-side COM surface wired into class factory in `main.c`.
- **Risks:**  
  - Most methods are `E_NOTIMPL`, so voice features are largely stubbed.  
  - `pUnkOuter` (aggregation) is ignored in create paths.  
  - `QueryInterface` does not validate/null-check `ppv` before write.
- **Study notes:** Prioritize implementation of `Initialize/Connect/Disconnect` and message-mask handling; those are core runtime paths for actual voice use.

### `sources/gaming/wine/dlls/dpvoice/dpvoice.idl`
- **Purpose:** COM class registration definitions for DirectPlay Voice client/server/test coclasses.
- **Important symbols/config:**  
  - `DirectPlayVoiceClient` CLSID `b9f3...d7d`  
  - `DirectPlayVoiceServer` CLSID `d3f5...3d3`  
  - `DirectPlayVoiceTest` CLSID `0f0f...11a`  
  - `threading(both)`, `progid`, `vi_progid`, `#pragma makedep register`.
- **Dependencies:** Interfaces (`IDirectPlayVoiceClient/Server/Test`) from `dvoice.h` type definitions.
- **Integration role:** Drives registry/type info generation used by COM activation and Wine registration helpers.
- **Risks:** If CLSIDs/progids diverge from Windows expectations, COM activation compatibility breaks.
- **Study notes:** Cross-check generated registry scripts against Windows behavior for legacy games/tools.

### `sources/gaming/wine/dlls/dpvoice/dpvoice.spec`
- **Purpose:** Wine export table for the DLL entry points.
- **Important symbols/config:**  
  - Public ordinal export: `DirectPlayVoiceCreate(ptr ptr)`  
  - Private COM exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Requires matching C implementations (some may come from generated/common Wine support; not shown in provided snippets).
- **Integration role:** Connects loader-visible entry points to COM/class-factory plumbing.
- **Risks:** Missing/mismatched export signatures can cause load-time or activation failures.
- **Study notes:** Verify all listed exports resolve at link time in this module build.

### `sources/gaming/wine/dlls/dpvoice/dvoice_private.h`
- **Purpose:** Internal header for cross-file dpvoice helpers/factory functions.
- **Important symbols/config:** Prototypes for `DPVOICE_CreateDirectPlayVoiceClient/Server/Test` and `DPVOICE_GetCompressionTypes`.
- **Dependencies:** Uses COM/Wine types (`IClassFactory`, `IUnknown`, `REFIID`, `DVCOMPRESSIONINFO`).
- **Integration role:** Shared contract between `main.c`, `client.c`, and `server.c`.
- **Risks:** Tight coupling to shared helper (`DPVOICE_GetCompressionTypes`) means signature/semantic drift breaks both client+server call sites.
- **Study notes:** Keep this header as single source of truth for internal factory ABI.

### `sources/gaming/wine/dlls/dpvoice/main.c`
- **Purpose:** Core DLL COM class-factory dispatch and top-level exported constructor stub.
- **Important symbols/config:**  
  - `IClassFactoryImpl` with `rclsid` + `pfnCreateInstanceFactory`.  
  - `DPVOICE_CFS[]` maps CLSIDs to create functions for client/server/test.  
  - `DllGetClassObject()` resolves CLSID.  
  - `DirectPlayVoiceCreate()` currently `E_NOTIMPL`.
- **Dependencies:** COM base headers, `rpcproxy.h`, `dvoice.h`, `dvoice_private.h`, Wine debug.
- **Integration role:** Entry point for COM activation of all three coclasses.
- **Risks:**  
  - `DICF_QueryInterface()` is stubbed and always `E_NOINTERFACE`.  
  - `DllGetClassObject()` ignores requested `riid`; returns class factory object directly without QI filtering.  
  - `DirectPlayVoiceCreate()` unimplemented, likely breaking legacy non-COM construction paths.
- **Study notes:** Highest-value fix area is class-factory COM correctness (`QI` behavior + `riid` validation).

### `sources/gaming/wine/dlls/dpvoice/server.c`
- **Purpose:** Implements `IDirectPlayVoiceServer` COM object and shared compression-enum helper.
- **Important symbols/config:**  
  - `DPVOICE_GetCompressionTypes()` returns one codec entry: PCM 64 kbit/s with fixed GUID/name.  
  - `IDirectPlayVoiceServerImpl`, vtable `DirectPlayVoiceServer_Vtbl`, factory `DPVOICE_CreateDirectPlayVoiceServer`.
- **Dependencies:** Win32 COM/runtime, Wine debug, `dvoice.h`; helper is consumed by both server and client paths.
- **Integration role:** Server-side DirectPlay Voice surface; currently mostly a stub except codec enumeration.
- **Risks:**  
  - Nearly all server methods return `E_NOTIMPL`.  
  - Buffer packing in `DPVOICE_GetCompressionTypes()` assumes caller-provided contiguous block for struct + string; misuse by caller can cause confusion.
  - Aggregation (`pUnkOuter`) ignored in create path.
- **Study notes:** `DPVOICE_GetCompressionTypes()` is currently the only practical behavior and a good compatibility anchor for tests.

