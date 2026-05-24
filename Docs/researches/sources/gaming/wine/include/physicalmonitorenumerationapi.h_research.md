# Research: sources/gaming/wine/include/physicalmonitorenumerationapi.h

Source group: `group-019946-192e6da6943e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/oleacc.idl`
- **Purpose:** IDL contract for MSAA (`oleacc`) accessibility COM interfaces, constants, and helper API declarations.
- **Important symbols/config:** `IAccessible` DISPIDs (`-5000..-5018`), nav constants (`NAVDIR_*`), roles (`ROLE_SYSTEM_*`), selection flags (`SELFLAG_*`), states (`STATE_SYSTEM_*`), `IAccPropServices`/`IAccPropServer` identity-property APIs, `CAccPropServices` coclass/CLSID.
- **Dependencies:** Imports `oaidl.idl`; uses COM/OLE types (`IDispatch`, `VARIANT`, `BSTR`, `HWND`, `HMENU`).
- **Integration role:** Core ABI surface for accessibility clients/providers and Win32 bridging helpers (`AccessibleObjectFromWindow`, `WindowFromAccessibleObject`, `GetRoleText*`, etc.).
- **Risks:** Many numeric constants and `VARIANT`-typed params are error-prone; A/W macro aliases and optional args require strict marshaling/compat behavior parity with Windows.
- **Study notes:** Track where Wine implements `IAccessible` and `CAccPropServices`; verify state/role text functions match native edge cases.

### `sources/gaming/wine/include/oleauto.h`
- **Purpose:** Main OLE Automation header: BSTR, VARIANT, SAFEARRAY, conversion/coercion, dispatch/type library APIs.
- **Important symbols/config:** `WINOLEAUTAPI` import macro, `V_*` VARIANT access macros, huge `Var*From*` conversion family, `VariantChangeType*` flags, `DISPATCH_*`, `REGKIND`, `LOAD_TLB_*`.
- **Dependencies:** Includes `oaidl.h`; depends on COM base types (`ITypeInfo`, `IRecordInfo`, `ITypeLib`, `SAFEARRAY`).
- **Integration role:** Foundational ABI for scripting/Automation-heavy components across Wine.
- **Risks:** Macro-heavy field access differs under `NONAMELESSUNION` and `_WIN64`; coercion/date/locale behavior is compatibility-sensitive and widely relied on.
- **Study notes:** Prioritize implementation parity for `VariantChangeTypeEx`, date/time conversion, and SAFEARRAY lifetime semantics.

### `sources/gaming/wine/include/olectl.h`
- **Purpose:** OLE Controls and property/page support declarations (`oleaut32/olectl` boundary).
- **Important symbols/config:** CLSIDs (`StdFont`, `StdPicture`, prop pages), `FONTDESC`, `PICTDESC`, `OLE_TRISTATE`, `OCM_*` reflected messages, `CTL_E_*`/`CONNECT_E_*` HRESULT ranges, standard `DISPID_*` constants.
- **Dependencies:** Includes `ocidl.h`; uses COM, GDI handles, and variant types.
- **Integration role:** Contract for ActiveX control hosts/containers, font/picture COM objects, and property frame UI creation.
- **Risks:** Large constant surface with legacy numeric IDs must remain exact; reflected message IDs and error codes are often hardcoded by apps.
- **Study notes:** Map which APIs are stubs vs fully implemented (`OleLoadPicture*`, `OleCreateFontIndirect`, property frame APIs).

### `sources/gaming/wine/include/oledb.idl`
- **Purpose:** Aggregator IDL for OLE DB type aliases and interface fragments across many included `.idl` files.
- **Important symbols/config:** Pointer-sized DB typedefs (`DBBYTEOFFSET`, `DBROWCOUNT`, etc.), platform packing pragma (`8` on Win64, `2` otherwise), includes large interface set (`dbs.idl`, `row.idl`, `transact.idl`, etc.).
- **Dependencies:** Imports `wtypes.idl`, `oaidl.idl`, `ocidl.idl`, `propidl.idl`, `urlmon.idl`.
- **Integration role:** Central composition point for OLE DB ABI generation in Wine headers/typelibs.
- **Risks:** Packing/alignment mismatch would break ABI; wide include graph means small type changes can cascade.
- **Study notes:** Treat as umbrella; analyze per-sub-IDL for behavior.

