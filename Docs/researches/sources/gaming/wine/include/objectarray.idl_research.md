# Research: sources/gaming/wine/include/objectarray.idl

Source group: `group-019945-2f017605cea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/include/ntuser.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ntuser.h)
- Purpose: Internal `NtUser*` contract header for Wine’s USER subsystem, including syscall prototypes, callback payloads, and Wine-specific USER/GDI/IME/DPI extensions.
- Important symbols/configuration: `W32KAPI` import/export macro, `ALL_USER32_CALLBACKS`/`NtUserCallCount`, DPI context bitfield macros (`MAKE_NTUSER_DPI_CONTEXT` etc.), many `NtUserCall*` opcode enums, `wine_internal_message` values, and hundreds of `NtUser*` declarations.
- Dependencies: `winuser.h`, `wingdi.h`, `imm*.h`, `shellapi.h`, `winternl.h`; relies on TEB layout (`Win32ClientInfo`) and handle conversion macros.
- Integration role: Shared ABI surface between user32/client code and Wine server/win32u-like internals; inline wrappers normalize many low-level call patterns.
- Risks: Explicit “not compatible with Windows” regions, fixed opcode tables, and struct layout assumptions make ABI drift high-risk; 32/64-bit and TEB access paths are fragile.
- Study notes: Track callers of `NtUserMessageCall`, callback dispatch (`KeUserModeCallback`), DPI context propagation, and Wine-only message ranges (`WM_WINE_*`) for behavior differences.

### [sources/gaming/wine/include/ntverp.h.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ntverp.h.in)
- Purpose: Template-style version resource defaults for Wine binaries.
- Important symbols/configuration: `VER_PRODUCTVERSION` defaults to `10,0,19045,5796` (Win10 22H2), company string defaults to `"Microsoft Corporation"` (comment notes GameGuard dependency), macroized version string generation.
- Dependencies: Windows version-resource constants (`VS_FFI_*`, `VOS_*`, `VFT_*`) from included resource headers at compile time.
- Integration role: Central fallback metadata used in RC/version resources when product-specific overrides are absent.
- Risks: Hardcoded product/company identity may affect app compatibility heuristics and can become stale versus newer Windows builds.
- Study notes: Audit where this `.in` is configured/substituted and which modules override `VER_*` macros.

### [sources/gaming/wine/include/oaidl.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/oaidl.idl)
- Purpose: OLE Automation type system and interfaces (`VARIANT`, `SAFEARRAY`, `IDispatch`, type library/type info APIs, error/property bag interfaces).
- Important symbols/configuration: wire-marshaled forms (`wireVARIANT`, `wireSAFEARRAY`), `FADF_*`, `TYPEKIND`, `FUNCDESC`, `VARDESC`, `TYPEATTR`, and dual local/remote methods using `[local]` + `[call_as]`.
- Dependencies: imports `objidl.idl`; forward references to `IUnknown`/`IDispatch`/`ITypeInfo`/`ITypeLib`; heavy RPC/NDR attributes.
- Integration role: Core COM Automation ABI used by scripting, ActiveX, typelib reflection, and marshaling across process boundaries.
- Risks: Variant/safearray marshalling correctness is critical; union/tag mismatches or size/layout errors cause cross-process corruption and hard-to-debug COM failures.
- Study notes: Focus first on `IDispatch::Invoke`/`RemoteInvoke`, `ITypeInfo` release patterns, and wire-format branches for byref/array/record variants.

### [sources/gaming/wine/include/objbase.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objbase.h)
- Purpose: Primary C/C++ COM base header exposing interface declaration macros and broad `Co*` / storage / moniker / GUID APIs.
- Important symbols/configuration: `DECLARE_INTERFACE*`, `STDMETHOD*` macro families (C vs C++ mode), `COINIT`, `REGCLS`, storage mode flags (`STGM_*`), and many COM entry points (`CoCreateInstance`, marshaling/security helpers, etc.).
- Dependencies: `rpc.h`, `rpcndr.h`, plus `combaseapi.h`, `wtypes.h`, `unknwn.h`, `objidl.h`, `propidl.h`; conditionally includes `urlmon.h`.
- Integration role: Foundational include that normalizes COM declarations across language modes and exposes runtime APIs consumed nearly everywhere in COM/OLE code.
- Risks: Macro-mode differences (`CINTERFACE`, `CONST_VTABLE`, C++ noexcept behavior) can silently alter ABI or call style if build flags differ.
- Study notes: Verify build defines (`__WINESRC__`, `CINTERFACE`, `NONAMELESSSTRUCT`) when debugging mismatched interface signatures.

### [sources/gaming/wine/include/objectarray.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objectarray.idl)
- Purpose: Defines lightweight Shell-style collection interfaces for COM objects.
- Important symbols/configuration: `IObjectArray::GetCount/GetAt` and mutable `IObjectCollection` methods (`AddObject`, `AddFromArray`, `RemoveObjectAt`, `Clear`).
- Dependencies: imports `oaidl.idl` and `ocidl.idl`; inherits from `IUnknown`.
- Integration role: Common interoperability contract for passing object lists between shell/UI components.
- Risks: Index/RIID misuse and ownership expectations (`IUnknown` refs) are common failure points.
- Study notes: Check implementations for reference counting semantics and bounds handling in `GetAt`/`RemoveObjectAt`.

### [sources/gaming/wine/include/objidl.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objidl.idl)
- Purpose: Large COM object/storage/moniker/data-transfer interface definitions beyond core unknown.
- Important symbols/configuration: `IBindCtx`, `IMoniker`, `IRunningObjectTable`, `IStorage`, `IDataObject`, `IAdviseSink`, `IMessageFilter`, plus many enum/struct wire contracts and `[call_as]` remote forms.
- Dependencies: imports `unknwn.idl`, includes `objidlbase.idl`; references many types from OLE/COM and GDI handles.
- Integration role: Main IDL contract for ROT, monikers, structured storage, clipboard/data transfer, and remoting callbacks.
- Risks: Complex mixed local/remote methods and custom marshaled storage/media types (`STGMEDIUM`, `SNB`) are high-risk for interoperability bugs.
- Study notes: Prioritize moniker binding flow, `IDataObject` transfer paths, and storage RPC methods where wire/local variants diverge.

### [sources/gaming/wine/include/objidlbase.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objidlbase.idl)
- Purpose: Base COM IDL layer defining marshaling, RPC channel/proxy/stub, synchronization, security, async call, and apartment/global options interfaces.
- Important symbols/configuration: `IMarshal`, `IRpcChannelBuffer*`, `IRpcProxyBuffer`, `IRpcStubBuffer`, `IPSFactoryBuffer`, `IClientSecurity/IServerSecurity`, `ISynchronize*`, `IComThreadingInfo`, `IGlobalOptions`, `APTTYPE`.
- Dependencies: imports `unknwn.idl`; forward declares stream/enumerator interfaces; guarded optional COM-context block under `USE_COM_CONTEXT_DEF`.
- Integration role: Fundamental transport/lifetime contract layer underpinning COM remoting and threading semantics.
- Risks: RPC message struct contracts (`RPCOLEMESSAGE`) and async/call-state APIs are sensitive to subtle ABI mismatches.
- Study notes: Map which runtime pieces actually implement channel/proxy/stub interfaces versus relying on system defaults.

### [sources/gaming/wine/include/objsafe.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objsafe.idl)
- Purpose: Defines `IObjectSafety` and safety category GUIDs for scripting/initialization trust policies.
- Important symbols/configuration: flags `INTERFACESAFE_FOR_UNTRUSTED_CALLER/DATA`, `INTERFACE_USES_*`; `CATID_SafeForScripting` and `CATID_SafeForInitializing`.
- Dependencies: imports `unknwn.idl`.
- Integration role: Used by ActiveX hosts/controls to negotiate safe operation in untrusted contexts.
- Risks: Incorrectly advertising safety options can create security or compatibility issues in hosts that enforce these categories.
- Study notes: Validate flag handling against host expectations (IE/legacy ActiveX patterns).

### [sources/gaming/wine/include/objsel.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/objsel.h)
- Purpose: C header for Directory Services Object Picker dialog APIs and data contracts.
- Important symbols/configuration: scope/filter flags (`DSOP_FILTER_*`, `DSOP_SCOPE_FLAG_*`, `DSOP_SCOPE_TYPE_*`), init/selection structs (`DSOP_INIT_INFO`, `DS_SELECTION_LIST`), `IDsObjectPicker` COM interface.
- Dependencies: COM macros/interfaces (`DECLARE_INTERFACE_`, `IUnknown`, `IDataObject`), Windows types/GUID machinery.
- Integration role: Enables apps to invoke AD/domain object selection UI and consume result lists via `IDataObject`.
- Risks: Struct size/field initialization (`cbSize`) and Unicode string ownership are typical integration pitfalls.
- Study notes: Confirm clipboard format usage (`CFSTR_DSOP_DS_SELECTION_LIST`) and memory lifetime of returned selection blobs.

### [sources/gaming/wine/include/ocidl.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ocidl.idl)
- Purpose: OLE Control/ActiveX interface set (fonts/pictures, in-place/windowless activation, connection points, property pages/bags, undo manager, quick activation, etc.).
- Important symbols/configuration: `IFont/IPicture`, `IOleControl*`, `IConnectionPoint*`, `IPropertyPage*`, `IPersist*` variants, `IQuickActivate`, many nested structs/enums (`QACONTAINER`, `PROPBAG2`, `CAUUID`).
- Dependencies: imports `oleidl.idl`, `oaidl.idl`, `servprov.idl`, `urlmon.idl`; extensive reuse of COM/OLE base types.
- Integration role: Core typelib/IDL contract for ActiveX container-control interaction and property/event plumbing.
- Risks: High surface area with many optional interfaces; mismatch in expected optional behavior (windowless, ambient props, connection points) causes host/control incompatibility.
- Study notes: Trace interface subsets by scenario: hosting, site negotiation, event sinks, and persistence path (`IPersist*` family).

### [sources/gaming/wine/include/ocmm.idl](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ocmm.idl)
- Purpose: Timer service COM interfaces (`ITimerSink`, `ITimer`, `ITimerService`) used by OLE/HTML component models.
- Important symbols/configuration: `NAMEDTIMER_DRAW` external GUID and `SID_STimerService` alias.
- Dependencies: imports `oaidl.idl` and `oleidl.idl`; uses `VARIANT`-based time parameters.
- Integration role: Provides abstract timer creation/advise patterns and named timer lookup/reference linking.
- Risks: `VARIANT`-encoded timing values and cookie lifecycle handling can produce subtle scheduling bugs.
- Study notes: Inspect implementers for time unit conventions and freeze/unadvise semantics.

### [sources/gaming/wine/include/odbcinst.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/odbcinst.h)
- Purpose: ODBC installer/admin API declarations (driver install/remove, DSN config, profile operations, installer errors).
- Important symbols/configuration: request/operation constants (`ODBC_INSTALL_*`, `ODBC_ADD_DSN`, config mode values), installer error codes, ANSI/Wide API pairs.
- Dependencies: includes `sql.h`; uses Win32 GUI/types (`HWND`, `DWORD`, `WORD`, etc.).
- Integration role: Header contract for ODBC configuration tools and installer-facing driver management paths.
- Risks: Legacy API surface with many string buffer + length outputs is prone to truncation/encoding and parameter-sequence errors.
- Study notes: Validate callers always check return codes and `*pcb`/`*WORD` out sizes, especially across A/W variants.

### [sources/gaming/wine/include/ole2.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ole2.h)
- Purpose: Aggregated OLE2 API declarations for drag/drop, embedding/linking, clipboard, storage conversion, and OLE initialization.
- Important symbols/configuration: `OLEIVERB_*`, `EMBDHLP_*`, many `Ole*` and helper APIs (`CreateILockBytesOnHGlobal`, `OleCreate*`, `OleConvert*`, `OleInitialize`).
- Dependencies: includes `objbase.h`, `oleauto.h`, `oleidl.h`, `winerror.h`.
- Integration role: High-level entry point used by OLE clients/servers above raw COM/base interfaces.
- Risks: Many APIs imply strict object lifetime and storage state sequencing; misuse can leak handles or create invalid embedded object states.
- Study notes: For debugging, separate flows into drag/drop, clipboard, embedding creation, and storage conversion families.

### [sources/gaming/wine/include/ole2ver.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/ole2ver.h)
- Purpose: Legacy OLE version macro header.
- Important symbols/configuration: global macros `rmm 23` and `rup 824`; comments note historical Windows 98 SE/OLE build values and TODO about reorganizing versioning.
- Dependencies: none beyond standard preprocessing.
- Integration role: Supplies build-version constants used by `*BuildVersion` style compatibility logic.
- Risks: Global macro names are generic and can collide; static legacy values may not model newer-version behavior.
- Study notes: Locate all consumers of `rmm`/`rup` to assess whether scoped constants or API-based version querying would be safer.

