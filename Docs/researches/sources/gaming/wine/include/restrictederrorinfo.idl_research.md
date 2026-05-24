# Research: sources/gaming/wine/include/restrictederrorinfo.idl

Source group: `group-019948-9f82999815aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/relogger.idl`
- Purpose: Defines ETW relogging COM contracts (`ITraceRelogger`, `ITraceEvent`, `ITraceEventCallback`) and event record structs.
- Important symbols/configuration: `EVENT_RECORD`, `TRACEHANDLE`, `CTraceRelogger` coclass, `local` interfaces, `threading(both)` on coclass.
- Dependencies: `unknwn.idl`, `oaidl.idl`, `ocidl.idl`; relies on COM + ETW type layout compatibility.
- Integration role: ABI surface for Wine’s trace replay/injection pipeline and callback-driven event transformation.
- Risks: Struct packing/layout mismatches would break binary compatibility; `local` methods are not remotable.
- Study notes: Trace call flow is `Add*TraceStream` -> `RegisterCallback` -> `ProcessTrace` with optional `Inject()`.

### `sources/gaming/wine/include/restartmanager.h`
- Purpose: Declares Restart Manager enums, constants, process/session structs, and status callback type.
- Important symbols/configuration: `RM_UNIQUE_PROCESS`, `RM_PROCESS_INFO`, `RM_APP_TYPE`, `RM_REBOOT_REASON`.
- Dependencies: Windows base types (`GUID`, `FILETIME`, `DWORD`, `WCHAR`).
- Integration role: Shared header for installers/update logic that detect locking processes.
- Risks: Fixed-size name buffers and sentinel values (`-1`) require strict caller handling.
- Study notes: This file is declarations-only; API functions are in other headers/libs.

### `sources/gaming/wine/include/restrictederrorinfo.idl`
- Purpose: Defines WinRT-style `IRestrictedErrorInfo` error metadata interface.
- Important symbols/configuration: `GetErrorDetails()`, `GetReference()`, `pointer_default(unique)`.
- Dependencies: `oaidl.idl` for `BSTR`, COM fundamentals.
- Integration role: Used by Ro* error APIs to preserve rich language/runtime error context.
- Risks: Ownership and allocation semantics for returned `BSTR`s must be respected.
- Study notes: Pair with `roerrorapi.h` for end-to-end error propagation behavior.

### `sources/gaming/wine/include/richedit.h`
- Purpose: Large compatibility header for RichEdit control messages, notifications, flags, and data structures.
- Important symbols/configuration: `EM_*` message IDs, `EN_*` notifications, `CHARFORMAT(2)`, `PARAFORMAT(2)`, `EDITSTREAM`, `CHARRANGE`.
- Dependencies: Win32 UI/GDI/OLE types; uses `#pragma pack(push,4)` and A/W dual-type macros.
- Integration role: Core ABI contract for apps interacting with RichEdit versions 1/2/5 behavior.
- Risks: Very high ABI sensitivity (packing, field offsets, message values); subtle divergences cause app breakage.
- Study notes: Focus first on message groups (`selection`, `stream`, `IME`, `typography`) and `CHARFORMAT2` layout quirks.

### `sources/gaming/wine/include/richole.idl`
- Purpose: Declares RichEdit OLE embedding interfaces (`IRichEditOle`, `IRichEditOleCallback`) and `REOBJECT`.
- Important symbols/configuration: REO/RECO flag constants, object insertion/retrieval methods, clipboard/drag-drop callbacks.
- Dependencies: OLE interfaces (`oleidl.idl`), COM, `CHARRANGE`.
- Integration role: Enables embedded OLE objects inside rich text documents.
- Risks: Interop failures if object lifetime/storage callbacks are incomplete.
- Study notes: `REOBJECT` flags and callback contract are central for paste/insert/activate paths.

### `sources/gaming/wine/include/rmxfguid.h`
- Purpose: Defines GUIDs for Direct3D Retained Mode `.x` template identifiers.
- Important symbols/configuration: `TID_D3DRM*` constants (mesh, frame, animation, material, etc.).
- Dependencies: `DEFINE_GUID` availability and COM GUID infrastructure.
- Integration role: Shared ID registry for parsing/serializing D3DRM template objects.
- Risks: Any GUID mismatch breaks template recognition.
- Study notes: Cross-reference with `rmxftmpl.x`; names and GUIDs are intended to align 1:1.