### `sources/gaming/wine/include/oledberr.h`
- **Purpose:** OLE DB status/error code constants.
- **Important symbols/config:** `DB_E_*`, `DB_SEC_E_*`, `DB_S_*` HRESULT values.
- **Dependencies:** None beyond HRESULT semantics.
- **Integration role:** Shared error vocabulary for OLE DB providers/consumers.
- **Risks:** Numeric fidelity is critical; apps compare exact HRESULTs.
- **Study notes:** Cross-check completeness against modern SDK if extending OLE DB coverage.

### `sources/gaming/wine/include/oledlg.h`
- **Purpose:** OLE UI dialog API/contracts (insert object, convert, links, paste special, busy, object properties, change source).
- **Important symbols/config:** Large A/W struct families (`OLEUIINSERTOBJECT*`, `OLEUIPASTESPECIAL*`, etc.), dialog flags (`IOF_*`, `CF_*`, `PSF_*`, `ELF_*`, `OPF_*`), callback type `LPFNOLEUIHOOK`, COM helper interfaces (`IOleUILinkContainer*`, `IOleUILinkInfo*`, `IOleUIObjInfo*`).
- **Dependencies:** Includes `windows.h`, `commdlg.h`, `ole2.h`, property sheet headers; COM interfaces and storage types.
- **Integration role:** Host-side UI interoperability layer for OLE embedding/linking workflows.
- **Risks:** Very stateful structs with caller-managed buffers and A/W duality; ABI/layout and lifetime bugs are common.
- **Study notes:** Verify struct `cbStruct` checks and error code paths in implementations first.

### `sources/gaming/wine/include/oleidl.idl`
- **Purpose:** Core OLE COM interface definitions for embedding, in-place activation, linking, drag/drop, viewing, cache, verbs.
- **Important symbols/config:** Interfaces `IOleObject`, `IOleClientSite`, `IOleInPlace*`, `IViewObject*`, `IOleLink`, `IDropTarget/Source`; enums (`OLEMISC`, `OLECLOSE`, `OLEUPDATE`, etc.); local/remote dual method patterns (`[local]` + `[call_as]`).
- **Dependencies:** Imports `objidl.idl`; relies on Win32 handles (`HWND`, `HMENU`, `HDC`) and COM base interfaces.
- **Integration role:** Central OLE ABI used by document embedding/ActiveX/container frameworks.
- **Risks:** Marshaling boundaries and local-vs-remote call_as signatures are easy to get wrong; many methods depend on subtle host/object protocol sequencing.
- **Study notes:** Focus on call ordering contracts (`SetClientSite`/`DoVerb`/`InPlaceActivate`) and advisory/cache behavior.

### `sources/gaming/wine/include/opcbase.idl`
- **Purpose:** Base Open Packaging Conventions enums and OPC-specific HRESULT constants.
- **Important symbols/config:** `OPC_STREAM_IO_MODE`, compression/target-mode enums, `OPC_E_*` macros via `FACILITY_OPC`.
- **Dependencies:** None explicit in this file (used by other OPC IDLs).
- **Integration role:** Shared foundational constants for OPC object model.
- **Risks:** Error code mapping must match expected facility values.
- **Study notes:** Use alongside `opcobjectmodel.idl` and `opcparturi.idl` for full API context.

### `sources/gaming/wine/include/opcobjectmodel.idl`
- **Purpose:** OPC COM object model interfaces for package parts and relationships.
- **Important symbols/config:** `IOpcPackage`, `IOpcPartSet`, `IOpcPart`, `IOpcRelationshipSet`, enumerators; flags `OPC_READ_FLAGS`, `OPC_WRITE_FLAGS`.
- **Dependencies:** Uses `IUnknown`, `IStream`, `IUri`, and OPC enums/types from `opcbase`/`opcparturi`.
- **Integration role:** API surface for Office/OpenXML-like ZIP package manipulation.
- **Risks:** Enumerator invalidation and relationship URI rules are correctness-sensitive; stream ownership semantics matter.
- **Study notes:** Check native-compatible behavior for `CreatePart`, relationship type filtering, and content stream access patterns.

### `sources/gaming/wine/include/opcparturi.idl`
- **Purpose:** OPC URI abstraction over `IUri`, especially part URI and relationship URI transforms.
- **Important symbols/config:** `IOpcUri` (`GetRelationshipsPartUri`, `GetRelativeUri`, `CombinePartUri`) and `IOpcPartUri` (`ComparePartUri`, `IsRelationshipsPartUri`).
- **Dependencies:** Imports `unknwn.idl`, `ocidl.idl`; extends `IUri`.
- **Integration role:** Canonical URI logic hub used by OPC package/relationship APIs.
- **Risks:** URI normalization and relative/absolute conversion rules are strict in OPC conformance.
- **Study notes:** Validate edge cases for relationship part naming and case-sensitivity.

