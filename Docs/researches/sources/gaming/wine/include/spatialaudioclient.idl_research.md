# Research: sources/gaming/wine/include/spatialaudioclient.idl

Source group: `group-019951-c37eb1867c9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/shobjidl.idl`
- **Purpose:** Main Wine IDL surface for Windows Shell COM contracts (namespace browsing, shell items, dialogs, taskbar, known folders, file ops, context menus, drag-drop, preview handlers, etc.).
- **Important symbols/configuration:** Core interfaces include `IShellFolder*`, `IShellItem*`, `IShellView*`, `IExplorerBrowser*`, `IFileDialog*`, `IKnownFolder*`, `IFileOperation*`, `ITaskbarList*`; heavy use of `[local]`/`[call_as]`, `pointer_default(unique)`, many `cpp_quote` flag definitions (`SFGAO_*`, `SHCONTF_*`, `FOS_*`, etc.), and ANSI/Wide dual interfaces (`IShellLinkA/W`, `IExtractIconA/W`).
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`, `oaidl.idl`, `shtypes.idl`, `propsys.idl`, `objectarray.idl`, and `shobjidl_core.idl` plus others; relies on shell and COM base types (`PIDL`, `PROPVARIANT`, `PROPERTYKEY`, `IDataObject`, `IBindCtx`).
- **Integration role:** Canonical ABI contract used by Wine components emulating `shell32`/Explorer COM behavior and by apps expecting Windows Shell interfaces/CLSIDs.
- **Risks:** Very high ABI sensitivity (UUIDs, vtable order, struct packing); `cpp_quote` macro indirection can diverge across compilers; several `FIXME` imports suggest partial parity; mixed legacy/new shell APIs raise compatibility edge cases.
- **Study notes:** Best read by interface families: navigation (`IShellFolder`), item/property (`IShellItem2`), UI hosts (`IShellView`/`IShellBrowser`), dialogs (`IFileDialog*`), operations (`IFileOperation*`), system integration (`ITaskbarList*`, known folders).

### `sources/gaming/wine/include/shobjidl_core.idl`
- **Purpose:** Core shell extensions split from `shobjidl.idl`; currently contains extended file-operation flags and `IDataTransferManagerInterop`.
- **Important symbols/configuration:** `FOFX_*` flags (advanced copy/move/delete behavior), `IDataTransferManagerInterop`, and `ShellCoreObjects` library with coclasses (`ShellDesktop`, `ShellFSFolder`, `ShellItem`, etc.).
- **Dependencies:** Imports `objidl.idl`; references interfaces like `IShellFolder2`/`IShellItem2` defined in broader shell IDLs.
- **Integration role:** Adds newer shell core metadata/types without bloating older IDL definitions; consumed by shell-related components and app-facing headers.
- **Risks:** Flag semantics must match Windows exactly; coclass/interface mismatches can break COM activation.
- **Study notes:** Track this as “delta layer” over classic shell IDL; useful for modern shell/file-op behavior.

### `sources/gaming/wine/include/shtypes.idl`
- **Purpose:** Fundamental shell type definitions shared by shell COM APIs.
- **Important symbols/configuration:** PIDL model (`SHITEMID`, `ITEMIDLIST`, `PCIDLIST_ABSOLUTE`, etc.), `STRRET`, `SHELLDETAILS`, `COMDLG_FILTERSPEC`, `SHCOLSTATE*`, known-folder/folder-type IDs, `PERCEIVED` enum, `DEVICE_SCALE_FACTOR`, and fallback `LOGFONTA/W`.
- **Dependencies:** Imports `wtypes.idl`; uses Windows scalar/GUID types and packing pragmas.
- **Integration role:** Base ABI for path/item identity and metadata flow across shell interfaces.
- **Risks:** `#pragma pack(push,1/8)` and union layout are critical; wrong packing breaks interop and marshalling; PIDL pointer typedef aliases are easy to misuse.
- **Study notes:** Understand PIDL and `STRRET` first; most shell APIs in `shobjidl.idl` depend on these exact forms.

### `sources/gaming/wine/include/sipbase.h`
- **Purpose:** Thin include wrapper for Software Publisher SIP definitions.
- **Important symbols/configuration:** Only include guard and `#include <mssip.h>`.
- **Dependencies:** `mssip.h`.
- **Integration role:** Compatibility header so code including `sipbase.h` gets SIP APIs/types.
- **Risks:** Minimal; mainly include-order/availability issues.
- **Study notes:** No local logic; behavior entirely delegated to `mssip.h`.