### `sources/gaming/wine/include/rmxftmpl.x`
- Purpose: Text `.x` template schema for D3DRM objects (mesh, frame, animation, materials, properties).
- Important symbols/configuration: `template` blocks with fixed GUIDs; `#pragma xftmpl` metadata for generation.
- Dependencies: DirectX `.x` template grammar and GUID set from `rmxfguid.h`.
- Integration role: Data-format definition consumed by importers/exporters and runtime loaders.
- Risks: Schema drift from GUID header or parser expectations causes load failures.
- Study notes: Pay attention to optional child blocks (`[ ... ]`) and array-length coupling fields.

### `sources/gaming/wine/include/roapi.h`
- Purpose: Declares core WinRT activation/init APIs.
- Important symbols/configuration: `RoInitialize`, `RoUninitialize`, `RoActivateInstance`, `RoGetActivationFactory`, `RO_INIT_TYPE`.
- Dependencies: `windef.h`, `activation.h`, `HSTRING`, `IActivationFactory`.
- Integration role: Entry point for WinRT class activation and apartment setup.
- Risks: Apartment model misuse (`single` vs `multi`) can create subtle threading bugs.
- Study notes: This is minimal surface; advanced metadata/error helpers are split across other Ro* headers.

### `sources/gaming/wine/include/robuffer.idl`
- Purpose: Declares `Windows.Storage.Streams.IBufferByteAccess` for raw buffer pointer access.
- Important symbols/configuration: `IBufferByteAccess::Buffer([out] byte **value)`, `local` interface.
- Dependencies: `objidl.idl`, WinRT namespace handling via `#pragma winrt ns_prefix`.
- Integration role: Bridge between WinRT `IBuffer` abstractions and native byte-pointer consumers.
- Risks: Direct pointer exposure is unsafe if caller ignores lifetime/mutability constraints.
- Study notes: Commonly used in interop layers needing zero-copy access.

### `sources/gaming/wine/include/roerrorapi.h`
- Purpose: Declares WinRT restricted-error creation/reporting/control APIs.
- Important symbols/configuration: `RoOriginateError*`, `Get/SetRestrictedErrorInfo`, `RoSetErrorReportingFlags`, `RO_ERROR_REPORTING_FLAGS`.
- Dependencies: `hstring.h`, `restrictederrorinfo.h`, `rpc.h`.
- Integration role: Central glue between HRESULT, language exception objects, and error context transport.
- Risks: Global/reporting flags can alter behavior process-wide; misuse can hide diagnostics or over-throw.
- Study notes: Track pairings: originate -> get/set restricted info -> report unhandled.

### `sources/gaming/wine/include/rometadata.h`
- Purpose: Declares `MetaDataGetDispenser` entry point for metadata dispenser creation.
- Important symbols/configuration: Single `STDAPI MetaDataGetDispenser(...)`.
- Dependencies: COM CLSID/IID types (`REFCLSID`, `REFIID`).
- Integration role: Root factory function for metadata readers/importers.
- Risks: Thin declaration means behavior depends entirely on implementation and COM class availability.
- Study notes: Usually used before querying `IMetaDataImport`/related interfaces.

### `sources/gaming/wine/include/rometadataapi.idl`
- Purpose: Defines metadata inspection COM interfaces (`IMetaDataTables`, `IMetaDataImport`) and token types.
- Important symbols/configuration: Extensive enum/find/get methods for tables, heaps, signatures, attributes, tokens.
- Dependencies: `unknwn.idl`, `cor.idl`, many `md*` token aliases, COM marshalling annotations.
- Integration role: WinMD/.NET metadata reader contract used by reflection/type-resolution layers.
- Risks: Large API surface; incorrect bounds/length handling in out buffers is high-risk.
- Study notes: Learn in layers: heap/table primitives (`IMetaDataTables`) first, then semantic queries (`IMetaDataImport`).

### `sources/gaming/wine/include/rometadataresolution.h`
- Purpose: Declares namespace/type-name/API-contract resolution helpers for WinRT metadata.
- Important symbols/configuration: `RoIsApiContractMajorVersionPresent`, `RoParseTypeName`, `RoResolveNamespace`.
- Dependencies: `windef.h`, `hstring.h`.
- Integration role: Runtime resolver for type names and namespace probing against metadata catalogs.
- Risks: Caller must handle array outputs (`HSTRING **`) and counts carefully to avoid leaks.
- Study notes: `RoResolveNamespace` combines package-relative probing + metadata file expansion.

