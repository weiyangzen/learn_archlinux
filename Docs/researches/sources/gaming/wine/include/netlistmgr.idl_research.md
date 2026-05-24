# Research: sources/gaming/wine/include/netlistmgr.idl

Source group: `group-019942-f3f41f88f39e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msxml6.idl`
- **Purpose:** Full COM/Automation IDL surface for MSXML 6.0 in Wine: DOM, SAX, schema object model (SOM), XSLT, XMLHTTP, and related coclasses.
- **Important symbols/config:**  
  `DOMNodeType`, SOM enums (`SOMITEMTYPE`, `SCHEMA*`), XHR enums/structs (`XHR_PROPERTY`, `XHR_COOKIE`, `XHR_CERT`), major interfaces (`IXMLDOMDocument3`, `ISAXXMLReader`, `IXMLHTTPRequest{,2,3}`), and `MSXML2` library coclasses (`DOMDocument60`, `XMLHTTP60`, etc.).
- **Dependencies:** `msxml6did.h`, `idispids.h`, imports `unknwn.idl`, `objidl.idl`, `oaidl.idl`, and `stdole2.tlb`.
- **Integration role:** Canonical type contract used by WIDL-generated proxies/stubs/type libraries and by Wine implementations of `msxml6` COM classes.
- **Risks:** Very large ABI surface; DISPID/UUID/signature mismatch breaks compatibility. Contains both Automation and raw COM variants, so marshaling and ownership semantics are easy to get wrong.
- **Study notes:** Map by subsystem first (DOM/SAX/XHR/SOM) rather than reading linearly; verify coclass default interfaces and threading model against implementation.

## `sources/gaming/wine/include/msxml6did.h`
- **Purpose:** MSXML6 DISPID include wrapper.
- **Important symbols/config:** Only include guard + `#include <msxml2did.h>`.
- **Dependencies:** `msxml2did.h`.
- **Integration role:** Reuses MSXML2 dispatch IDs for MSXML6 automation compatibility.
- **Risks:** Any divergence between msxml2 and msxml6 dispatch expectations would be hidden by this aliasing.
- **Study notes:** Treat as compatibility bridge, not a standalone definition file.

## `sources/gaming/wine/include/msxmldid.h`
- **Purpose:** Legacy MSXML dispatch ID constants for automation objects.
- **Important symbols/config:** `DISPID_XOBJ_*`, `DISPID_XMLDOCUMENT_*`, `DISPID_XMLELEMENT_*`, `DISPID_XMLATTRIBUTE_*`.
- **Dependencies:** Relies on `DISPID_NEWENUM` from COM/OLE headers.
- **Integration role:** Supports IDispatch invocation mapping for older MSXML object models.
- **Risks:** Numeric DISPID collisions or incorrect values cause script/runtime breakage.
- **Study notes:** Useful when debugging automation calls from legacy script hosts.

## `sources/gaming/wine/include/mtxdm.h`
- **Purpose:** Declares MTS/COM+ dispenser manager entrypoint.
- **Important symbols/config:** `HRESULT CDECL GetDispenserManager(IDispenserManager**)`.
- **Dependencies:** `comsvcs.h` for `IDispenserManager`.
- **Integration role:** Minimal import header for callers needing COM+ resource dispenser manager access.
- **Risks:** Calling convention mismatch (`CDECL`) would be fatal.
- **Study notes:** Verify implementation export name/signature in corresponding DLL.

## `sources/gaming/wine/include/mulres.idl`
- **Purpose:** OLE DB multiple-results interface contract (`IMultipleResults`).
- **Important symbols/config:** `DBRESULTFLAG` typedef/enum, `GetResult` + `RemoteGetResult` (`[call_as]` split local/remote marshalling).
- **Dependencies:** OLE DB types (`DB_LRESERVE`, `DBROWCOUNT`), COM base types, `IErrorInfo`.
- **Integration role:** Enables providers/consumers to iterate multiple rowsets/results from one command execution.
- **Risks:** RPC signature coupling between `GetResult` and `RemoteGetResult`; pointer optionality must match exactly.
- **Study notes:** Focus on `[local]` vs `[call_as]` semantics when debugging proxy/stub behavior.

## `sources/gaming/wine/include/multimon.h`
- **Purpose:** Placeholder header; intentionally empty.
- **Important symbols/config:** None.
- **Dependencies:** None.
- **Integration role:** Compatibility include to satisfy source expecting `<multimon.h>`.
- **Risks:** Consumers may assume symbols exist if they don’t include the proper modern header.
- **Study notes:** Likely retained for SDK parity only.