### `sources/gaming/wine/include/slerror.h`
- **Purpose:** Defines selected Software Licensing HRESULT error codes.
- **Important symbols/configuration:** `SL_E_RIGHT_NOT_CONSUMED`, `SL_E_VALUE_NOT_FOUND`, `SL_E_RIGHT_NOT_GRANTED`, `SL_E_DATATYPE_MISMATCHED`.
- **Dependencies:** None besides standard integer constants.
- **Integration role:** Shared symbolic errors for licensing-related APIs.
- **Risks:** If constants differ from Windows, callers may mis-handle licensing failures.
- **Study notes:** Small static mapping file; verify values against upstream SDK when touching licensing stack.

### `sources/gaming/wine/include/slpublic.h`
- **Purpose:** Public Software Licensing Client API surface.
- **Important symbols/configuration:** `SLCAPI` import/export macro, `SLID`, `HSLC`, enums `SLDATATYPE`/`SLLICENSINGSTATUS`, struct `SL_LICENSING_STATUS`, APIs `SLOpen`, `SLGetWindowsInformation*`, `SLGetLicensingStatusInformation`.
- **Dependencies:** Windows registry constants/types (`REG_*`, `HRESULT`, `GUID`, `LPBYTE`, etc.).
- **Integration role:** Exposes licensing queries used by apps/installers checking activation/licensing state.
- **Risks:** Memory ownership (`SL_LICENSING_STATUS**`, returned buffers) and datatype mapping can be error-prone; import/export macro must match build context.
- **Study notes:** Focus on call contracts and returned buffer lifetimes for info-query APIs.

### `sources/gaming/wine/include/snmp.h`
- **Purpose:** SNMP extension and utility API definitions (types, BER/SNMP constants, function prototypes).
- **Important symbols/configuration:** ASN.1/SNMP types (`AsnAny`, `AsnObjectIdentifier`, `SnmpVarBindList`), protocol tags (`SNMP_PDU_*`, `ASN_*`), error/status constants, extension entrypoints (`SnmpExtension*`), utility copy/free/compare/memory APIs (`SnmpUtil*`).
- **Dependencies:** `windows.h`; Windows calling conventions and Wine alloc annotations.
- **Integration role:** Contract for SNMP extension DLLs and consumers expecting Windows SNMP utility behavior.
- **Risks:** Ownership/deallocation rules are central (`dynamic` octet strings, util free functions); structure packing (`#pragma pack(push,4)`) must stay stable; protocol constants must match wire expectations.
- **Study notes:** Learn by layers: encoding constants, varbind/object model, extension callbacks, then `SnmpUtil*` memory semantics.

### `sources/gaming/wine/include/socketapi.h`
- **Purpose:** Declares socket/media streaming mode control API.
- **Important symbols/configuration:** `HRESULT WINAPI SetSocketMediaStreamingMode(BOOL value);`.
- **Dependencies:** Implicitly requires Windows base types (`HRESULT`, `BOOL`).
- **Integration role:** Narrow compatibility shim for apps toggling Windows socket media streaming behavior.
- **Risks:** Header is minimal; missing prerequisite includes in some translation units may cause type-resolution issues.
- **Study notes:** Single-function surface; implementation behavior is the real compatibility point.

### `sources/gaming/wine/include/softpub.h`
- **Purpose:** Software Publisher Trust Provider constants, function-name strings, GUID actions, and policy data structs for WinTrust.
- **Important symbols/configuration:** `WINTRUST_ACTION_*` GUID macros, provider function-name macros (`SP_*`, `HTTPS_*`, `DRIVER_*`, `OFFICE_*`), policy structs (`WTD_GENERIC_CHAIN_POLICY_*`, `DRIVER_VER_INFO`).
- **Dependencies:** `wintrust.h`, certificate/message types (`PCCERT_CHAIN_CONTEXT`, `PCMSG_SIGNER_INFO`, `PCRYPT_PROVIDER_DATA`).
- **Integration role:** Bridges Authenticode/trust policy engines and provider dispatch in signature verification flows.
- **Risks:** GUID/string mismatches break policy provider lookup; conditional wchar string definitions differ by compiler path.
- **Study notes:** Treat as lookup contract metadata for WinTrust provider pipeline, not executable policy logic.