### `sources/gaming/wine/include/roparameterizediid.idl`
- Purpose: Declares metadata-builder interfaces for generating parameterized WinRT interface/delegate IIDs.
- Important symbols/configuration: `IRoSimpleMetaDataBuilder`, `IRoMetaDataLocator`, `ROPARAMIIDHANDLE`.
- Dependencies: `wtypes.idl`; WinRT mode via `#pragma winrt`.
- Integration role: Used by IID generation/resolution logic for generic WinRT types.
- Risks: Interfaces are declared without UUID attributes in this file; binding depends on external declarations/usage.
- Study notes: Method families map directly to metadata shapes: interface/delegate/runtimeclass/struct/enum.

### `sources/gaming/wine/include/row.idl`
- Purpose: Defines OLE DB `IRow` interface for per-row column access and object opening.
- Important symbols/configuration: `GetColumns`, `GetSourceRowset`, `Open`.
- Dependencies: OLE DB types (`DBCOLUMNACCESS`, `DBID`, `HROW`, `REFIID`).
- Integration role: Row-object abstraction over rowset data providers.
- Risks: Mixed `[local]` and remotable signatures need consistent proxy behavior.
- Study notes: `Open()` is key for binding row columns to stream/storage/object interfaces.

### `sources/gaming/wine/include/rowchg.idl`
- Purpose: Defines OLE DB `IRowChange` for mutable row-column updates.
- Important symbols/configuration: `SetColumns`.
- Dependencies: OLE DB `DBCOLUMNACCESS`, `DBORDINAL`.
- Integration role: Write-path companion to `IRow`.
- Risks: In/out column buffer semantics can be provider-specific; status reporting may be indirect.
- Study notes: Minimal interface, often capability-gated by provider properties.

### `sources/gaming/wine/include/rowpos.idl`
- Purpose: Defines `IRowPosition` cursor-position manager with local/remote call_as variants.
- Important symbols/configuration: `DBPOSITIONFLAGS`, `ClearRowPosition`, `GetRowPosition`, `SetRowPosition`, `Initialize`.
- Dependencies: `IErrorInfo`, chapter/row handles, COM marshalling.
- Integration role: Shared cursor state object used by consumers and rowset views.
- Risks: Position transitions around BOF/EOF/NOROW states are easy regression points.
- Study notes: Remote methods explicitly carry `IErrorInfo**` for COM remoting compatibility.

### `sources/gaming/wine/include/rowpsc.idl`
- Purpose: Declares `IRowPositionChange` notification callback.
- Important symbols/configuration: `OnRowPositionChange(reason, phase, cant_deny)` plus remotable variant.
- Dependencies: OLE DB event enums (`DBREASON`, `DBEVENTPHASE`), `IErrorInfo`.
- Integration role: Event sink interface for row-position state machines.
- Risks: Reentrancy and event-phase ordering can break consumers.
- Study notes: `cant_deny` semantics are important for veto-capable phases.

### `sources/gaming/wine/include/rpc.h`
- Purpose: Top-level RPC umbrella header selecting platform defines and pulling core RPC headers.
- Important symbols/configuration: calling-convention macros, `RPC_STATUS`, exception helper macros (`RpcTryExcept`, etc.).
- Dependencies: `windows.h`, `rpcdce.h`, `rpcnterr.h`, `rpcasync.h`, SEH support.
- Integration role: Primary include for classic Win32 RPC consumers.
- Risks: Behavior of `RpcTryExcept` macro differs when compiler exceptions are unavailable.
- Study notes: This file mainly orchestrates includes and portability macros.

### `sources/gaming/wine/include/rpcasync.h`
- Purpose: Declares async RPC state/types and extended error record APIs.
- Important symbols/configuration: `RPC_ASYNC_STATE`, notification unions, `RpcAsync*` and `RpcError*` functions.
- Dependencies: `windef.h`/Windows handle types, RPC core handle/message types.
- Integration role: Enables overlapped/event/APC callback models for RPC calls.
- Risks: Struct size/version (`RPC_ASYNC_VERSION_1_0`) and notification union correctness are ABI-critical.
- Study notes: Track lifecycle: initialize handle -> register -> call -> status/complete/cancel.

### `sources/gaming/wine/include/rpcdce.h`
- Purpose: Main DCE/RPC API declarations and security/binding constants.
- Important symbols/configuration: binding/string APIs, server listen/register APIs, auth levels/services, QOS structs.
- Dependencies: `guiddef.h`, `specstrings.h`, base RPC types, includes `rpcdcep.h`.
- Integration role: Core user-mode RPC programming surface.
- Risks: Large A/W dual API set and security options create many configuration pitfalls.
- Study notes: Group usage by workflow: compose binding -> set auth -> call/register endpoints.

