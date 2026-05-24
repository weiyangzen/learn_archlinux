# Research: sources/gaming/wine/include/realtimeapiset.h

Source group: `group-019947-5a1aabed4687`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/propkey.h`
- **Purpose:** Declares a very large catalog of Windows `PROPERTYKEY` constants (`PKEY_*`) used across shell/properties APIs.
- **Important symbols/configuration:** Repeated `DEFINE_PROPERTYKEY(name, fmtid-guid-parts, pid)` invocations; grouped domains include Address, Audio, Contact, Device, GPS, Photo, Music, Message, Search, Video, etc.
- **Dependencies:** Requires [`propkeydef.h`] macro behavior and `PROPERTYKEY` type definitions from shell/property headers transitively.
- **Integration role:** Central namespace bridge so Wine components and apps can use canonical property IDs matching Windows.
- **Risks:** Any wrong `fmtid/pid` pairing causes silent interoperability bugs (wrong property lookup/formatting); duplicate or missing keys can break API parity.
- **Study notes:** Treat this as data/ABI surface, not logic; diff against Windows SDK key sets when validating compatibility.

### `sources/gaming/wine/include/propkeydef.h`
- **Purpose:** Defines helper macros/types for declaring and comparing `PROPERTYKEY`.
- **Important symbols/configuration:** `PID_FIRST_USABLE`, `REFPROPERTYKEY`, `DEFINE_PROPERTYKEY` (changes behavior with `INITGUID`/C++), `IsEqualPropertyKey`, C++ `==`/`!=` operators.
- **Dependencies:** Needs `PROPERTYKEY`, `IsEqualIID`, `EXTERN_C`, `DECLSPEC_SELECTANY` from core COM headers.
- **Integration role:** Foundation used by [`propkey.h`] and other property-key declarations to keep declaration/definition semantics correct across translation units.
- **Risks:** Wrong `INITGUID` usage can create multiple-definition/link issues; C vs C++ macro path differences can cause signature mismatches.
- **Study notes:** Verify this file first when debugging unresolved/duplicate `PKEY_*` symbols.

### `sources/gaming/wine/include/propsys.idl`
- **Purpose:** IDL contract for Windows Property System COM interfaces, enums, and helper exports.
- **Important symbols/configuration:** `IPropertyStore`, `IPropertySystem`, `IPropertyDescription*`, `IPropertyStoreFactory`, `IPersistSerializedPropStorage*`; flag enums (`GETPROPERTYSTOREFLAGS`, `PROPDESC_*`); `PSSTDAPI` function prototypes.
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`, `ocidl.idl`, `shtypes.idl`, `structuredquerycondition.idl`; includes `propkeydef.h`.
- **Integration role:** Generates ABI-compatible COM declarations and marshalling metadata consumed by Wine property-system implementations and clients.
- **Risks:** IDL signature drift (pointer attrs, `[local]`, enum values) can break cross-module COM calls and RPC marshalling.
- **Study notes:** Pay attention to `[call_as]` pairs and local-only interfaces; these often explain behavior differences vs native Windows.

### `sources/gaming/wine/include/propvarutil.h`
- **Purpose:** Declares property-variant/variant conversion utilities and C++ inline helpers.
- **Important symbols/configuration:** `PropVariantChangeType`, `PropVariantTo*`, `InitPropVariantFrom*`, compare/change enums (`PROPVAR_CHANGE_FLAGS`, `PROPVAR_COMPARE_*`), `PSSTDAPI`.
- **Dependencies:** Includes `shtypes.h`, `shlwapi.h`; relies on `PROPVARIANT`, `VARIANT`, `SHStrDupW`, storage serialization structs.
- **Integration role:** Shared conversion layer for property system consumers and implementations.
- **Risks:** Memory ownership mistakes (allocated strings/buffers), incorrect `vt` tagging, and C/C++ path differences can cause leaks or invalid reads.
- **Study notes:** Inline helpers are minimal and do little validation; callers must enforce type correctness and cleanup discipline.

### `sources/gaming/wine/include/prsht.h`
- **Purpose:** Declares property sheet/wizard APIs, structures, notifications, flags, and convenience macros.
- **Important symbols/configuration:** `PROPSHEETPAGE[A/W]_V1..V4`, `PROPSHEETHEADER[A/W]`, `PropertySheet*`, `CreatePropertySheetPage*`, `PSM_*` messages, `PSN_*` notifications, `PSH_*`/`PSP_*` flags.
- **Dependencies:** Common controls/windowing types/macros (`HWND`, `DLGPROC`, `SNDMSG`, `WINELIB_NAME_AW`).
- **Integration role:** UI contract for Control Panel-style tabbed dialogs and wizard workflows.
- **Risks:** Structure-size/version mismatches (`dwSize`) are a common source of runtime misbehavior; ANSI/Unicode mixups remain high-risk.
- **Study notes:** Message macro layer is significant; many callers interact via `PSM_*` rather than direct function APIs.

