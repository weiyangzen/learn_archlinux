# Research: sources/gaming/wine/dlls/ole32/defaulthandler.c

Source group: `group-019288-030a18ab8d7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ole32/datacache.c`

- **Purpose**: Implements Wine’s OLE2 data cache object (`CreateDataCache`) for offline/render-time presentation data of embedded objects, with multi-interface COM surface (`IDataObject`, `IPersistStorage`, `IViewObject2`, `IOleCache2`, `IOleCacheControl`, internal `IAdviseSink`).
- **Important symbols/config**:
  - `DataCache`, `DataCacheEntry`, `PresentationDataHeader`.
  - Stream naming conventions: `\002OlePresNNN` and `CONTENTS`; sentinel stream ids `STREAM_NUMBER_NOT_SET`, `STREAM_NUMBER_CONTENTS`.
  - Format helpers and conversions: `check_valid_formatetc`, `tymed_from_cf`, bitmap/meta/emf synthesize paths.
- **Dependencies**: OLE/COM APIs (`IStorage`, `IStream`, `IDataObject`, `IAdviseSink`, `IOleCache*`), GDI (`StretchDIBits`, metafile APIs), Wine internals (`list.h`, `copy_formatetc`, `EnumSTATDATA_Construct`).
- **Integration role**: Core persistence/render cache used by the default handler; supports lazy-load of presentation streams, cache update from running object via advise/DAdvise, and save back to compound storage.
- **Risks/limitations**:
  - Many partial/stubbed behaviors (`GetDataHere`, advise sink callbacks, some formats).
  - Explicit FIXME notes around `DVTARGETDEVICE` serialization/comparison and unknown presentation header fields.
  - Format-specific parsing/synthesis has fragile assumptions for malformed streams.
  - `OnRun` stores `running_object` without AddRef by design; lifecycle coupling is delicate.
- **Study notes**: Track lifecycle across `DataCache_Load`/`Save`/`DiscardCache`; understand static picture CLSID fast path (`create_automatic_entry`) and format fallback logic in `UpdateCache` (DIB↔BITMAP, EMF↔MFPICT).

---

### FILE: `sources/gaming/wine/dlls/ole32/dcom.idl`

- **Purpose**: IDL contract for DCOM remoting interfaces and RPC endpoints used by OLE32 proxy/stub generation.
- **Important symbols/config**:
  - `IRemUnknown`, `IRemUnknown2` (remote QI/AddRef/Release semantics).
  - `IOXIDResolver` (`ResolveOxid`, `SimplePing`, `ComplexPing`, `ResolveOxid2`).
  - `IRemoteActivation::RemoteActivation`; `MODE_GET_CLASS_OBJECT`.
  - `PSFactoryBuffer` coclass declaration for proxy/stub factory.
  - `#pragma makedep proxy` / `register` for build registration artifacts.
- **Dependencies**: `wine/orpc.idl` types (`IPID`, `STDOBJREF`, `MInterfacePointer`, `ORPCTHIS/THAT`, `DUALSTRINGARRAY`, `COMVERSION`, etc.), RPC `handle_t`.
- **Integration role**: Defines wire-level signatures for COM distributed activation, endpoint resolution, pinging, and lifetime/ref management.
- **Risks/limitations**:
  - ABI-sensitive; any signature drift breaks interop.
  - Uses complex pointer/array attributes (`size_is`, `unique`, `ref`) that are easy to mis-marshal.
- **Study notes**: Good anchor when mapping Wine COM remoting code to MS-DCOM behavior; correlate each method with runtime implementations in RPC server/client modules.

---

### FILE: `sources/gaming/wine/dlls/ole32/defaulthandler.c`

- **Purpose**: Implements OLE default embedding handler (`OleCreateEmbeddingHelper`, `OleCreateDefaultHandler`) that fronts embedded objects and delegates to a running server when available.
- **Important symbols/config**:
  - `DefaultHandler` with interfaces: `IOleObject`, `IDataObject`, `IRunnableObject`, `IPersistStorage`, internal `IAdviseSink`, non-delegating `IUnknown`.
  - State enums: `storage_state_*`, `object_state_*`; call guard `in_call` with deferred close path.
  - Aggregated data cache references: `dataCache`, `dataCache_PersistStg`.
  - Flags: `EMBDHLP_INPROC_SERVER`, `EMBDHLP_DELAYCREATE`, handler vs inproc-server mode.