## `sources/gaming/wine/include/namespaceapi.h`
- **Purpose:** Win32 private namespace / boundary descriptor API declarations.
- **Important symbols/config:** `PRIVATE_NAMESPACE_FLAG_DESTROY`, `CreateBoundaryDescriptorW`, `AddSIDToBoundaryDescriptor`, `Create/Open/ClosePrivateNamespace`.
- **Dependencies:** Base Win32 types (`HANDLE`, `PSID`, `LPSECURITY_ATTRIBUTES`, etc.).
- **Integration role:** Public API surface for synchronization/security namespace isolation features.
- **Risks:** Security-sensitive API; misuse of boundary descriptors or close flags can leak handles or weaken isolation.
- **Study notes:** Pay attention to `W`-only declarations and expected lifetime (`DeleteBoundaryDescriptor`).

## `sources/gaming/wine/include/natupnp.idl`
- **Purpose:** NAT UPnP COM interfaces and type library (`NATUPNPLib`).
- **Important symbols/config:** `IStaticPortMapping{,Collection}`, `IDynamicPortMapping{,Collection}`, `INATEventManager`, `IUPnPNAT`, coclass `UPnPNAT`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `stdole2.tlb`.
- **Integration role:** Script/COM access to NAT traversal and port mapping administration.
- **Risks:** Automation API correctness matters for legacy apps; one parameter name appears typo’d (`orotocol`) though type/signature still governs ABI.
- **Study notes:** Validate DISPIDs and UUIDs first; automation clients depend on those, not C symbol spellings.

## `sources/gaming/wine/include/nb30.h`
- **Purpose:** NetBIOS 3.0 C API definitions.
- **Important symbols/config:** `NCB` struct, operation codes (`NCBCALL`, `NCBRECV`, etc.), status codes (`NRC_*`), helper structs (`ADAPTER_STATUS`, `LANA_ENUM`, session/find-name structs), `Netbios(PNCB)`.
- **Dependencies:** Win32 primitive/network types (`UCHAR`, `WORD`, `HANDLE`, callback).
- **Integration role:** Legacy network API compatibility for old Windows software.
- **Risks:** Struct layout/packing and 32/64-bit differences (`ncb_reserve` size) are critical ABI points.
- **Study notes:** Track async semantics (`ASYNCH`, `ncb_post`, `ncb_event`) when reproducing behavioral issues.

## `sources/gaming/wine/include/ncrypt.h`
- **Purpose:** CNG key storage/crypto API declarations (subset).
- **Important symbols/config:** `NCRYPT_*_HANDLE` types, property name constants, padding/usage/export flags, structs (`NCryptBufferDesc`, `NCRYPT_UI_POLICY`, etc.), core APIs (`NCryptOpenStorageProvider`, `NCryptCreatePersistedKey`, `NCryptSignHash`, ...).
- **Dependencies:** Basic Win32 types; assumes surrounding crypto headers provide algorithm/padding structs for some `void*` params.
- **Integration role:** Public surface for modern key management and asymmetric crypto operations.
- **Risks:** Incomplete header parity vs Windows SDK can cause missing symbols; security correctness depends on exact flag/property behavior.
- **Study notes:** Correlate these declarations with `ncrypt.dll` exports and CNG provider behavior.

## `sources/gaming/wine/include/ndattrib.idl`
- **Purpose:** Network Diagnostics Framework attribute/data model types (root causes, repairs, UI hints).
- **Important symbols/config:** enums `UI_INFO_TYPE`, `REPAIR_SCOPE`, `REPAIR_RISK`; structs `ShellCommandInfo`, `UiInfo` (discriminated union), `RepairInfo{,Ex}`, `RootCauseInfo`.
- **Dependencies:** COM IDL base imports and Windows types (`GUID`, `LPWSTR`, `SID`-related fields by id).
- **Integration role:** Shared schema consumed by NDF API calls and diagnostics workflows.
- **Risks:** Union `switch_is` correctness is essential for marshaling; nested pointer arrays (`pRepairs`) require strict ownership handling.
- **Study notes:** Good candidate for marshalling tests due to deep/nested structures.

## `sources/gaming/wine/include/ndfapi.h`
- **Purpose:** Public NDF procedural API declarations.
- **Important symbols/config:** `NDFHANDLE`, creation APIs (`NdfCreate*Incident`), diagnosis/execute/close APIs.
- **Dependencies:** `ndattrib.h` types, WinSock/Windows types (`SOCKET`, `SID`, `HWND`, `INFINITE`).
- **Integration role:** Entry points for invoking Windows network diagnostics scenarios.
- **Risks:** C++ default args on `NdfDiagnoseIncident` must remain guarded; C/C++ signature mismatch can break consumers.
- **Study notes:** Verify memory ownership contract for returned `RootCauseInfo**` in implementation/docs.

