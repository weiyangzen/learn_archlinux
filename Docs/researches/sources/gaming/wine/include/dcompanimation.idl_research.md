# Research: sources/gaming/wine/include/dcompanimation.idl

Source group: `group-019926-47a276584b92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/dbprop.idl`
- Purpose: Defines OLE DB `IDBProperties` COM interface for querying property values/metadata and setting provider properties.
- Important symbols/configuration: `IDBProperties` UUID `0c733a8a-2a1c-11ce-ade5-00aa0044773d`; paired local/remote methods (`GetProperties`/`RemoteGetProperties`, `GetPropertyInfo`/`RemoteGetPropertyInfo`, `SetProperties`/`RemoteSetProperties`) using `[call_as]` for RPC marshalling.
- Dependencies: OLE DB structs/types (`DBPROPIDSET`, `DBPROPSET`, `DBPROPINFOSET`, `DBPROPSTATUS`, `DBBYTEOFFSET`), COM base types (`IUnknown`, `IErrorInfo`, `OLECHAR`).
- Integration role: Core capability-negotiation contract used by OLE DB providers/consumers before rowset/session operations.
- Risks: Complex `[size_is]` + in/out buffer contracts are error-prone; remote variants add extra status/error channels that can diverge from local behavior if implementation is inconsistent.
- Study notes: Track ownership/allocation rules for returned arrays and description buffers; verify `cTotalProps` accounting in `RemoteSetProperties`.

### `sources/gaming/wine/include/dbs.idl`
- Purpose: Large OLE DB base-type catalog: identifiers, property sets, data types, status enums, binding/layout structs, and schema/property GUID constants.
- Important symbols/configuration: `DBID`, `DBPROP`, `DBPROPSET`, `DBPROPINFOSET`, `DBBINDING`, `DBCOLUMNINFO`, `DBPARAMINFO`, extensive `DBPROP_*` enums across OLE DB versions (`15/20/21/25/26` suffixes), many `DEFINE_DBGUID`/`DEFINE_DBID` constants.
- Dependencies: COM/OLE types (`GUID`, `IUnknown`, `IDispatch`, `ISequentialStream`, `PROPVARIANT`, `VARIANT`, `BSTR`, `ITypeInfo`), base DB typedefs (`DBLENGTH`, `DBORDINAL`, etc., from other OLE DB headers).
- Integration role: Foundational ABI for many OLE DB interfaces (`IDBProperties`, schema rowsets, accessors, parameter binding, notifications).
- Risks: ABI sensitivity (bit flags, enum numeric stability, struct packing); variant-union fields keyed by `DBKIND` are easy to misuse; one macro appears suspicious: `DBPROPVAL_STGM_SHARE_DENY_WRITE` has an extra `)` in the definition text.
- Study notes: Map versioned enum blocks to target OLE DB level; check how Wine widl emits these `cpp_quote` constants into C headers.

### `sources/gaming/wine/include/dbsrst.idl`
- Purpose: Defines OLE DB `IDBSchemaRowset` interface for schema discovery and schema rowset creation.
- Important symbols/configuration: Interface UUID `0c733a7b-2a1c-11ce-ade5-00aa0044773d`; `GetRowset`/`GetSchemas` and RPC counterparts; many `CRESTRICTIONS_*` constants describing restriction-column counts per schema GUID.
- Dependencies: `DBPROPSET`, `DBPROPSTATUS`, `VARIANT`, `GUID`, `IUnknown`, `IErrorInfo`, COM `REFIID`.
- Integration role: Entry point for metadata introspection (tables, columns, keys, MD schemas) used by tools/ORM/provider diagnostics.
- Risks: Restriction count constants must match provider behavior; mismatch in `cRestrictions`/array contents yields hard-to-debug schema query failures.
- Study notes: Correlate `CRESTRICTIONS_*` macros with schema GUIDs defined in `dbs.idl`.

