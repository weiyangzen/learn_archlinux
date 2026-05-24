# Research: sources/gaming/wine/dlls/netprofm/netprofm_private.h

Source group: `group-019224-7252fec63e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/netprofm/Makefile.in`
- **Purpose**: Builds `netprofm.dll` from `list.c`, `main.c`, and `netprofm.idl`.
- **Important config/symbols**:
  - `MODULE = netprofm.dll`
  - `IMPORTS = iphlpapi` (required for adapter/interface queries used in `list.c`)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefers native DLL behavior when available).
- **Dependencies**: Wine build system + `iphlpapi`.
- **Integration role**: Declares this DLL as Wine’s implementation of Windows Network List Manager COM server.
- **Risks**: Minimal at build-script level; behavior risk mainly comes from runtime stubs in source files.
- **Study notes**: Good entry point for confirming compile units and external import surface.

### `sources/gaming/wine/dlls/netprofm/list.c`
- **Purpose**: Core implementation of Network List Manager COM objects:
  - `INetworkListManager`
  - `INetworkCostManager`
  - `IConnectionPointContainer`
  - `INetwork`, `INetworkConnection`
  - Enumerators (`IEnumNetworks`, `IEnumNetworkConnections`)
- **Important symbols/configuration**:
  - Object structs: `list_manager`, `network`, `connection`, `connection_point`, `sink_entry`.
  - Factory entry: `HRESULT list_manager_create(void **obj)`.
  - Network discovery path: `get_network_adapters()` -> `init_networks()`.
  - Connectivity heuristics:
    - IPv4 connected if any AF_INET unicast address.
    - IPv4 internet if IPv4 gateway exists.
    - IPv6 local/global classification via `has_ipv6_address()`.
  - Cost APIs return permissive defaults (`NLM_CONNECTION_COST_UNRESTRICTED`, unknown data-plan fields).
- **Dependencies**:
  - COM/OLE headers (`objbase.h`, `ocidl.h`, `olectl.h`, `netlistmgr.h`)
  - IP helper / NetIO APIs (`iphlpapi.h`, `netioapi.h`, `GetAdaptersAddresses`, `GetBestInterface`, LUID/GUID conversion)
  - Wine list/debug infra (`wine/list.h`, `wine/debug.h`).
- **Integration role**:
  - Implements runtime objects created via class factory in `main.c`.
  - Exposes connection-point endpoints for event interfaces (`INetworkListManagerEvents`, etc.), but event machinery is mostly subscription bookkeeping.
- **Risks / gaps**:
  - Many COM automation methods are `E_NOTIMPL` (`IDispatch`/type info methods).
  - Eventing is semi-stub: `Advise` stores sinks, but no actual event firing; `EnumConnections` on connection point is `E_NOTIMPL`.
  - `init_networks()` logs “no support for detecting network changes”: snapshot-only model, no dynamic updates.
  - `GetAdapterId()` returns connection id, likely not true adapter GUID semantics.
  - Some APIs return `S_FALSE` when not found (`GetNetwork`, `GetNetworkConnection`), which callers must handle carefully.
- **Study notes**:
  - Focus review on lifetime management (refcount handoffs between manager/network/connection).
  - Validate connectivity semantics against Windows behavior, especially IPv6/global vs local mapping.
  - If extending, priority areas are dynamic change notifications and currently stubbed COM surfaces.

### `sources/gaming/wine/dlls/netprofm/main.c`
- **Purpose**: COM class factory and DLL class-object export for `CLSID_NetworkListManager`.
- **Important symbols/configuration**:
  - `struct netprofm_cf` with function pointer `create_instance`.
  - Static factory instance `list_manager_cf` bound to `list_manager_create`.
  - Exported entry: `DllGetClassObject`.
- **Dependencies**: COM/RPC headers (`objbase.h`, `rpcproxy.h`), `netlistmgr.h`, `netprofm_private.h`.
- **Integration role**: Connects COM activation (`CoCreateInstance`) to `list.c` object construction.
- **Risks**:
  - `AddRef`/`Release` on class factory are constant-return stubs (common in static factories, but non-owning semantics).
  - `LockServer` is effectively no-op.
- **Study notes**: This file is thin by design; functional behavior is almost entirely delegated to `list_manager_create`.

### `sources/gaming/wine/dlls/netprofm/netprofm.idl`
- **Purpose**: IDL registration hook for netprofm COM classes/interfaces via inclusion of `netlistmgr.idl`.
- **Important symbols/configuration**:
  - `#pragma makedep register` indicates registration metadata generation in Wine build flow.
- **Dependencies**: `netlistmgr.idl`.
- **Integration role**: Ensures COM type/library and class registration artifacts are produced for this DLL.
- **Risks**: No independent interface declarations here; correctness depends on `netlistmgr.idl`.
- **Study notes**: For interface contract analysis, inspect `netlistmgr.idl` rather than this file.

### `sources/gaming/wine/dlls/netprofm/netprofm.spec`
- **Purpose**: Declares exported DLL entry points.
- **Important symbols/configuration**:
  - `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` marked `-private`.
- **Dependencies**: Wine spec/export mechanism and corresponding implementations (some may be provided by shared Wine infrastructure/macros).
- **Integration role**: Defines callable ABI surface of `netprofm.dll`.
- **Risks**: Mismatch risk if declared exports diverge from actual linked implementations.
- **Study notes**: Useful when tracing loader/COM registration behavior and diagnosing missing export failures.

### `sources/gaming/wine/dlls/netprofm/netprofm_private.h`
- **Purpose**: Internal header exposing constructor used by class factory.
- **Important symbols/configuration**:
  - `HRESULT list_manager_create(void **);`
- **Dependencies**: Shared between `main.c` and `list.c`.
- **Integration role**: Minimal internal contract boundary between activation layer and implementation.
- **Risks**: Generic `void **` constructor signature is flexible but type-unsafe.
- **Study notes**: Small but central seam for object creation path; changes here ripple to activation logic.

