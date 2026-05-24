# Research: sources/gaming/wine/include/wine/iaccessible2.idl

Source group: `group-019999-92cb578179ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/wine/iaccessible2.idl`
- Purpose: Consolidated IDL definition for the IAccessible2 COM API surface (interfaces, enums, structs, relation constants, and type library) used by assistive-technology interoperability.
- Important symbols/configuration: `IAccessible2`, `IAccessible2_2`, `IAccessibleText`, `IAccessibleHypertext(2)`, `IAccessibleTable(2)`, `IAccessibleTableCell`, `IAccessibleAction`, `IAccessibleRelation`, `IAccessibleApplication`, `IAccessibleDocument`, `IAccessibleImage`, `IAccessibleValue`; enums `IA2Role`, `IA2States`, `IA2EventID`, `IA2TextBoundaryType`, `IA2ScrollType`, `IA2CoordinateType`; relation string constants like `IA2_RELATION_*`; type library `IAccessible2Lib` (uuid `CE3F...`, version `1.3`, `hidden`).
- Dependencies: imports `objidl.idl`, `oaidl.idl`, `oleacc.idl`; extends MSAA `IAccessible`; uses COM types (`BSTR`, `VARIANT`, `IUnknown`, `HWND`, `HRESULT`), RPC array attributes (`size_is`, `length_is`).
- Integration role: Canonical contract Wine must match for Windows/AT-facing accessibility behavior, including object model, event IDs, and memory ownership conventions (notably client/server allocation split for arrays and `BSTR`s).
- Risks: ABI/signature mismatch risk is high (many methods, special casing, inherited interfaces); deprecated/legacy quirks are baked in (`IA2_EVENT_ACTIVE_DECENDENT_CHANGED` typo alias, deprecated methods/roles, methods intentionally missing `[propget]`); memory-management mistakes likely around array ownership and `CoTaskMemFree` vs `SysFreeString`.
- Study notes: Verify generated headers/proxies preserve exact UUIDs/method order; audit handling of ignored “max*” params for array-return methods; cross-check QueryService-vs-QueryInterface guidance in implementations that bridge MSAA and IA2.

### `sources/gaming/wine/include/wine/irot.idl`
- Purpose: RPC interface definition for ROT-like registration/lookup/revocation of running COM objects via moniker comparison data.
- Important symbols/configuration: protocol/endpoint macros `IROT_PROTSEQ` (`ncalrpc`) and `IROT_ENDPOINT` (`irot`); interface `Irot` (uuid `7a98...`, version `0.2`, `strict_context_handle`); key types `MonikerComparisonData`, nested `InterfaceData`, `InterfaceList`, `IrotCookie`, `IrotContextHandle`; methods `IrotRegister`, `IrotRevoke`, `IrotIsRunning`, `IrotGetObject`, `IrotEnumRunning`, etc.
- Dependencies: imports `wtypes.idl`; uses RPC handle types (`handle_t`, context handles), `FILETIME`, `DWORD`, variable-sized byte blobs.
- Integration role: Internal IPC contract for distributed/centralized ROT state between Wine components, decoupling object identity transport from raw COM pointers through marshaled byte payloads.
- Risks: Context-handle lifetime bugs can leak registrations or orphan state; variable-length blob marshalling must be exact; endpoint/protocol literals are compatibility-critical and collision-prone if reused incorrectly.
- Study notes: Trace server implementation of cookie lifecycle and revoke semantics; verify blob format compatibility with COM marshaling expectations across process boundaries.

### `sources/gaming/wine/include/wine/irpcss.idl`
- Purpose: RPCSS internal RPC interface for COM class-object registration and retrieval.
- Important symbols/configuration: macros `IRPCSS_PROTSEQ` (`ncalrpc`) and `IRPCSS_ENDPOINT` (`irpcss`); interface `Irpcss` (uuid `85da...`, version `0.0`); methods `irpcss_server_register`, `irpcss_server_revoke`, `irpcss_get_class_object`, `irpcss_get_thread_seq_id`.
- Dependencies: imports `wtypes.idl`; includes `wine/orpc.idl` for `PMInterfacePointer`; uses `GUID`, `DWORD`, RPC `handle_t`.
- Integration role: Core plumbing for class factory/object broker behavior in Wine COM activation path (registration, lookup, and per-thread sequence bookkeeping).
- Risks: Marshaled interface pointer (`PMInterfacePointer`) correctness is critical; stale cookie handling can break activation; sequence ID semantics must stay stable for callers expecting deterministic thread-state behavior.
- Study notes: Inspect how `flags` in `irpcss_server_register` influence registration scope; map call flow to COM activation consumers to confirm failure-mode parity with Windows.