### `sources/gaming/wine/include/psapi.h`
- **Purpose:** Declares Process Status API types and functions for process/module/memory inspection.
- **Important symbols/configuration:** `MODULEINFO`, `PROCESS_MEMORY_COUNTERS`, `PSAPI_WORKING_SET_EX_INFORMATION`; functions like `EnumProcesses`, `EnumProcessModulesEx`, `GetProcessMemoryInfo`; `PSAPI_VERSION` remapping to `K32*`.
- **Dependencies:** Core Win32 types, module/process handles, A/W aliasing macros.
- **Integration role:** Compatibility layer for tooling/profiling/debugging software expecting PSAPI behavior.
- **Risks:** `PSAPI_VERSION` macro remaps symbol names; mismatched expectations across SDK/app versions can break linking/runtime behavior.
- **Study notes:** Verify whether caller expects legacy `psapi.dll` exports vs `kernel32` `K32*` aliases.

### `sources/gaming/wine/include/pshpack1.h`
- **Purpose:** Pushes structure packing to 1-byte alignment.
- **Important symbols/configuration:** `#pragma pack(push,1)` plus MSVC warning suppression (`4103`).
- **Dependencies:** Compiler pragma support.
- **Integration role:** Included before packed struct declarations to match Windows ABI.
- **Risks:** Missing matching pop header can corrupt packing for subsequent headers.
- **Study notes:** Always track include balance with corresponding pop header usage in the same include chain.

### `sources/gaming/wine/include/pshpack2.h`
- **Purpose:** Pushes structure packing to 2-byte alignment.
- **Important symbols/configuration:** `#pragma pack(push,2)`.
- **Dependencies:** Compiler pragma support.
- **Integration role:** ABI control for specific legacy/on-wire struct layouts.
- **Risks:** Pack-state leakage across headers if not restored.
- **Study notes:** Useful to inspect when strange field offsets appear in interop bugs.

### `sources/gaming/wine/include/pshpack4.h`
- **Purpose:** Pushes structure packing to 4-byte alignment.
- **Important symbols/configuration:** `#pragma pack(push,4)`.
- **Dependencies:** Compiler pragma support.
- **Integration role:** Matches many Win32 structure alignment requirements.
- **Risks:** Incorrect nesting/pop order leads to hard-to-find ABI corruption.
- **Study notes:** Commonly paired with networking/telephony headers using fixed packing contracts.

### `sources/gaming/wine/include/pshpack8.h`
- **Purpose:** Pushes structure packing to 8-byte alignment.
- **Important symbols/configuration:** `#pragma pack(push,8)`.
- **Dependencies:** Compiler pragma support.
- **Integration role:** Needed for default 64-bit-aligned ABI regions and some COM structs.
- **Risks:** Same pack leakage hazard; especially problematic across mixed 32/64-bit builds.
- **Study notes:** Check packing stack if structure `sizeof` differs from Windows SDK expectations.

### `sources/gaming/wine/include/pstore.idl`
- **Purpose:** IDL for Protected Storage (`PStore`) COM interfaces and type library.
- **Important symbols/configuration:** `IPStore`, `IEnumPStoreItems`, `IEnumPStoreTypes`, structs (`PST_PROVIDERINFO`, `PST_ACCESSRULESET`, etc.), constants (`PST_KEY_CURRENT_USER`, `PST_E_TYPE_EXISTS`).
- **Dependencies:** Imports `wtypes.idl`, `oaidl.idl`; uses COM and GUID-based type/subtype model.
- **Integration role:** Defines ABI for legacy credential/secret storage APIs expected by older apps.
- **Risks:** Security-sensitive API surface; incorrect semantics or buffer ownership can expose or corrupt protected data flows.
- **Study notes:** This is legacy Windows tech; compatibility correctness matters more than feature expansion.

### `sources/gaming/wine/include/qedit.idl`
- **Purpose:** IDL for DirectShow Editing Services / qedit-era media COM interfaces.
- **Important symbols/configuration:** `ISampleGrabber`, `ISampleGrabberCB`, `IMediaDet`, timeline interfaces (`IAMTimeline*`), coclasses (`SampleGrabber`, `MediaDet`, `AMTimeline`), custom error codes.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, `amstream.idl`, `msxml.idl`; relies on DirectShow media types.
- **Integration role:** Supports apps using legacy capture/frame-grab/timeline editing COM contracts.
- **Risks:** Many methods are `[local]` and pointer-heavy; ABI mismatches or partial implementation commonly break media tools.
- **Study notes:** Separate “interface declaration presence” from “runtime implementation completeness” when evaluating app compatibility.