- **Dependencies**: OLE runtime (`CoCreateInstance`, `IOleAdviseHolder`, `IDataAdviseHolder`, registry helpers `OleReg*`), storage helper `STORAGE_CreateOleStream`, and the data cache implementation.
- **Integration role**: Central coordination layer between container, persisted cache, and live server object; mediates run/stop, advise propagation, persistence fan-out (cache + delegate), and fallback behavior when server is not running.
- **Risks/limitations**:
  - Multiple FIXME/semi-stub areas (`Run` behavior, advise callbacks, several methods returning `E_NOTIMPL`/limited behavior).
  - Lifetime complexity from aggregation and manual balancing AddRef/Release around `dataCache_PersistStg`.
  - Link object support in `\1Ole` stream is noted but largely unimplemented.
- **Study notes**: Follow `Run`/`Stop` and `IPersistStorage_*` methods first; they define most cross-component behavior and shutdown safety (`object_state_deferred_close`).

---

### FILE: `sources/gaming/wine/dlls/ole32/dictionary.c`

- **Purpose**: Small generic dictionary/map implementation using singly linked list entries.
- **Important symbols/config**:
  - `struct dictionary`, `struct dictionary_entry`.
  - Callback types consumed from header: `comparefunc`, `destroyfunc`, `enumeratefunc`.
  - Internal lookup helper: `dictionary_find_internal`.
- **Dependencies**: Win32 heap APIs (`HeapAlloc/HeapFree`), assertions, callback contracts from `dictionary.h`.
- **Integration role**: Utility container for OLE32 subsystems needing simple key/value storage without external dependencies.
- **Risks/limitations**:
  - O(n) operations; explicit FIXME suggests skip-list would be faster.
  - Not thread-safe.
  - `dictionary_find` traces `*value` even when not found (diagnostic caveat).
- **Study notes**: Behavior on key replacement is important: old entry’s destroy callback is invoked before overwrite.

---

### FILE: `sources/gaming/wine/dlls/ole32/dictionary.h`

- **Purpose**: Public interface for the linked-list dictionary utility.
- **Important symbols/config**:
  - Opaque `struct dictionary`.
  - Function pointer contracts for compare/destroy/enumerate callbacks.
  - API surface: create/destroy/insert/find/remove/enumerate/count.
- **Dependencies**: `windef.h`, `winbase.h` for Win types (`BOOL`, `UINT`).
- **Integration role**: Shared lightweight map abstraction across `ole32` internals.
- **Risks/limitations**:
  - Header documents assumptions (non-thread-safe, caller-managed key/value semantics); misuse can cause ownership bugs.
- **Study notes**: Callback `extra` parameter is a key extension point for custom compare/cleanup behavior.

---

### FILE: `sources/gaming/wine/dlls/ole32/drag_copy.cur`

- **Purpose**: Binary cursor resource for “drag copy” pointer visuals, likely multi-size/color-depth variants.
- **Important symbols/config**:
  - Contains `.cur` directory + image payloads (not human-readable in this view).
  - Name indicates copy-operation cursor theme.
- **Dependencies**: Loaded by Win32 cursor/resource paths in OLE/drag-drop UI flows.
- **Integration role**: Runtime UI asset used during drag-and-drop copy feedback.
- **Risks/limitations**:
  - Binary-only diff is hard to review; provenance should be tracked via source artwork (`drag_copy.svg`).
  - Potential mismatch risk between hotspot metadata and expected UX if regenerated incorrectly.
- **Study notes**: Treat as generated artifact; verify against SVG source and cursor hotspot IDs when updating.

---

### FILE: `sources/gaming/wine/dlls/ole32/drag_copy.svg`

- **Purpose**: Editable source artwork for drag-copy cursors with multiple target sizes and hotspot markers.
- **Important symbols/config**:
  - Metadata from Inkscape; explicit IDs like `hotspot:64/48/32` and `cursor:64-32`, `cursor:48-32`, `cursor:32-32`.
  - Contains vector groups plus embedded base64 PNG images (`cursor:64-1`, etc.) for additional variants.
- **Dependencies**: Inkscape/export workflow; downstream conversion to `.cur`.
- **Integration role**: Authoritative design source backing generated cursor resources.
- **Risks/limitations**:
  - Mixed vector + embedded raster data increases maintenance complexity.
  - Tool-version-specific attributes may create noisy diffs.
- **Study notes**: Preserve ID naming conventions; build tooling likely relies on these markers for slicing and hotspot placement.

---

### FILE: `sources/gaming/wine/dlls/ole32/drag_link.cur`

- **Purpose**: Binary cursor resource for “drag link” feedback visuals (parallel to drag-copy asset).
- **Important symbols/config**:
  - Multi-image `.cur` payload implied by header structure.
- **Dependencies**: Drag-drop UI cursor loading path.
- **Integration role**: Visual indicator for link-style drag operations.
- **Risks/limitations**:
  - Same binary-review limitations as `drag_copy.cur`.
  - Consistency risk if not regenerated from matching source artwork/workflow.
- **Study notes**: Pair analysis/update with corresponding editable source (not included in this item) and verify hotspots/sizes across DPI variants.

