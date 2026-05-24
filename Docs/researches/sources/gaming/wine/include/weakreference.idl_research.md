# Research: sources/gaming/wine/include/weakreference.idl

Source group: `group-019957-9a60941283e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/wbemdisp.idl`
- **Purpose:** IDL for `WbemScripting` COM automation library (WMI scripting surface), defining enums, dispatch interfaces, and coclasses used by scripting clients.
- **Important symbols/configuration:**  
  - Library UUID/version: `WbemScripting` v1.2.  
  - Core interfaces: `ISWbemLocator`, `ISWbemServices`, `ISWbemObject`, `ISWbemObjectSet`, `ISWbemSecurity`, plus property/method/qualifier/privilege helper sets.  
  - Large enum surface for flags/errors/types: `WbemFlagEnum`, `WbemChangeFlagEnum`, `WbemComparisonFlagEnum`, `WbemErrorEnum`, `WbemCimtypeEnum`, auth/impersonation enums.  
  - Coclasses: `SWbemLocator`, `SWbemNamedValueSet`.
- **Dependencies:** `dispex.idl`, `stdole2.tlb`, COM Automation types (`IDispatch`, `BSTR`, `VARIANT`, `HRESULT`, etc.).
- **Integration role:** Contract layer for Wine’s WMI scripting compatibility; consumers compile against this ABI and expect Windows-compatible DISPIDs/default args/UUIDs.
- **Risks:** High compatibility sensitivity (UUIDs, DISPIDs, defaults, flag values); async/sync pairs and similarly named methods (`Put_`, `Delete_`, etc.) are easy to mismatch; very broad error enum must stay exact.
- **Study notes:** Track object graph from `ISWbemLocator::ConnectServer` → `ISWbemServices`; then query/object lifecycle (`ExecQuery`, `Get`, `Put_`, `ExecMethod`, security/privileges).

## `sources/gaming/wine/include/wbemprov.idl`
- **Purpose:** Minimal COM type library for WMI provider-side administrative locator.
- **Important symbols/configuration:** `library WbemProviders_v1` and coclass `WbemAdministrativeLocator` exposing `IWbemLocator`.
- **Dependencies:** Implicit dependency on `IWbemLocator` definition from WMI IDLs/headers.
- **Integration role:** Registration/type identity compatibility for components expecting this provider library/coclass.
- **Risks:** Thin file means UUID mismatch would be the major breakage point.
- **Study notes:** Compare UUIDs and coclass naming with corresponding runtime class registration.

## `sources/gaming/wine/include/wct.h`
- **Purpose:** Wait Chain Traversal API declarations (deadlock/wait diagnostics).
- **Important symbols/configuration:**  
  - Limits/flags: `WCT_MAX_NODE_COUNT`, `WCT_OBJNAME_LENGTH`, session/getinfo flags.  
  - Types: `WCT_OBJECT_TYPE`, `WCT_OBJECT_STATUS`, `WAITCHAIN_NODE_INFO`.  
  - API: `OpenThreadWaitChainSession`, `GetThreadWaitChain`, `CloseThreadWaitChainSession`, COM callback registration.
- **Dependencies:** Win32 base types (`DWORD`, `LARGE_INTEGER`, `WCHAR`, `HRESULT`, `GUID`).
- **Integration role:** Enables tooling/runtime diagnostics to inspect thread wait dependencies.
- **Risks:** ABI layout of `WAITCHAIN_NODE_INFO` union must match Windows exactly; flags accepted by API are narrowly constrained.
- **Study notes:** Verify packing/union behavior and callback signatures first; these are the compatibility-critical pieces.

## `sources/gaming/wine/include/wdbgexts.h`
- **Purpose:** Windbg extension API contracts (callback table + helper function pointer typedefs).
- **Important symbols/configuration:** `EXT_API_VERSION`, `WINDBG_EXTENSION_APIS`, and callback typedefs for memory, symbols, disassembly, thread context, stack trace.
- **Dependencies:** Debugger/Win32 types (`PCONTEXT`, `ULONG_PTR`, `PCSTR`).
- **Integration role:** Lets extension DLLs and dbghelp-like components exchange host callback tables.
- **Risks:** Function pointer signature drift or 32/64-bit assumptions can break extension interoperability.
- **Study notes:** Check pointer-sized fields (`ULONG_PTR`) and legacy 32-bit stack trace struct fields when auditing cross-arch behavior.

## `sources/gaming/wine/include/weakreference.idl`
- **Purpose:** COM/WinRT weak reference interfaces.
- **Important symbols/configuration:** `IWeakReference::Resolve(REFIID)->IInspectable*`; `IWeakReferenceSource::GetWeakReference`.
- **Dependencies:** `inspectable.idl`, `IUnknown`, `IInspectable`.
- **Integration role:** Base contract for WinRT-style lifetime decoupling without strong reference cycles.
- **Risks:** `Resolve` typing (`iid_is`) and ownership semantics are correctness-critical; misuse can cause stale pointer bugs.
- **Study notes:** Pair this with implementation of WinRT object lifetime/refcount semantics.