### `sources/gaming/wine/include/opnrst.idl`
- **Purpose:** OLE DB `IOpenRowset` interface contract.
- **Important symbols/config:** `OpenRowset` local and `RemoteOpenRowset` marshaled variant with `DBPROPSET`/`DBPROPSTATUS` and remote `IErrorInfo`.
- **Dependencies:** OLE DB types (`DBID`, `DBPROPSET`) from included OLE DB IDLs.
- **Integration role:** Entry point for opening table/index rowsets from sessions/providers.
- **Risks:** Remote signature adds property-status/error arrays; mismatch can break distributed COM scenarios.
- **Study notes:** Compare property negotiation behavior against provider implementations.

### `sources/gaming/wine/include/optary.idl`
- **Purpose:** Option-array COM interfaces used by HTML load option plumbing.
- **Important symbols/config:** `IOptionArray` (`QueryOption`, `SetOption`), `IHtmlLoadOptions` enum (`HTMLLOADOPTION_*`), `CLSID_HTMLLoadOptions`.
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`.
- **Integration role:** Small COM utility interface likely consumed by MSHTML-related components.
- **Risks:** Buffer size in/out contract (`pcbBuf`) easy to misuse.
- **Study notes:** Locate consumers for each `HTMLLOADOPTION` key to infer expected payload types.

### `sources/gaming/wine/include/patchapi.h`
- **Purpose:** Binary patch apply/signature API declarations.
- **Important symbols/config:** `PATCH_OPTION_*`, `APPLY_OPTION_*`, patch error codes, structs (`PATCH_OPTION_DATA`, range/interleave maps), callback typedefs, A/W and handle/buffer API variants.
- **Dependencies:** Win32 types/handles/file times.
- **Integration role:** Supports patching workflows and signature normalization in compatibility layers/installers.
- **Risks:** Complex options and pointer-rich structs; incorrect flags can silently alter behavior or fail with opaque errors.
- **Study notes:** Audit memory ownership for buffer-returning APIs and progress callback threading assumptions.

### `sources/gaming/wine/include/pathcch.h`
- **Purpose:** Safer path manipulation API declarations (`PathCch*` / alloc variants).
- **Important symbols/config:** `PATHCCH_OPTIONS` flags, `PATHCCH_MAX_CCH`, APIs for canonicalize/combine/append/extension/root/prefix operations.
- **Dependencies:** Requires base Win32 string/HRESULT definitions.
- **Integration role:** Modern replacement surface for legacy `Path*` APIs used by newer apps.
- **Risks:** Long-path/extended-prefix flags interaction can be subtle; buffer size contracts must be exact.
- **Study notes:** Verify behavior differences vs `shlwapi` path APIs, especially normalization and UNC handling.

### `sources/gaming/wine/include/pdh.h`
- **Purpose:** PDH (Performance Data Helper) API declarations, core structs, and counter/query types.
- **Important symbols/config:** Handles (`PDH_HQUERY`, `PDH_HCOUNTER`), format flags (`PDH_FMT_*`), data source flags, path/counter info structs (A/W), API set (`PdhOpenQuery`, `PdhAddCounter`, `PdhCollectQueryData`, etc.).
- **Dependencies:** Includes `windows.h`, `winperf.h`; paired with `pdhmsg.h` status codes.
- **Integration role:** Perf counter query surface for monitoring tooling.
- **Risks:** Buffer-sizing two-call patterns (`PDH_MORE_DATA`) and A/W path parsing can cause frequent caller errors.
- **Study notes:** Inspect implementation coverage of English counter APIs and log/WBEM data source modes.

### `sources/gaming/wine/include/pdhmsg.h`
- **Purpose:** PDH status/error code constants.
- **Important symbols/config:** Success/warning/error ranges (`PDH_CSTATUS_*`, `PDH_*` log/WMI/SQL/PLA errors).
- **Dependencies:** None beyond PDH consumers.
- **Integration role:** Shared code mapping for PDH API results.
- **Risks:** Exact numeric values required for app compatibility and diagnostics.
- **Study notes:** Use with `pdh.h` to interpret returned `PDH_STATUS`.

### `sources/gaming/wine/include/peninputpanel.idl`
- **Purpose:** COM interfaces for Text Input Panel (pen/touch handwriting keyboard integration).
- **Important symbols/config:** Enums (`InteractionMode`, `InPlaceState`, `PanelInputArea`, `CorrectionMode`), `ITextInputPanelEventSink` callbacks, `ITextInputPanel` properties/methods, `TextInputPanel` coclass.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`, `msinkaut.idl`; uses `SAFEARRAY(VARIANT)`, `HWND`, `RECT`.
- **Integration role:** Tablet/ink input UI contract used by apps expecting TIP behavior.
- **Risks:** Event sequencing and COM advise/unadvise semantics are sensitive; several parameter names appear typo-prone (ABI unaffected but indicates freshness).
- **Study notes:** Newer header (2025); likely partial implementation area worth compatibility testing.