### `sources/gaming/wine/include/spatialaudioclient.idl`
- **Purpose:** COM IDL for Windows spatial audio rendering client/stream/object interfaces.
- **Important symbols/configuration:** `AudioObjectType` bitmask enum, `SPTLAUDCLNT_E_*` error codes, activation params `SpatialAudioObjectRenderStreamActivationParams`, interfaces `ISpatialAudioClient`, `ISpatialAudioObject*`, `ISpatialAudioObjectRenderStream*`, and notifier callback.
- **Dependencies:** Imports `unknwn.idl`, `audioclient.idl`, `propsys.idl`; uses `WAVEFORMATEX`, `PROPVARIANT`, `AUDIO_STREAM_CATEGORY`.
- **Integration role:** Enables app-level spatial audio object rendering against Wine’s audio backend compatibility layer.
- **Risks:** Timing/order-sensitive stream lifecycle (`Start/Stop/BeginUpdating/EndUpdating`) and object-count constraints; COM local interface semantics must match Windows behavior.
- **Study notes:** Read flow as: query capabilities -> activate stream -> per-frame update window -> activate/update objects -> end frame.

### `sources/gaming/wine/include/specstrings.h`
- **Purpose:** Compatibility shim for SAL/specstring annotations, mostly expanding annotations to no-ops for non-MSVC/static-analysis builds.
- **Important symbols/configuration:** Massive set of `SAL__*` and related macro stubs, `__nothrow`, fallthrough/analysis helpers, secure CRT compatibility defines, includes `sal.h`, `specstrings_strict.h`, and `driverspecs.h`.
- **Dependencies:** `sal.h`, `specstrings_strict.h`, `driverspecs.h`; compiler feature macros (`_MSC_VER`, `RC_INVOKED`, C++).
- **Integration role:** Lets Windows headers compile cross-toolchain without requiring full SAL semantics.
- **Risks:** Macro namespace pollution and subtle compile-behavior differences; “annotation becomes empty” may hide intent from analyzers.
- **Study notes:** This is infrastructure glue; avoid semantic edits unless you are fixing portability/compatibility regressions.

### `sources/gaming/wine/include/specstrings_strict.h`
- **Purpose:** Optional strict SAL compatibility layer for non-MIDL builds.
- **Important symbols/configuration:** Default `__SPECSTRINGS_STRICT_LEVEL 1`; when active defines stubs like `__field_bcount`, `__success`, `__range`, and some `_MSC_VER` aliases.
- **Dependencies:** Build macros (`__midl`, `__WIDL__`, `_MSC_VER`).
- **Integration role:** Complements `specstrings.h` so annotation-heavy headers still preprocess cleanly.
- **Risks:** Strict-level gating can change macro visibility and break builds that rely on specific annotation tokens.
- **Study notes:** Check preprocessor paths when diagnosing SAL-related compile failures.

### `sources/gaming/wine/include/sperror.h`
- **Purpose:** SAPI status/error HRESULT constant definitions.
- **Important symbols/configuration:** Success/info codes (`SP_*`, `S_*`) and large `SPERR_*` error range for recognizer, grammar, audio, lexicon, XML, remote engine issues.
- **Dependencies:** `winerror.h` for HRESULT ecosystem.
- **Integration role:** Shared symbolic error vocabulary across speech API components and clients.
- **Risks:** Numeric mismatch with Windows causes incorrect error handling/feature fallback in apps.
- **Study notes:** Useful as a diagnostics map; group codes by subsystem when triaging failures.

### `sources/gaming/wine/include/sql.h`
- **Purpose:** Core ODBC C API header: return codes, attributes, SQL/CLI constants, and function prototypes.
- **Important symbols/configuration:** ODBC version gate `ODBCVER` (default `0x0380`), handle/diagnostic/type constants, API ordinal IDs (`SQL_API_*`), info types (`SQL_*`), and full prototype set (`SQLAllocHandle`, `SQLExecDirect`, `SQLGetDiagRec`, etc.) with version-conditional sections.
- **Dependencies:** `sqltypes.h`; Windows ABI macro usage (`WINAPI`, `__MSABI_LONG`).
- **Integration role:** Primary compile-time contract for ODBC consumers/drivers in Wine.
- **Risks:** Heavy conditional compilation by `ODBCVER` can create ABI/feature mismatches; constants/prototype signatures must exactly match ODBC spec expectations.
- **Study notes:** Track by ODBC generation (2.x vs 3.x+) and by API area (handles, execution, descriptors, diagnostics).