## `sources/gaming/wine/include/webservices.h`
- **Purpose:** Large public C header for Windows Web Services API (`Ws*`), covering XML processing, channels/listeners, security, proxy/service operations, and serialization metadata.
- **Important symbols/configuration:**  
  - Opaque handles/types: `WS_ERROR`, `WS_HEAP`, `WS_CHANNEL`, `WS_MESSAGE`, etc.  
  - Extensive enums for properties/states/options (`WS_CHANNEL_PROPERTY_ID`, `WS_MESSAGE_PROPERTY_ID`, `WS_SECURITY_*`, transfer modes, encodings).  
  - Metadata descriptors for schema-driven serialization (`WS_STRUCT_DESCRIPTION`, `WS_FIELD_DESCRIPTION`, `WS_ELEMENT_DESCRIPTION`, unions/enums).  
  - Very large function surface (`WsCreate*`, `WsOpen*`, `WsRead*`, `WsWrite*`, `WsCall`, `WsSendMessage`, etc.).  
  - Error/status constants (`WS_E_*`, `WS_S_*`) and helper macros.
- **Dependencies:** Broad Win32 type ecosystem (`GUID`, `FILETIME`, `HRESULT`, callback conventions, alignment macros).
- **Integration role:** ABI contract for clients/servers using WS-* stack and message/XML plumbing; central to any compatible `webservices.dll`.
- **Risks:**  
  - Header currently shows duplicate declarations (`WsResetMessage`, `WsRequestReply`) which can signal generation/sync issues.  
  - Massive API breadth increases partial-implementation mismatch risk.  
  - Layout/packing/alignment-sensitive structs (notably descriptor tables and aligned doubles).
- **Study notes:** Start by grouping surface into subsystems: error/heap, reader/writer, message, channel/listener, proxy/service, metadata serializers; then map implemented vs declared API coverage.

## `sources/gaming/wine/include/websocket.h`
- **Purpose:** Minimal WebSocket client-handle API declarations.
- **Important symbols/configuration:** `WEB_SOCKET_HANDLE`, `WEB_SOCKET_PROPERTY_TYPE`, `WEB_SOCKET_PROPERTY`, APIs for create/abort/delete.
- **Dependencies:** Standard Win32 types (`HRESULT`, `PVOID`, `ULONG`, handle macros).
- **Integration role:** Defines the lightweight ABI expected by code using `websocket.dll`-style client handle management.
- **Risks:** Limited surface here implies likely incomplete feature exposure vs full Windows API.
- **Study notes:** Track where additional websocket APIs live; this header appears intentionally minimal.

## `sources/gaming/wine/include/werapi.h`
- **Purpose:** Windows Error Reporting (WER) constants, enums, structs, and function declarations.
- **Important symbols/configuration:**  
  - Submission flags (`WER_SUBMIT_*`), param indices (`WER_P0..WER_P9`).  
  - Core types: `HREPORT`, `WER_REPORT_INFORMATION`, `WER_DUMP_CUSTOM_OPTIONS`, `WER_EXCEPTION_INFORMATION`.  
  - API surface for report creation/submission/metadata/file/memory registration.
- **Dependencies:** Win32/UI/debug types (`HANDLE`, `HWND`, `PEXCEPTION_POINTERS`, `PCWSTR`).
- **Integration role:** Contract for crash/hang reporting paths and custom report enrichment.
- **Risks:** Buffer-size-constrained fields and strict parameter index limits; behavior depends on unimplemented backend/reporting service.
- **Study notes:** Validate which APIs are stubs vs functional in runtime libraries before relying on submission semantics.

## `sources/gaming/wine/include/wfext.h`
- **Purpose:** Legacy File Manager extension interface definitions (messages, structs, entry points).
- **Important symbols/configuration:** `FMEVENT_*`, `FM_GET*` message IDs, A/W struct pairs (`FMS_LOAD`, `FMS_HELPSTRING`, file/drive info), extension proc typedefs and exports.
- **Dependencies:** Win32 UI/message types (`HWND`, `HMENU`, `WM_USER`, `HBITMAP`), Wine A/W helper macros (`WINELIB_NAME_AW`, `DECL_WINELIB_TYPE_AW`).
- **Integration role:** Compatibility layer for very old shell/File Manager extension plugins.
- **Risks:** Legacy API, low modern usage; A/W aliasing and struct size assumptions are common break points.
- **Study notes:** Focus on message contract correctness and encoding-neutral macro expansion.

## `sources/gaming/wine/include/wia.h`
- **Purpose:** Version-selecting umbrella include for WIA, choosing XP vs Longhorn-era header by `_WIN32_WINNT`.
- **Important symbols/configuration:**  
  - Guard against direct Wine-source usage (`__WINESRC__` requires explicit `wia_lh.h`/`wia_xp.h`).  
  - Conditional includes: `wia_lh.h` for `>=0x0600`, `wia_xp.h` for `>=0x0501`.
