# Research: sources/gaming/wine/dlls/ole32/ole32_objidl.idl

Source group: `group-019290-da3523ff999d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ole32/ole2.c`
- **Purpose:** Core OLE32 implementation surface for classic OLE APIs: init/uninit, drag-drop (`DoDragDrop`, `RegisterDragDrop`/`RevokeDragDrop`), menu descriptor routing, object creation/load/save helpers, registry-based metadata queries, data-transfer helpers.
- **Important symbols/config:**
  - Global/module state: `OLE_moduleLockCount`, `hook_list`, window properties (`PROP_OLEMenuDescriptor`, `OleDropTargetInterface`, `WineMarshalledDropTarget`).
  - Drag-drop tracker: `TrackerWindowInfo`, `OLEDD_DRAGTRACKERCLASS`, timer-based tracker proc.
  - Menu routing: `OleMenuDescriptor`, per-thread hooks (`WH_GETMESSAGE`, `WH_CALLWNDPROC`).
  - Wrapper workaround: `DropTargetWrapper` avoids relying on broken app `IDropTarget::QueryInterface`.
- **Dependencies:** COM base (`CoInitializeEx`, marshal/unmarshal APIs), Win32 windowing/hooks/properties, registry helpers (`COM_OpenKeyForCLSID`, `open_classes_key`), storage APIs (`IStorage`, `IPersistStorage`), clipboard format globals from elsewhere.
- **Integration role:** This is the high-level glue between app-facing OLE APIs and lower COM/Win32 primitives; many exports in `ole32.spec` resolve here.
- **Risks/limitations:**
  - Multiple `FIXME`/semi-stub paths (`OleInitializeWOW`, link handling, cache init in `OleCreateFromDataEx`, etc.).
  - Hook list is global + linear scan; no explicit locking around `hook_list`.
  - Some compatibility-driven behavior deviates from strict COM expectations (intentional wrappers, permissive returns like `OleRun` on missing `IRunnableObject`).
  - Drag-drop cross-process path depends on marshaled map handle duplication; fragile if window/process lifetime races.
- **Study notes:** Trace `RegisterDragDrop` → map/stream marshal lifecycle, and `DoDragDrop` state transitions (`drag_enter`, `drag_end`, feedback). Compare implemented paths vs stubbed `*Ex` variants for feature gaps.

## `sources/gaming/wine/dlls/ole32/ole2stubs.c`
- **Purpose:** Temporary holding area for unimplemented OLE2 exports.
- **Important symbols/config:** Stubbed exports include `OleCreateLinkToFile`, `OleCreateLink`, `OleGetIconOfClass`, `OleGetIconOfFile`, `OleRegEnumFormatEtc`; all return `E_NOTIMPL`/`NULL`.
- **Dependencies:** Minimal Win32/OLE headers plus Wine debug logging.
- **Integration role:** Keeps ABI/export completeness while functionality is deferred.
- **Risks/limitations:** Callers depending on these APIs get hard failures; behavior parity with Windows is missing.
- **Study notes:** Cross-check against `ole32.spec` where related `*Ex` entries may also be stubs to prioritize implementation clusters.

## `sources/gaming/wine/dlls/ole32/ole32.spec`
- **Purpose:** Export table defining OLE32 DLL ABI, calling conventions, and forwarders to `combase`/`kernel32` or local implementations.
- **Important symbols/config:** `@ stdcall`, `@ stub`, and `-private` markers; broad API surface including COM init, marshaling, monikers, storage, OLE object APIs.
- **Dependencies:** Tight coupling to `combase` forwarders; local symbols must match implementations across ole32 sources.
- **Integration role:** Contract boundary for external consumers; determines what is callable and what is placeholder.
- **Risks/limitations:**
  - Many stubs still exported; runtime behavior may diverge despite symbol presence.
  - Signature mismatch risk if source implementation drifts from spec entries.
- **Study notes:** Use this as authoritative map for implementation coverage audits (implemented vs forwarded vs stubbed).