### `sources/gaming/wine/include/rpcdcep.h`
- Purpose: Extended/private RPC runtime structures and low-level runtime entry points.
- Important symbols/configuration: `RPC_MESSAGE`, `RPC_SERVER_INTERFACE`, `I_Rpc*` transport/buffer functions.
- Dependencies: RPC base types and GUID/runtime function types.
- Integration role: Used by generated stubs/proxies and runtime internals, not typical app code.
- Risks: Internal ABI fields are highly version-sensitive; misuse can corrupt transport state.
- Study notes: Important for understanding how NDR marshaling layers interact with transport.

### `sources/gaming/wine/include/rpcndr.h`
- Purpose: NDR marshaling engine definitions, stub/proxy descriptors, and marshal/unmarshal APIs.
- Important symbols/configuration: `MIDL_STUB_MESSAGE`, `MIDL_STUB_DESC`, `Ndr*` marshalling calls, full-pointer translation tables.
- Dependencies: `rpcsal.h`, `basetsd.h`, RPC core message/channel interfaces.
- Integration role: Foundation for MIDL-generated proxy/stub code and COM/RPC wire marshaling.
- Risks: Extremely ABI-sensitive structs and flag bits; field/order mismatches are catastrophic.
- Study notes: Start with `MIDL_STUB_DESC` + `NdrClientCall2/NdrServerCall2` data flow.

### `sources/gaming/wine/include/rpcnterr.h`
- Purpose: Maps RPC status/error names to Win32 error constants.
- Important symbols/configuration: `RPC_S_*`, `RPC_X_*` macro aliases.
- Dependencies: `winerror.h` symbolic values.
- Integration role: Compatibility shim for callers expecting RPC-specific names.
- Risks: Alias-only mapping may obscure distinction between RPC and generic Win32 errors.
- Study notes: Useful for diagnosing status codes returned by APIs in `rpcdce.h`/`rpcasync.h`.

### `sources/gaming/wine/include/rpcproxy.h`
- Purpose: Support header for MIDL COM proxy/stub DLL infrastructure.
- Important symbols/configuration: `ProxyFileInfo`, `CStdStubBuffer`, `NdrDllGetClassObject`, registration macros.
- Dependencies: `rpc.h`, `rpcndr.h`, COM proxy interfaces (`IRpcStubBuffer`, `IPSFactoryBuffer`).
- Integration role: Boilerplate/runtime glue generated for COM proxy DLLs.
- Risks: Macro-heavy patterns can hide ownership/lifetime bugs in generated modules.
- Study notes: `DLLDATA_ROUTINES` and related macros are key to understanding proxy DLL entrypoints.

### `sources/gaming/wine/include/rpcsal.h`
- Purpose: Defines RPC SAL annotation macros as no-ops for compatibility.
- Important symbols/configuration: huge `__RPC__*` annotation macro set.
- Dependencies: none significant (pure preprocessor layer).
- Integration role: Lets annotated headers compile without MS SAL toolchain.
- Risks: No-op annotations remove static-analysis value; runtime safety depends on manual discipline.
- Study notes: Treated as portability scaffolding, not behavioral code.

### `sources/gaming/wine/include/rstbas.idl`
- Purpose: Defines base OLE DB `IRowset` interface for fetch/reference/data access.
- Important symbols/configuration: `GetNextRows`, `GetData`, `AddRefRows`, `ReleaseRows`, `RestartPosition`.
- Dependencies: OLE DB handle and status types.
- Integration role: Core tabular cursor abstraction for providers/consumers.
- Risks: Caller/provider contract around row handle lifetime is error-prone.
- Study notes: Baseline for many derived rowset interfaces in neighboring `rst*.idl` files.

### `sources/gaming/wine/include/rstchg.idl`
- Purpose: Defines `IRowsetChange` mutation operations.
- Important symbols/configuration: `DeleteRows`, `SetData`, `InsertRow`.
- Dependencies: Inherits OLE DB rowset/change types and handles.
- Integration role: Write/update extension over base rowset access.
- Risks: Partial success handling requires per-row `DBROWSTATUS`.
- Study notes: Often paired with `IRowsetUpdate` for deferred update models.