### `sources/gaming/wine/include/perflib.h`
- **Purpose:** Perflib provider/query API declarations for custom performance counter sets.
- **Important symbols/config:** Provider callbacks (`PERFLIBREQUEST`), counter set structs (`PERF_COUNTERSET_INFO`, `PERF_COUNTER_INFO`), instance/query APIs (`PerfStartProviderEx`, `PerfSetCounterSetInfo`, `PerfQueryCounterData`).
- **Dependencies:** Win32 base types, GUID/system time.
- **Integration role:** Backend side of perf counter publishing and querying distinct from PDH high-level consumption.
- **Risks:** Structure layout and offset fields are ABI-critical; instance/counter IDs and wildcard handling can be fragile.
- **Study notes:** Cross-reference with PDH consumption paths to understand end-to-end metric flow.

### `sources/gaming/wine/include/perhist.idl`
- **Purpose:** `IPersistHistory` interface for history-aware persistence (typically navigation state).
- **Important symbols/config:** Methods `LoadHistory`, `SaveHistory`, position cookie getters/setters.
- **Dependencies:** Imports `objidl.idl`, `oleidl.idl`; extends `IPersist`.
- **Integration role:** COM contract used by browser/document components needing history persistence hooks.
- **Risks:** Stream and bind-context semantics may be under-tested in non-IE hosts.
- **Study notes:** Identify consumers (likely HTML/document components) before deeper behavior analysis.

### `sources/gaming/wine/include/physicalmonitorenumerationapi.h`
- **Purpose:** Defines physical monitor descriptor struct/constants.
- **Important symbols/config:** `PHYSICAL_MONITOR_DESCRIPTION_SIZE`, `PHYSICAL_MONITOR` (`HANDLE` + description buffer).
- **Dependencies:** Includes `d3d9.h` (for shared base types in this tree).
- **Integration role:** Shared type definition for monitor configuration APIs.
- **Risks:** Header only declares type, not functions; integration depends on other monitor-control headers.
- **Study notes:** Locate corresponding APIs (e.g., high-level monitor config headers) for usage context.

### `sources/gaming/wine/include/pktdef.h`
- **Purpose:** Preprocessor-driven generator for Wintab packet structs based on caller-defined masks.
- **Important symbols/config:** `PACKETDATA`, `PACKETMODE`, optional `PACKETNAME` and extension flags (`PACKETFKEYS`, `PACKETTILT`), macro machinery generating `<NAME>PACKET` typedef.
- **Dependencies:** Requires prior `wintab.h` include and `PK_*`/`PKEXT_*` bits.
- **Integration role:** Legacy tablet input compatibility helper for apps using varying packet layouts.
- **Risks:** Include-order/macro-state sensitive; easy to generate wrong struct layout if masks don’t match context setup.
- **Study notes:** Treat as template header; verify effective typedef via preprocessed output when debugging.

### `sources/gaming/wine/include/poppack.h`
- **Purpose:** Restores previous structure packing (`#pragma pack(pop)`), with MSVC warning suppression.
- **Important symbols/config:** `#pragma pack(pop)`.
- **Dependencies:** Must pair with prior push-pack headers.
- **Integration role:** ABI hygiene utility in header include chains.
- **Risks:** Unbalanced pack push/pop across includes can silently corrupt struct layouts.
- **Study notes:** Track pairing with `pshpack*.h`/manual pack usage in adjacent headers.

### `sources/gaming/wine/include/powersetting.h`
- **Purpose:** Effective power mode notification API declarations.
- **Important symbols/config:** `EFFECTIVE_POWER_MODE` enum, callback typedef, `PowerRegisterForEffectivePowerModeNotifications`.
- **Dependencies:** Basic Win32/HRESULT types.
- **Integration role:** Newer power-mode awareness surface for apps adapting behavior to battery/performance mode.
- **Risks:** Only registration function declared here; missing unregister counterpart in this snippet may require other headers.
- **Study notes:** Recent addition (2025) suggests evolving implementation coverage.