## `sources/gaming/wine/dlls/ole32/ole32_main.c`
- **Purpose:** Misc OLE32 utility exports not tied to larger modules.
- **Important symbols/config:**
  - `OleMetafilePictFromIconAndLabel`: builds `METAFILEPICT` from icon/label/source metadata comments.
  - `IsValidInterface`: legacy pointer/vtable validity probing via `IsBadReadPtr`/`IsBadCodePtr`.
- **Dependencies:** GDI/metafile APIs, system metrics/font SPI, codepage conversion.
- **Integration role:** Supports icon-metafile creation used by OLE embedding UI flows.
- **Risks/limitations:** `IsBadReadPtr`-style validation is inherently weak/racy; metafile path/label handling is legacy and may have edge-case rendering differences.
- **Study notes:** Verify HIMETRIC size math and resource ownership (`hMF`, global memory) in failure paths.

## `sources/gaming/wine/dlls/ole32/ole32_objidl.idl`
- **Purpose:** OLE32-local OBJIDL registration/proxy IDL defining coclasses needed by ole32.
- **Important symbols/config:** `#pragma makedep proxy/register`; `cpp_quote("#if 0 ...")` hack to avoid recursive header conflicts; coclasses like `FileMoniker`, `PointerMoniker`, `ObjrefMoniker`, `Picture_*`, `StdComponentCategoriesMgr`.
- **Dependencies:** MIDL toolchain, base `objidl.idl` semantics.
- **Integration role:** Drives proxy/stub generation and COM class registration metadata.
- **Risks/limitations:** Header hack indicates build-system fragility; duplicated class declarations across IDLs can drift.
- **Study notes:** Map coclass UUIDs here to class factories in `oleproxy.c`.

## `sources/gaming/wine/dlls/ole32/ole32_oleidl.idl`
- **Purpose:** OLEIDL-focused IDL wrapper for proxy/register outputs.
- **Important symbols/config:** Includes `oleidl.idl`; declares `PSFactoryBuffer` coclass.
- **Dependencies:** MIDL-generated proxy infrastructure.
- **Integration role:** Ensures `IPSFactoryBuffer` plumbing is present for OLE interfaces.
- **Risks/limitations:** Minimal file, but duplication of `PSFactoryBuffer` class across IDLs requires consistency.
- **Study notes:** Confirm generated artifacts are consumed by build and class-object routing paths.

## `sources/gaming/wine/dlls/ole32/ole32_unknwn.idl`
- **Purpose:** UNKNWN-side IDL wrapper with same proxy/register intent.
- **Important symbols/config:** Same `#if 0` include hack pattern; `PSFactoryBuffer` coclass declaration.
- **Dependencies:** MIDL + unknwn/base COM definitions.
- **Integration role:** Provides unknown-interface proxy registration context.
- **Risks/limitations:** Hacky include suppression suggests historical circular include issues; maintenance risk if toolchain changes.
- **Study notes:** Compare with `ole32_objidl.idl` to avoid duplicate/conflicting generated outputs.

## `sources/gaming/wine/dlls/ole32/ole32res.rc`
- **Purpose:** OLE32 resource manifest for drag-drop cursors.
- **Important symbols/config:** Defines `CURSOR_NODROP`, `CURSOR_MOVE`, `CURSOR_COPY`, `CURSOR_LINK` resources from `.cur` files under neutral language.
- **Dependencies:** IDs shared with `olestd.h`; loaded in `ole2.c` feedback logic.
- **Integration role:** Provides default drag-drop cursor visuals (`DRAGDROP_S_USEDEFAULTCURSORS` path).
- **Risks/limitations:** Missing/misaligned resource IDs break cursor feedback at runtime.
- **Study notes:** Keep resource IDs synchronized with `olestd.h` constants and `LoadCursorW` calls.