### `sources/gaming/wine/include/rstcridx.idl`
- Purpose: Defines `IRowsetCurrentIndex` to query/set active index on indexed rowsets.
- Important symbols/configuration: Inherits `IRowsetIndex`; methods `GetIndex`, `SetIndex`.
- Dependencies: `DBID`, `IRowsetIndex`.
- Integration role: Allows runtime index switching for seek/range operations.
- Risks: Changing index can invalidate assumptions about cursor ordering/range state.
- Study notes: Small interface; semantics depend on provider’s index catalog.

### `sources/gaming/wine/include/rstfnd.idl`
- Purpose: Defines `IRowsetFind` search operation API.
- Important symbols/configuration: `FindNextRow(...)` with compare op, bookmark origin, offset/count outputs.
- Dependencies: `DBCOMPAREOP`, bookmarks, accessors, row handles.
- Integration role: Higher-level predicate-like row search on rowsets.
- Risks: Signature shows inconsistent annotation name (`pcRowsObtained` vs `obtained`) that may indicate IDL typo risk.
- Study notes: Behavior likely provider-specific for collation/compare semantics.

### `sources/gaming/wine/include/rstidn.idl`
- Purpose: Defines `IRowsetIdentity` row identity comparison.
- Important symbols/configuration: `IsSameRow` and remotable `RemoteIsSameRow`.
- Dependencies: row handles, `IErrorInfo` for remote path.
- Integration role: Enables consumers to compare logical row identity across handles.
- Risks: Identity semantics vary with provider (physical vs logical row identity).
- Study notes: Useful in caching/dedup workflows.

### `sources/gaming/wine/include/rstind.idl`
- Purpose: Defines `IRowsetIndex` seek/range/index-info operations and related enums.
- Important symbols/configuration: `DBSEEK`, `DBRANGE`, `Seek`, `SetRange`, `GetIndexInfo`; alias macros (`DBSEEK_GE` etc.).
- Dependencies: accessors, key descriptors, property sets.
- Integration role: Indexed navigation layer for performant lookup.
- Risks: Range flags are combinatorial and easy to misuse; provider capability differences likely.
- Study notes: Understand `DBSEEK` versus `DBRANGE` roles before implementation/debugging.

### `sources/gaming/wine/include/rstinf.idl`
- Purpose: Defines `IRowsetInfo` metadata/property/specification retrieval.
- Important symbols/configuration: `GetProperties`, `GetReferencedRowset`, `GetSpecification` plus remote call_as variants.
- Dependencies: `DBPROPIDSET`, `DBPROPSET`, `IErrorInfo`, `REFIID`.
- Integration role: Discovery/introspection interface for rowset capabilities and provenance.
- Risks: Dynamic allocation of property sets requires strict ownership/free rules.
- Study notes: Critical for capability negotiation before optional interface use.

### `sources/gaming/wine/include/rstloc.idl`
- Purpose: Defines `IRowsetLocate` bookmark-based positioning and comparison.
- Important symbols/configuration: `Compare`, `GetRowsAt`, `GetRowsByBookmark`, `Hash`, `DBCOMPARE`.
- Dependencies: extends `IRowset`; bookmark and hash/status types.
- Integration role: Random-access row navigation atop sequential rowset APIs.
- Risks: Bookmark validity across updates/deletes is a common edge case.
- Study notes: `Hash` is useful for fast bookmark comparisons in clients.

### `sources/gaming/wine/include/rstnot.idl`
- Purpose: Defines `IRowsetNotify` callback sink for field/row/rowset change events.
- Important symbols/configuration: `OnFieldChange`, `OnRowChange`, `OnRowsetChange` with `reason/phase/cantdeny`.
- Dependencies: `IRowset`, OLE DB event enums and row handles.
- Integration role: Event-driven observer interface for provider notifications.
- Risks: Callback reentrancy and phase ordering can introduce subtle client/provider bugs.
- Study notes: Local and remote forms are both present; event filtering logic is usually needed.

### `sources/gaming/wine/include/rstscr.idl`
- Purpose: Defines `IRowsetScroll` approximate position/ratio-based fetch methods.
- Important symbols/configuration: `GetApproximatePosition`, `GetRowsAtRatio`.
- Dependencies: inherits `IRowsetLocate`; bookmarks and row count types.
- Integration role: Adds scroll-like navigation semantics for UI/data-grid scenarios.
- Risks: “Approximate” semantics may vary widely by provider.
- Study notes: Useful when absolute-position costs are high or unavailable.

