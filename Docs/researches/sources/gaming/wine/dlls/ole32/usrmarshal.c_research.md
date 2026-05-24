# Research: sources/gaming/wine/dlls/ole32/usrmarshal.c

Source group: `group-019291-270cbdf916c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ole32/stg_prop.c`

- **Purpose:** Implements OLE property set storage on top of compound-file streams (`IPropertyStorage`, `IPropertySetStorage`), including parsing/serializing property-set binary format and exposing COM APIs.
- **Important symbols/configuration:**  
  `PropertyStorage_impl`, `PROPERTYSETHEADER` / `FORMATIDOFFSET` / `PROPERTYSECTIONHEADER` / `PROPERTYIDOFFSET`; codepage constants (`CP_UNICODE`), format/version flags, `PROPSETFLAG_*`, PID special cases (`PID_CODEPAGE`, `PID_LOCALE`, `PID_DICTIONARY`, `PID_BEHAVIOR`), `ALIGNED_LENGTH`.
- **Core mechanics:**  
  Uses three dictionaries (`name_to_propid`, `propid_to_name`, `propid_to_prop`) as canonical in-memory state; `ReadFromStream()` builds state from on-disk stream; `WriteToStream()` re-emits full section with header/offset tables; `dirty` + `Commit`/`Revert` control persistence.
- **Dependencies:**  
  `storage32.h` stream/storage abstractions, Wine `dictionary` container, OLE automation (`PROPVARIANT`, `PropVariantCopy/Clear`, `SysAllocString*`), Windows NLS conversion APIs.
- **Integration role:**  
  Called by storage layer when creating/opening/deleting property sets (`FmtIdToPropStgName`, `IStorage_Create/OpenStream`), and exported helpers (`StgCreatePropStg`, `StgOpenPropStg`, `StgConvertPropertyToVariant`).
- **Risks / gaps:**  
  File header TODOs are material: max property-set size not enforced, malformed files may overrun logic, Mac-origin string handling incomplete, partial PROPVARIANT coverage, user-defined DocSummary section unsupported. Multiple `FIXME`/`E_NOTIMPL` paths remain (enum clone/skip, set times, variant->property conversion). Parsing/writing has many manual offset/alignment steps, high bug surface.
- **Study notes:**  
  Trace one round-trip (`WriteMultiple` -> `Commit` -> `ReadFromStream`) and verify PID/codepage/locale behavior; pay extra attention to vector/scalar unmarshalling and dictionary encoding rules.

---

## FILE: `sources/gaming/wine/dlls/ole32/stg_stream.c`

- **Purpose:** `IStream` implementation for streams inside compound storage entries.
- **Important symbols/configuration:**  
  `StgStreamImpl` (from `storage32.h`), vtable methods for `Read/Write/Seek/SetSize/CopyTo/Stat/Clone`; access checks via `STGM_ACCESS_MODE`.
- **Core mechanics:**  
  Delegates all real I/O to `StorageBaseImpl_*` virtual methods (`StreamReadAt`, `StreamWriteAt`, `StreamSetSize`, `ReadDirEntry`, `Flush`). Maintains per-stream cursor in `currentPosition`.
- **Dependencies:**  
  `storage32.h` interfaces/structs; parent storage object state and directory entry metadata.
- **Integration role:**  
  Bridge between COM `IStream` clients and storage backend implementations (file/transacted modes share this façade).
- **Risks / gaps:**  
  `LockRegion/UnlockRegion` unimplemented; `Revert` is effectively no-op; error propagation in `CopyTo` is simplistic (compares bytes, not full HRESULT handling). Lifetime is compatibility-driven (stream does not hold storage ref), so `parentStorage` invalidation/revert paths are critical.
- **Study notes:**  
  Validate behavior around `STG_E_REVERTED`, clone semantics, and flushing frequency on writes for performance/correctness tradeoffs.

---

## FILE: `sources/gaming/wine/dlls/ole32/storage32.h`

- **Purpose:** Central internal contract for Wine’s compound-storage subsystem: on-disk constants, core structs, virtual backend API, and utility prototypes.
- **Important symbols/configuration:**  
  CFB header/directory offsets (`OFFSET_*`), block sentinels (`BLOCK_*`), directory constants, `STGM_*` helpers, `StorageBaseImpl` + `StorageImpl` + `StgStreamImpl`, `StorageBaseImplVtbl` dispatch surface.
- **Dependencies:**  
  Win32/OLE base headers plus Wine list utilities; used by most `ole32` storage implementation units.
- **Integration role:**  
  Defines shared ABI between high-level COM objects (`IStorage`, `IStream`, `IPropertySetStorage`) and backend implementations (directory/block-chain/file-lock logic).
- **Risks / gaps:**  
  Several values are hard-coded/heuristic (e.g., small-block threshold comment, range-lock map guessed from testing). Any divergence from Windows behavior here propagates broadly.
- **Study notes:**  
  Treat this as the map of the subsystem: follow each `StorageBaseImpl_*` wrapper to concrete backend implementations to understand actual persistence and locking semantics.

---

## FILE: `sources/gaming/wine/dlls/ole32/usrmarshal.c`

- **Purpose:** User-marshalling and proxy/stub glue for OLE/COM RPC types (metafiles, `STGMEDIUM`, `SNB`, and many `call_as` interface methods).
- **Important symbols/configuration:**  
  Alignment macros (`ALIGNED_*`), `USER_MARSHAL_PTR_PREFIX`, `debugstr_user_flags`; `*_UserSize/Marshal/Unmarshal/Free` families for `HMETAFILE`, `HENHMETAFILE`, `HMETAFILEPICT`, `STGMEDIUM`, `SNB`; many `I*_*_Proxy/Stub` wrappers.
- **Dependencies:**  
  RPC runtime (`rpcproxy.h`), OLE/COM interfaces, GDI handle serialization APIs (`GetMetaFileBitsEx`, `SetEnhMetaFileBits`, etc.), memory ownership via `CoTaskMem`/`GlobalAlloc`.
- **Integration role:**  
  Ensures cross-process/apartment transport matches NDR expectations while preserving COM semantics (including `pUnkForRelease` behavior).
- **Risks / gaps:**  
  Large surface of `FIXME` / `E_NOTIMPL` stubs for interface methods; malformed wire data paths raise RPC exceptions; manual buffer arithmetic/alignment is fragile and security-sensitive; ownership semantics differ by `MSHCTX_INPROC` vs remote and can leak/double-free if mismatched.
- **Study notes:**  
  Focus first on `STGMEDIUM_*` and `HMETAFILEPICT_*` flows, since they combine nested marshalling, pointer tags, and custom lifetime rules.