### `sources/gaming/wine/include/powrprof.h`
- **Purpose:** Power profile policy structs and power-management APIs.
- **Important symbols/config:** Global/user/machine policy structs, `POWER_DATA_ACCESSOR` enum, APIs for scheme CRUD (`ReadPwrScheme`, `SetActivePwrScheme`), notifications, `CallNtPowerInformation`.
- **Dependencies:** Uses many power-related base types from other Windows headers (`POWER_ACTION_POLICY`, `SYSTEM_POWER_STATE`, etc.).
- **Integration role:** Classic power policy and scheme management contract used by system utilities/control panels/apps.
- **Risks:** Mixed legacy BOOL-return APIs and newer DWORD status APIs; structure revisions and field packing must match Windows.
- **Study notes:** Validate coverage of notification APIs and newer overlay/accessor values.

### `sources/gaming/wine/include/prntvpt.h`
- **Purpose:** Print Ticket provider API declarations.
- **Important symbols/config:** `HPTPROVIDER`, status constants (`S_PT_NO_CONFLICT`, `E_PRINTTICKET_FORMAT`), scope/devmode enums, conversion/merge capability functions (`PTConvert*`, `PTMergeAndValidatePrintTicket`).
- **Dependencies:** COM `IStream`, `BSTR`, `DEVMODEW`.
- **Integration role:** Bridge between DEVMODE and XML PrintTicket/PrintCapabilities in printing stack.
- **Risks:** Memory ownership (`PTReleaseMemory`) and version negotiation (`PTOpenProviderEx`) are critical for stability.
- **Study notes:** Check how Wine maps printer driver capabilities into these APIs.

### `sources/gaming/wine/include/processthreadsapi.h`
- **Purpose:** Process/thread API extensions not in older base headers.
- **Important symbols/config:** `THREAD_INFORMATION_CLASS`, `THREAD_POWER_THROTTLING_STATE`, `MACHINE_ATTRIBUTES`, `QUEUE_USER_APC_FLAGS`, APIs like `SetThreadInformation`, `SetThreadDescription`, `GetMachineTypeAttributes`.
- **Dependencies:** Includes `apisetcconv.h`, `minwindef.h`, `minwinbase.h`.
- **Integration role:** Modern thread metadata/power/APC contract surface.
- **Risks:** Feature availability varies by OS version; callers may require graceful `E_NOTIMPL` behavior.
- **Study notes:** Verify which classes are implemented vs accepted-but-ignored.

### `sources/gaming/wine/include/profinfo.h`
- **Purpose:** User profile info structure definitions (`PROFILEINFOA/W`).
- **Important symbols/config:** Struct fields for profile paths/server/policy and returned `hProfile`; `DECL_WINELIB_TYPE_AW` aliases.
- **Dependencies:** Needs basic Win32 types/macros.
- **Integration role:** Data contract for profile load/unload APIs (declared elsewhere).
- **Risks:** No function declarations here; correctness depends on matching expectations in userenv APIs.
- **Study notes:** Pair with `userenv` headers/implementation for lifecycle semantics.

### `sources/gaming/wine/include/proofofpossessioncookieinfo.idl`
- **Purpose:** COM API for retrieving proof-of-possession cookie metadata for a URI.
- **Important symbols/config:** `ProofOfPossessionCookieInfo` struct, `IProofOfPossessionCookieInfoManager::GetCookieInfoForUri`, coclass/library IDs, inline helper `FreeProofOfPossessionCookieInfoArray`.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`; uses `CoTaskMemFree` ownership model.
- **Integration role:** Security/auth-related cookie metadata accessor (web auth token flows).
- **Risks:** Caller must free nested allocations correctly; array lifetime contract is explicit and easy to misuse.
- **Study notes:** Validate allocator symmetry with implementation and whether per-field can be null.

### `sources/gaming/wine/include/propidl.idl`
- **Purpose:** Property storage COM interfaces and `PROPVARIANT`/property set type system.
- **Important symbols/config:** `IPropertyStorage`, `IPropertySetStorage`, enum interfaces, massive `PROPVARIANT` discriminated union, `PROPSPEC`, `STATPROPSTG`, `STATPROPSETSTG`, property ID constants (`PID_*`), helper APIs (`PropVariantClear`, `StgCreatePropStg`, etc.).
- **Dependencies:** Imports `objidl.idl`, `oaidl.idl`; deeply tied to COM storage and variant infrastructure.
- **Integration role:** Core metadata/property-set ABI used across shell, structured storage, documents, and OLE DB/property systems.
- **Risks:** One of the most ABI-sensitive headers: union discriminants, vector/byref cases, and memory-management rules must exactly match native behavior.
- **Study notes:** Prioritize validation of `PROPVARIANT` marshaling/cleanup and property set naming/format ID conversions.