- **Dependencies:** Build-time `_WIN32_WINNT` definition and underlying WIA headers.
- **Integration role:** Keeps consumer-facing include behavior aligned with Windows SDK version targeting.
- **Risks:** Wrong target macro yields missing interface generation or version skew.
- **Study notes:** Ensure build system sets `_WIN32_WINNT` consistently across translation units.

## `sources/gaming/wine/include/wia_lh.idl`
- **Purpose:** Longhorn/Vista+ WIA COM IDL with both WIA 1.x and WIA 2.0-style interfaces and additional transfer/preview/capability contracts.
- **Important symbols/configuration:**  
  - Data structs: `WIA_DITHER_PATTERN_DATA`, `WIA_FORMAT_INFO`, `WIA_DEV_CAP`, `WiaTransferParams`.  
  - Interfaces: `IWiaDevMgr`, `IEnumWIA_DEV_INFO`, `IWiaEventCallback`, plus newer `IWiaItem2`, `IEnumWiaItem2`, `IWiaPreview`, `IWiaTransferCallback`, `IWiaDevMgr2`.  
  - Coclass: `WiaDevMgr2`.  
  - `CLSID_WiaDevMgr` GUID embedded via `cpp_quote`.
- **Dependencies:** `unknwn.idl`, `oaidl.idl`, `propidl.idl`, and C-side `wiadef.h`.
- **Integration role:** Primary COM contract for modern scanner/camera integration and event-driven item transfer.
- **Risks:** Some interfaces intentionally incomplete (`/* FIXME: fill in */`), so declared contract is partial; marshaling for arrays/BSTR lists must stay exact.
- **Study notes:** Distinguish legacy `IWiaItem` paths from `IWiaItem2` flows; prioritize `IWiaDevMgr2` + transfer callback pipeline.

## `sources/gaming/wine/include/wia_xp.idl`
- **Purpose:** XP-era WIA IDL subset (older interface set only).
- **Important symbols/configuration:** Defines `IWiaDevMgr`, `IEnumWIA_DEV_INFO`, placeholder `IWiaPropertyStorage`/`IWiaItem`, and `IWiaEventCallback`.
- **Dependencies:** Same base IDLs and `wiadef.h` include quote.
- **Integration role:** Compatibility contract for applications targeting WIA 1.x on XP-level APIs.
- **Risks:** Placeholder interfaces mean behavioral/API completeness is limited.
- **Study notes:** Compare with `wia_lh.idl` to identify added interfaces and migration deltas.

## `sources/gaming/wine/include/wiadef.h`
- **Purpose:** Small constants header for WIA enumeration flags and HRESULT facility/code.
- **Important symbols/configuration:** `WIA_DEVINFO_ENUM_ALL`, `WIA_DEVINFO_ENUM_LOCAL`, `FACILITY_WIA`, `WIA_S_NO_DEVICE_AVAILABLE`.
- **Dependencies:** `MAKE_HRESULT`, severity/facility macros from core Windows headers.
- **Integration role:** Shared constants consumed by WIA headers/implementations.
- **Risks:** Minimal, but HRESULT composition must match expected values.
- **Study notes:** Treat as foundational constants; ensure included before code using WIA status codes.

## `sources/gaming/wine/include/wimgapi.h`
- **Purpose:** Very small declaration slice for WIM mount list structure.
- **Important symbols/configuration:** `WIM_MOUNT_LIST` with WIM path, mount path, image index, RW flag.
- **Dependencies:** Win32 path/size types (`WCHAR`, `MAX_PATH`, `DWORD`, `BOOL`).
- **Integration role:** Data contract likely shared with image/mount management APIs elsewhere.
- **Risks:** Header is minimal; full WIMGAPI surface likely incomplete/not present here.
- **Study notes:** Locate companion declarations/implementations before assuming feature coverage.

## `sources/gaming/wine/include/winapifamily.h`
- **Purpose:** API family partition macros controlling conditional exposure of Windows APIs.
- **Important symbols/configuration:**  
  - Family constants (`WINAPI_FAMILY_*`) and default `WINAPI_FAMILY_DESKTOP_APP`.  
  - Partition predicates (`WINAPI_PARTITION_DESKTOP`, `APP`, `PC_APP`, `PHONE_APP`, `SYSTEM`).  
  - `WINAPI_FAMILY_PARTITION(x)` passthrough macro.
- **Dependencies:** Preprocessor-only; consumed by many headers.
- **Integration role:** Central gating shim to emulate Windows SDK partition behavior in Wine headers.
- **Risks:** Simplified equality-based predicates may not cover all nuanced Windows family compositions.
- **Study notes:** When debugging missing declarations, inspect `WINAPI_FAMILY` and partition macros first.