### `sources/gaming/wine/include/dbt.h`
- Purpose: Win32 device-broadcast notification constants and payload structs (`WM_DEVICECHANGE` ecosystem).
- Important symbols/configuration: `DBT_*` event codes, `DBT_DEVTYP_*` categories, variable-length structs like `DEV_BROADCAST_PORT_*`, `DEV_BROADCAST_DEVICEINTERFACE_*`, and A/W alias macro style with trailing underscore convention.
- Dependencies: `guiddef.h`, Win32 scalar/handle types (`DWORD`, `HANDLE`, `HDEVNOTIFY`, `GUID`, `WCHAR`).
- Integration role: Shared ABI for apps/services reacting to hotplug/storage/network device changes.
- Risks: Flexible array fields (`name[1]`, `data[1]`) require strict size handling; ANSI/Unicode aliasing is nonstandard in this header and can surprise callers.
- Study notes: Verify structure size expectations against Windows for 32/64-bit and packing alignment.

### `sources/gaming/wine/include/dciddi.h`
- Purpose: Legacy DirectDraw/Display Control Interface (DCI) driver escape contract definitions.
- Important symbols/configuration: `DCICOMMAND` escape code, command IDs (`DCICREATEPRIMARYSURFACE`, etc.), `DCISURFACEINFO` with callback function pointers (`BeginAccess`, `EndAccess`, `DestroySurface`).
- Dependencies: Win32 GDI/base types (`DWORD`, `LPRECT`, `ULONG_PTR`, callback calling conventions).
- Integration role: Low-level bridge between client code and display driver escape path; mostly compatibility/legacy.
- Risks: Callback ABI correctness is critical; stale/legacy API increases chance of partial implementation and edge-case divergence.
- Study notes: Treat as ABI definition only; implementation likely elsewhere and may be minimal in modern stacks.

### `sources/gaming/wine/include/dciman.h`
- Purpose: Public DCI manager API prototypes wrapping driver interaction.
- Important symbols/configuration: `DCIOpenProvider`, `DCICloseProvider`, `DCICreatePrimary`.
- Dependencies: Includes `dciddi.h`; requires GDI `HDC` and `LPDCISURFACEINFO`.
- Integration role: Thin user-facing entry points for DCI lifecycle.
- Risks: Very small API surface means behavior depends heavily on backend correctness in implementation module.
- Study notes: Pair this with `dciddi.h` and runtime exports to assess actual support level.

### `sources/gaming/wine/include/dcommon.idl`
- Purpose: Shared Direct2D/DirectWrite common enums and math/geometry structs used across multiple graphics COM interfaces.
- Important symbols/configuration: `DWRITE_MEASURING_MODE`, `DWRITE_GLYPH_IMAGE_FORMATS` (flag enum), `D2D1_ALPHA_MODE`, `D2D1_PIXEL_FORMAT`, vector/rect/size types, matrix structs (`3x2`, `4x3`, `4x4`, `5x4`).
- Dependencies: `dxgiformat.idl`; implicit Win32 `POINT/RECT/UINT32` compatibility via guarded typedef section.
- Integration role: Common type substrate for D2D/DComp APIs; ensures consistent binary/layout compatibility.
- Risks: Matrix union layout must match Windows ABI exactly; flag-operator macro emission depends on C++ compilation context.
- Study notes: Use this as canonical shared type source rather than redefining math structs in higher-level IDLs.

### `sources/gaming/wine/include/dcomp.idl`
- Purpose: Major DirectComposition COM API surface (visual tree, transforms, clips, surfaces, devices, and effects).
- Important symbols/configuration: Core interfaces `IDCompositionDevice/Device2/Device3`, `IDCompositionVisual/Visual2`, transform/effect interfaces, factory functions `DCompositionCreateDevice` and `DCompositionCreateDevice2`; many methods have animation-setter pairs and pointer substitutions for C++ reference signatures.
- Dependencies: `objidl.idl`, `unknwn.idl`, `dcommon.idl`, `dcompanimation.idl`, `dcomptypes.idl`, `d2d1_1.idl`, `d2dbasetypes.h`.
- Integration role: Declares compositor graph-building contract used by modern Windows UI pipelines and DXGI-backed composition.
- Risks: Extremely wide surface with versioned interfaces; any vtable ordering/signature mismatch causes severe COM ABI breakage; many optional/pointer args raise null-handling and lifetime complexity.
- Study notes: Validate interface inheritance chains and UUIDs first; then check method parity by interface generation (Device vs Device2 vs Device3).