### `sources/gaming/wine/include/rstupd.idl`
- Purpose: Defines `IRowsetUpdate` for pending-change tracking, undo, and apply.
- Important symbols/configuration: `DBPENDINGSTATUS`, `GetPendingRows`, `Undo`, `Update`, `GetOriginalData`.
- Dependencies: extends `IRowsetChange`; uses row/status arrays with in/out counts.
- Integration role: Deferred update transaction-like workflow on rowsets.
- Risks: Multiple out-pointer arrays + variable counts are leak/error hotspots.
- Study notes: Typo-like name `rending_rows` suggests careful audit of generated headers/proxies.

### `sources/gaming/wine/include/rstvw.idl`
- Purpose: Defines `IRowsetView` for creating/retrieving rowset views.
- Important symbols/configuration: `CreateView`, `GetView` with local/remote variants.
- Dependencies: `IUnknown`, `REFIID`, chapter handles, `IErrorInfo`.
- Integration role: View abstraction for alternate projections/cursors over rowset data.
- Risks: Aggregation (`unk_outer`) and view lifetime rules are COM-sensitive.
- Study notes: Remote methods explicitly return error info side-channel.

### `sources/gaming/wine/include/rstxsc.idl`
- Purpose: Defines `IRowsetExactScroll` for exact-position scrolling.
- Important symbols/configuration: `GetExactPosition`.
- Dependencies: inherits `IRowsetScroll`; bookmarks/count types.
- Integration role: Precise counterpart to approximate scroll APIs.
- Risks: Exact position can be expensive or unsupported by some providers.
- Study notes: Compare with `IRowsetScroll::GetApproximatePosition` for fallback strategy.

### `sources/gaming/wine/include/rtlsupportapi.h`
- Purpose: Declares low-level `Rtl*` context capture/unwind/exception APIs (and function-table APIs on non-i386).
- Important symbols/configuration: `RtlCaptureContext`, `RtlUnwindEx`, `RtlVirtualUnwind(2)`, growable function table APIs.
- Dependencies: `apisetcconv.h`, NT types (`CONTEXT`, `RUNTIME_FUNCTION`, `EXCEPTION_RECORD`).
- Integration role: Fundamental runtime support for exception handling, unwinding, and JIT/dynamic code registration.
- Risks: Architecture-specific behavior is critical; misuse can crash process or corrupt unwind state.
- Study notes: Non-i386 block is especially relevant for x64/arm64 unwind correctness.

### `sources/gaming/wine/include/rtutils.h`
- Purpose: Declares RRAS routing/tracing registration helpers.
- Important symbols/configuration: `TraceRegisterExA/W`, `TRACE_USE_FILE`, `TRACE_USE_CONSOLE`, `INVALID_TRACEID`.
- Dependencies: standard Win32 types/macros; A/W selection macro.
- Integration role: Lightweight tracing setup API for routing components.
- Risks: Header shows register APIs only; missing unregister/emit APIs implies external dependency for full lifecycle.
- Study notes: `TraceRegister` macro defaults flags to `0` via wrapper macros.

### `sources/gaming/wine/include/rtworkq.idl`
- Purpose: Defines Media Foundation-style real-time work queue COM interfaces and exports.
- Important symbols/configuration: `IRtwqAsyncResult`, `IRtwqAsyncCallback`, `IRtwqPlatformEvents`, `RTWQ_WORKQUEUE_TYPE`, many `Rtwq*` functions via `cpp_quote`.
- Dependencies: `unknwn.idl`, Win32 types (`OVERLAPPED`, `HANDLE`), COM.
- Integration role: Async scheduling/execution substrate for media/runtime workloads.
- Risks: Mix of IDL interfaces and `cpp_quote` function declarations can drift if not kept synchronized with C headers.
- Study notes: Lifecycle anchors are `RtwqStartup()` / `RtwqShutdown()` and async result/callback pairing.

### `sources/gaming/wine/include/sal.h`
- Purpose: Defines broad SAL annotation macro set as compile-time no-ops.
- Important symbols/configuration: `_In_`, `_Out_`, `_Outptr_`, `_Ret_...`, `__in/__out` families, etc.
- Dependencies: none; purely preprocessor compatibility.
- Integration role: Lets Windows-annotated code compile in Wine/non-MS toolchains without SAL support.
- Risks: Annotations provide no enforcement; they can give false confidence if treated as active contracts.
- Study notes: Treat as portability shim; rely on tests/static analyzers that understand actual semantics separately.