### `sources/gaming/wine/include/wine/itss.idl`
- Purpose: Defines `IITStorage` COM interface for structured storage operations used by ITSS/MSITStore-related components.
- Important symbols/configuration: `ITS_Control_Data` (variable control payload), `ECompactionLev` (`COMPACT_DATA`, `COMPACT_DATA_AND_PATH`), interface `IITStorage` (uuid `88cc...`, `pointer_default(unique)`), methods around `StgCreateDocfile*`, `StgOpenStorage*`, `StgSetTimes`, control-data APIs, `Compact`; CLSIDs for `CLSID_ITStorage`, `CLSID_MSFSStore`, `CLSID_MSITStore`, `CLSID_ITSProtocol`.
- Dependencies: imports `oaidl.idl`; relies on COM storage types (`IStorage`, `ILockBytes`, `SNB`, `FILETIME`, `WCHAR`).
- Integration role: Compatibility surface for legacy document/storage providers (notably CHM/ITS-related ecosystems) inside Wine’s COM subsystem.
- Risks: `ITS_Control_Data` is effectively variable-length despite `adwControlData[1]` declaration; incorrect allocation/size handling can corrupt memory; storage mode flag compatibility is sensitive.
- Study notes: Validate how Wine implementations size/allocate `ITS_Control_Data`; check which methods are actually implemented vs stubs and whether CLSID registration wiring matches expected callers.

### `sources/gaming/wine/include/wine/list.h`
- Purpose: Lightweight intrusive doubly-linked-list utility used broadly in Wine internals.
- Important symbols/configuration: `struct list { next, prev; }`; core ops `list_add_*`, `list_remove`, `list_move_*`, `list_move_slice_*`, `list_count`, `list_init`, `list_empty`; iteration macros `LIST_FOR_EACH*`; container macro `LIST_ENTRY`; static initializer `LIST_INIT`.
- Dependencies: standard `stddef.h` for `offsetof`; otherwise self-contained C header.
- Integration role: Foundational data-structure primitive for performance-critical internal collections without heap wrappers.
- Risks: No safety guards against double insert/remove or concurrent mutation; misuse of `LIST_ENTRY` with wrong type/field causes UB; iteration macros require care when deleting elements (`*_SAFE` variants needed).
- Study notes: When auditing callers, confirm initialization before use and matching remove lifecycle; review use of slice-move helpers for assumptions about contiguous segments.

### `sources/gaming/wine/include/wine/mfinternal.idl`
- Purpose: Internal Media Foundation extension IDL exposing sink-factory creation contract and internal CLSIDs for sink/byte-stream plugins.
- Important symbols/configuration: local interface `IMFSinkClassFactory` (uuid `37aa...`) with `CreateMediaSink(IMFByteStream*, IMFMediaType*, IMFMediaType*, IMFMediaSink**)`; forward declarations for MF interfaces; CLSIDs like `CLSID_MF3GPSinkClassFactory`, `CLSID_MFMPEG4SinkClassFactory`, `CLSID_AsfByteStreamPlugin`, etc.
- Dependencies: imports `unknwn.idl`; references MF COM interfaces by forward decl; marked `local` (in-proc style interface usage).
- Integration role: Internal activation/registration glue for Wine MF container sink and bytestream handler components, not general public API.
- Risks: CLSID mismatches break component lookup; local interface means ABI assumptions are compiler/runtime-sensitive; compatibility note (“should be compatible, except method names”) implies potential interop fragility if mirrored externally.
- Study notes: Map each CLSID to concrete module/provider registration; verify `CreateMediaSink` parameter expectations (nullability/type combinations) in implementations.