## `sources/gaming/wine/dlls/ole32/oleobj.c`
- **Purpose:** Implementations of `IOleAdviseHolder`, `IDataAdviseHolder`, and `IEnumSTATDATA` helper infrastructure.
- **Important symbols/config:**
  - `EnumSTATDATA` copy/clone logic.
  - `OleAdviseHolderImpl` for rename/save/close sink notification.
  - `DataAdviseHolder` with optional delegate forwarding (`WINE_ADVF_REMOTE`) and connection cookies.
- **Dependencies:** `copy_formatetc` from internal COM utilities, `IAdviseSink`, `IDataObject` DAdvise/DUnadvise.
- **Integration role:** Core advisory notification mechanisms reused by OLE objects/data objects.
- **Risks/limitations:**
  - Realloc results are assigned directly without explicit null-check fallback.
  - Connection arrays indexed by cookie-1; relies on careful bounds/checking.
  - Delegate connect/disconnect sequencing can leave partial remote state on failures.
- **Study notes:** Validate memory/error handling around `HeapReAlloc` and partial `DAdvise` failures in `DataAdviseHolder_OnConnect`.

## `sources/gaming/wine/dlls/ole32/oleproxy.c`
- **Purpose:** Class factory routing for built-in OLE32 COM classes and fallback dispatch.
- **Important symbols/config:** Static `IClassFactory` singletons for monikers, COM category manager, GIT, manual reset event; exports `DllGetClassObject` and `Ole32DllGetClassObject`.
- **Dependencies:** Internal creators (`FileMoniker_CreateInstance`, `ComCat_CreateInstance`, marshal factory helpers), plus fallbacks `OLE32_DllGetClassObject` and `Handler_DllGetClassObject`.
- **Integration role:** Central activation path for known CLSIDs before delegating to handler/proxy subsystems.
- **Risks/limitations:** Hardcoded CLSID switch; any missing mapping yields class-not-available behavior unless fallback covers it.
- **Study notes:** Trace CLSID coverage against IDL coclasses/spec exports to find activation gaps.

## `sources/gaming/wine/dlls/ole32/olestd.h`
- **Purpose:** Internal OLE utility constants/macros.
- **Important symbols/config:** Clipboard format name strings (`CF_EMBEDSOURCE`, etc.), format/tymed validation macros, cursor ID defines used by drag-drop UI.
- **Dependencies:** OLE/COM type constants (`TYMED_*`, `DV_E_FORMATETC`), `OleDuplicateData`.
- **Integration role:** Shared semantic constants bridging clipboard/data-transfer and drag-drop cursor code.
- **Risks/limitations:** Macro-style checks are terse and type-unsafe; legacy `ResultFromScode` usage pattern.
- **Study notes:** Verify clipboard format names align with registration/use points elsewhere (clipboard module).

## `sources/gaming/wine/dlls/ole32/pointermoniker.c`
- **Purpose:** Implements `PointerMoniker` and `ObjrefMoniker` COM objects, including partial moniker behavior and custom `IMarshal`.
- **Important symbols/config:**
  - `PointerMonikerImpl` mostly functional basics (`BindToObject`, equality/hash, compose/reduce helpers, marshal/unmarshal).
  - `ObjrefMonikerImpl` skeleton with many `E_NOTIMPL` methods.
  - Class creation APIs: `CreatePointerMoniker`, `PointerMoniker_CreateInstance`, `CreateObjrefMoniker`, `ObjrefMoniker_CreateInstance`.
- **Dependencies:** Moniker helpers (`is_anti_moniker`, `create_anti_moniker`, `CreateGenericComposite`), COM marshal APIs, `IParseDisplayName`.
- **Integration role:** Provides moniker classes activated via `oleproxy.c` factories and listed in IDL/spec.
- **Risks/limitations:**
  - Large ObjrefMoniker feature surface is stubbed.
  - `unsafe_impl_from_IMoniker` depends on exact vtbl identity (implementation-specific assumption).
  - Marshal paths overwrite internal `pObject` on unmarshal; lifetime/identity semantics rely on correct COM behavior.
- **Study notes:** Prioritize ObjrefMoniker method completion and compare PointerMoniker semantics against Windows for bind/display-name behavior.