### `sources/gaming/wine/include/dcompanimation.idl`
- Purpose: Defines `IDCompositionAnimation` timeline/key-function API.
- Important symbols/configuration: UUID `cbfd91d9-51b2-45e4-b3de-d19ccfb863c5`; methods `Reset`, `SetAbsoluteBeginTime`, `AddCubic`, `AddSinusoidal`, `AddRepeat`, `End`.
- Dependencies: `wtypes.idl`, `unknwn.idl`, `LARGE_INTEGER`.
- Integration role: Reusable animation object consumed by many setters in `dcomp.idl`.
- Risks: Floating-point/time semantics are sensitive; behavior compatibility depends on interpolation math and offset handling.
- Study notes: Cross-check with effect/transform setters that accept `IDCompositionAnimation*` to understand full animation flow.

### `sources/gaming/wine/include/dcomptypes.idl`
- Purpose: Shared DirectComposition enums and frame statistics struct.
- Important symbols/configuration: interpolation/border/composite/backface/opacity/depth enums with `INHERIT=0xffffffff` patterns; `DCOMPOSITION_FRAME_STATISTICS`; access-right macros (`COMPOSITIONOBJECT_*`).
- Dependencies: `dxgitype.idl`, `dxgi1_5.idl` (`DXGI_RATIONAL`).
- Integration role: Type/constants backbone referenced by `dcomp.idl` device/visual APIs.
- Risks: Enum numeric values must remain exact for app compatibility; frame-stat timing interpretation depends on consistent clock units.
- Study notes: Keep this synchronized with any dcomp interface updates to avoid stale enum coverage.

### `sources/gaming/wine/include/dde.h`
- Purpose: Classic Win32 DDE message-level declarations, structures, and helper APIs.
- Important symbols/configuration: `DDEACK`, `DDEDATA`, `DDEADVISE`, `DDEPOKE` bitfield structs; helper functions for packing/unpacking DDE lParams and client impersonation/QoS.
- Dependencies: `windef.h`, `dde.rh`, Win32 security types (`SECURITY_QUALITY_OF_SERVICE`).
- Integration role: Low-level DDE protocol support for window-message-based IPC.
- Risks: Bitfield layout is compiler/ABI sensitive; variable payload structs (`Value[1]`) need careful bounds management.
- Study notes: Validate against message constants in `dde.rh` and high-level DDEML APIs in `ddeml.h`.

### `sources/gaming/wine/include/dde.rh`
- Purpose: Resource-style constants for `WM_DDE_*` message IDs.
- Important symbols/configuration: `WM_DDE_INITIATE` through `WM_DDE_EXECUTE`, plus `WM_DDE_FIRST/LAST`.
- Dependencies: None beyond preprocessor use.
- Integration role: Shared constants consumed by both low-level DDE headers and implementations.
- Risks: Numeric drift would break IPC interoperability with Win32 apps.
- Study notes: Small but critical compatibility anchor; keep immutable unless upstream Windows contract changes (unlikely).

### `sources/gaming/wine/include/ddeml.h`
- Purpose: Full DDE Management Library (DDEML) API, constants, state codes, callback protocol, handles, and conversation structs.
- Important symbols/configuration: callback signature `PFNCALLBACK`; handles `HCONV/HCONVLIST/HSZ/HDDEDATA`; large flag sets (`CBF_*`, `XTYP_*`, `DMLERR_*`), core structs (`CONVCONTEXT`, `CONVINFO`), ANSI/Unicode entry points with `WINELIB_NAME_AW` aliases.
- Dependencies: Win32 user/security types and `WINUSERAPI` import/export convention; interacts conceptually with DDE message protocol from `dde.h`.
- Integration role: High-level API surface for applications using DDE conversations, transactions, and string handles.
- Risks: Reentrancy and callback filtering flags are complex; ANSI/Unicode and codepage handling can cause subtle compatibility bugs; many constants are contract-critical.
- Study notes: For debugging, map transaction types (`XTYP_*`) to callback behavior and `CONVINFO.wConvst/wStatus` transitions.