### `sources/gaming/wine/include/qos2.h`
- **Purpose:** Declares Windows QoS2 socket flow management API.
- **Important symbols/configuration:** `QOS_FLOWID`, traffic/flow enums (`QOS_TRAFFIC_TYPE`, `QOS_SET_FLOW`, `QOS_QUERY_FLOW`), structs (`QOS_FLOW_FUNDAMENTALS`, `QOS_FLOWRATE_OUTGOING`), `QOS*` function prototypes.
- **Dependencies:** Includes `ws2tcpip.h` and `mstcpip.h`.
- **Integration role:** Network traffic shaping/marking contract for apps needing QoS classification and bandwidth control.
- **Risks:** Behavior depends on OS/network stack support; APIs may succeed syntactically but provide limited enforcement in compatibility environments.
- **Study notes:** Check overlap/async patterns (`LPOVERLAPPED`) when debugging blocked or incomplete flow operations.

### `sources/gaming/wine/include/ras.h`
- **Purpose:** Main Remote Access Service (RAS) header: dial-up/VPN connection types, constants, and APIs.
- **Important symbols/configuration:** Large struct surface (`RASENTRY`, `RASCONN`, `RASDIALPARAMS`, `RASCONNSTATUS`, etc.), device type strings (`RASDT_*`), connection states (`RASCONNSTATE`), many `Ras*` APIs.
- **Dependencies:** Includes `lmcons.h`, `inaddr.h`, `in6addr.h`; uses explicit `#pragma pack(push,4)`.
- **Integration role:** Core telephony/PPP/VPN compatibility interface used by installers, VPN clients, and legacy networking tools.
- **Risks:** Struct version/size evolution is high-risk; many APIs require exact `dwSize` and packing. Sensitive fields include credentials and phonebook paths.
- **Study notes:** ANSI/Unicode dual definitions are extensive; mismatches are a frequent bug source in cross-compiled apps.

### `sources/gaming/wine/include/rasdlg.h`
- **Purpose:** Declares RAS dialog-related structure(s), currently `RASENTRYDLGW`.
- **Important symbols/configuration:** `RASENTRYDLGW` fields include owner window, flags, entry name buffer, and error code.
- **Dependencies:** Includes `ras.h` for shared constants/types.
- **Integration role:** UI-side companion for managing/editing RAS entries.
- **Risks:** Limited declarations here suggest partial API coverage; callers may expect additional dialog APIs not present in this snippet.
- **Study notes:** Unicode-only struct in this file; verify whether ANSI variants are intentionally omitted or declared elsewhere.

### `sources/gaming/wine/include/raserror.h`
- **Purpose:** Enumerates RAS error/status codes (`RASBASE`-offset).
- **Important symbols/configuration:** `RASBASE` = 600, many `ERROR_*` defines through `ERROR_DEVICE_COMPLIANCE`; includes `RASBASEEND`.
- **Dependencies:** Numeric constants only; consumed by RAS APIs and `RasGetErrorString`.
- **Integration role:** Shared error namespace for diagnosing RAS operations.
- **Risks:** Value drift from Windows breaks app-side error handling/retry branches and UI messaging.
- **Study notes:** Treat as ABI-stable constants; avoid renumbering/reordering changes.

### `sources/gaming/wine/include/realtimeapiset.h`
- **Purpose:** Declares real-time counter/timing and cycle-time API-set functions.
- **Important symbols/configuration:** Counter conversion (`Convert*Counter*`), frequency query, interrupt time (precise/non-precise), process/thread cycle time.
- **Dependencies:** WinBase declarations/types (`WINBASEAPI`, `HANDLE`, `ULONGLONG`, etc.).
- **Integration role:** Supports high-resolution timing and performance instrumentation compatibility.
- **Risks:** Semantics/precision differences vs Windows can affect profilers, schedulers, and anti-cheat/timing-sensitive software.
- **Study notes:** Distinguish monotonicity and precision guarantees per API when validating behavior.

### `sources/gaming/wine/include/reason.h`
- **Purpose:** Defines `ExitWindowsEx()` shutdown reason flags and major/minor reason codes.
- **Important symbols/configuration:** `SHTDN_REASON_FLAG_*`, `SHTDN_REASON_MAJOR_*`, `SHTDN_REASON_MINOR_*`, masks (`SHTDN_REASON_VALID_BIT_MASK`), composed constants.
- **Dependencies:** Constant header only.
- **Integration role:** Enables compatible shutdown/restart reason reporting and policy logic.
- **Risks:** Incorrect bitmask constants can cause invalid event logging/classification.
- **Study notes:** These are bitfields; callers combine major/minor/flags, so preserving exact bit values is critical.

### `sources/gaming/wine/include/regstr.h`
- **Purpose:** Registry path/value-name constants and config flags used by Win32 setup/device code.
- **Important symbols/configuration:** Uninstall path/value constants (`REGSTR_PATH_UNINSTALL`, display/uninstall string names), `CONFIGFLAG_*` bit flags.
- **Dependencies:** Uses `TEXT()` macro and base Win32 string macros.
- **Integration role:** Shared symbolic names for registry interactions, especially uninstall metadata and config-manager flags.
- **Risks:** String constant mismatches break registry discovery (e.g., uninstall entries not found/shown).
- **Study notes:** Small header but high impact on app compatibility due to hard-coded registry contract expectations.