## `sources/gaming/wine/include/ndrtypes.h`
- **Purpose:** NDR/RPC interpreter metadata structures, flags, and format-character enums.
- **Important symbols/config:** `PARAM_ATTRIBUTES`, `INTERPRETER_OPT_FLAGS{,2}`, `NDR_PROC_HEADER_EXTS{64}`, `FORMAT_CHARACTER` (`FC_*`) plus many marshalling flag macros.
- **Dependencies:** Standard integer/boolean types; included by RPC runtime/stub code.
- **Integration role:** Core low-level ABI schema for generated RPC stubs and interpreters.
- **Risks:** Bitfield and enum value mismatches can corrupt marshalling, causing hard-to-debug RPC faults.
- **Study notes:** Treat numeric values as protocol constants; never “clean up” without cross-checking wire compatibility.

## `sources/gaming/wine/include/netcfgx.idl`
- **Purpose:** COM interfaces for network configuration components and locking.
- **Important symbols/config:** `INetCfg`, `INetCfgComponent`, `IEnumNetCfgComponent`, `INetCfgLock`, coclass `CNetCfg`; flags `NCF_*`, lock HRESULTs via `cpp_quote`.
- **Dependencies:** `unknwn.idl`, `wtypes.idl`.
- **Integration role:** Supports installation/configuration workflows for network components/adapters/protocol bindings.
- **Risks:** Write-lock protocol misuse (`AcquireWriteLock`/`ReleaseWriteLock`) can deadlock or fail configuration updates.
- **Study notes:** Sequence matters: `Initialize` -> changes -> `Apply`/`Cancel` -> `Uninitialize`.

## `sources/gaming/wine/include/netcon.idl`
- **Purpose:** Network Connections/ICS COM model (connection objects, sharing config, port mappings, manager).
- **Important symbols/config:** `INetConnection`, `INetSharingManager`, `INetSharingConfiguration`, mapping/property collections; enums for connection status/type/flags.
- **Dependencies:** `oaidl.idl`, `unknwn.idl`, `wtypes.idl`; GUID for `CLSID_NetSharingManager`.
- **Integration role:** Exposes classic “Network Connections” and Internet Connection Sharing automation/management surface.
- **Risks:** Mixed raw COM + automation patterns; pointer/allocator ownership of property structs is implementation-sensitive.
- **Study notes:** Distinguish base connection APIs from ICS-sharing APIs; they are related but separate layers.

## `sources/gaming/wine/include/netevent.h`
- **Purpose:** Minimal network-event constant header.
- **Important symbols/config:** `EVENT_EventlogStarted`.
- **Dependencies:** None visible.
- **Integration role:** Provides event ID constant compatibility for code that references this symbol.
- **Risks:** Essentially none beyond numeric mismatch.
- **Study notes:** Low-complexity compatibility shim.

## `sources/gaming/wine/include/netfw.idl`
- **Purpose:** Windows Firewall COM type library/contracts (legacy and modern policy/rule APIs).
- **Important symbols/config:** Large interface set: `INetFwProfile/Policy/Mgr`, `INetFwPolicy2`, `INetFwRule{,2,3}`, `INetFwRules`, service/app/open-port collections, product registration; library `NetFwPublicTypeLib` with coclasses.
- **Dependencies:** `icftypes.idl`, `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Central automation/configuration surface for firewall state, rules, and service restrictions.
- **Risks:** Backward compatibility burden is high; policy/rule semantics are security-critical, and COM/property errors can silently weaken enforcement.
- **Study notes:** Separate “XP-era profile model” (`INetFwMgr/Policy`) from “Vista+ rule model” (`INetFwPolicy2/INetFwRules`).

## `sources/gaming/wine/include/netioapi.h`
- **Purpose:** IP Helper/netio API declarations for interface/address/route/neighbor tables and conversions.
- **Important symbols/config:** `MIB_IF_ROW2`, `MIB_IPINTERFACE_ROW`, `MIB_UNICASTIPADDRESS_ROW`, `MIB_IPFORWARD_ROW2`, `MIB_IPNET_ROW2`, table wrappers, callback typedefs, many `Get*Table`/`Get*Entry`/`Convert*` APIs, `FreeMibTable`.
- **Dependencies:** `ntddndis.h`, and transitively many net types (`NET_LUID`, `SOCKADDR_INET`, `NL_*`, etc.).
- **Integration role:** Core networking introspection and route/interface control API surface used by modern network utilities/services.
- **Risks:** Structure size/version parity and ANY_SIZE-table handling are common bug sources; caller must free API-allocated tables correctly.
- **Study notes:** Confirm exact struct packing/field order against target SDK before changing.

## `sources/gaming/wine/include/netiodef.h`
- **Purpose:** NPI module ID primitives/macros for network programming interface registration.
- **Important symbols/config:** `NPI_MODULEID_TYPE`, `NPI_MODULEID`, `NmrIsEqualNpiModuleId()`, GUID definition macros, predefined `NPI_MS_*_MODULEID`.
- **Dependencies:** `GUID`, `LUID`, `IsEqualGUID`, `BOOLEAN`; compile-time behavior gated by `__WINE_INIT_NPI_MODULEID`.
- **Integration role:** Shared identifier definitions for network stack/provider component linkage.
- **Risks:** Macro mode (`definition` vs `extern`) can cause duplicate-definition/link issues if misused.
- **Study notes:** Check whether TU sets `__WINE_INIT_NPI_MODULEID` before including.

## `sources/gaming/wine/include/netlistmgr.idl`
- **Purpose:** Network List Manager COM interfaces for connectivity/network enumeration and costing.
- **Important symbols/config:** enums (`NLM_CONNECTIVITY`, `NLM_CONNECTION_COST`, etc.), structs (`NLM_DATAPLAN_STATUS`), interfaces `INetworkListManager`, `INetwork`, `INetworkConnection`, cost manager/events, coclass `NetworkListManager`.
- **Dependencies:** `oaidl.idl`, `objidl.idl`.
- **Integration role:** Used by apps/services to query connectivity state, network identity/category, and metered/cost information.
- **Risks:** Event interfaces imply subscription/callback lifecycle complexity; cost/connectivity flags are bitmasks and easy to misinterpret.
- **Study notes:** Keep object model map handy: manager -> networks/connections -> events/cost APIs.

## `sources/gaming/wine/include/newdev.h`
- **Purpose:** New Device Installation API declarations.
- **Important symbols/config:** install flags (`INSTALLFLAG_*`, `DIIRFLAG_*`), functions `UpdateDriverForPlugAndPlayDevices[A/W]`, `DiInstallDriver[A/W]`, `WINELIB_NAME_AW` aliases.
- **Dependencies:** `setupapi.h`.
- **Integration role:** Exposes driver-update/install entry points used by setup tools.
- **Risks:** Flag misuse can force installs or suppress interaction incorrectly; reboot-output pointer handling must be correct.
- **Study notes:** Differentiate PnP hardware-targeted update API vs INF install API.

## `sources/gaming/wine/include/nldef.h`
- **Purpose:** Network layer enum/type definitions shared by IP helper/netio.
- **Important symbols/config:** origins/states enums (`NL_PREFIX_ORIGIN`, `NL_SUFFIX_ORIGIN`, `NL_DAD_STATE`, `NL_ROUTE_ORIGIN`, `NL_NEIGHBOR_STATE`), route protocol aliases via `MAKE_ROUTE_PROTOCOL`, offload capability bitfield struct.
- **Dependencies:** Basic Win32 types.
- **Integration role:** Foundational constants for route/address/interface APIs.
- **Risks:** Enum numeric compatibility is externally observable; macro-generated dual names (`MIB_IPPROTO_*`, `PROTO_IP_*`) must stay stable.
- **Study notes:** Use as canonical semantic source when interpreting `netioapi` fields.

## `sources/gaming/wine/include/npapi.h`
- **Purpose:** Network provider (WNet provider DLL) contract: capabilities, callbacks, function pointer typedefs, notifications.
- **Important symbols/config:** `WNNC_*` capability flags, `PF_NP*` provider entrypoint typedefs, notification structs (`NOTIFYINFO`, `NOTIFYADD`, `NOTIFYCANCEL`), `WNetSetLastError[A/W]`.
- **Dependencies:** Win32 networking/resource types (`NETRESOURCEW`, `PLUID`, etc.).
- **Integration role:** Defines plug-in interface for redirector/network provider integration with WNet.
- **Risks:** Function-signature/calling-convention mismatch in provider exports causes runtime load/invoke failures.
- **Study notes:** This is an SPI-style header; prioritize exact typedef signatures over high-level behavior.

