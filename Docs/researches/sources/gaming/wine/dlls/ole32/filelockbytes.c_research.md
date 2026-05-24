# Research: sources/gaming/wine/dlls/ole32/filelockbytes.c

Source group: `group-019289-3e5fc4bd470b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ole32/drag_link.svg`
- **Purpose:** Source artwork for drag-and-drop “link” cursor variants.
- **Important symbols/config:** `hotspot:*` rect IDs, `cursor:64-32` / `48-32` / `32-32` vector regions, plus embedded raster fallbacks `cursor:64-1` / `48-1` / `32-1` (base64 PNG).
- **Dependencies:** SVG consumers that rely on Wine’s cursor ID naming convention; Inkscape-authored metadata.
- **Integration role:** Design-time source likely paired with generated `.cur` assets for runtime cursor display.
- **Risks / study notes:** Keep ID schema exact when editing; mismatch between vector layers and embedded PNGs can cause inconsistent size-specific appearance.

## FILE: `sources/gaming/wine/dlls/ole32/drag_move.cur`
- **Purpose:** Binary Windows cursor resource for drag “move” feedback.
- **Important symbols/config:** Binary CUR container (multi-image, multi-size payload; not human-maintainable textually).
- **Dependencies:** Windows/Wine cursor loader (`LoadCursor`-style runtime paths).
- **Integration role:** Runtime-ready asset corresponding to drag-move UX state.
- **Risks / study notes:** Opaque diffs and hard merge conflict resolution; should typically be regenerated from source SVG/tooling instead of hand-edited.

## FILE: `sources/gaming/wine/dlls/ole32/drag_move.svg`
- **Purpose:** Source SVG for drag “move” cursor.
- **Important symbols/config:** Same hotspot/cursor-region ID pattern as `drag_link.svg`; embedded PNG variants for 64/48/32.
- **Dependencies:** Wine cursor asset pipeline conventions.
- **Integration role:** Editable master source for visual cursor generation.
- **Risks / study notes:** Structural duplication across size groups means small edits must be propagated carefully to avoid per-size drift.

## FILE: `sources/gaming/wine/dlls/ole32/filelockbytes.c`
- **Purpose:** File-backed COM `ILockBytes` implementation.
- **Important symbols/config:** `FileLockBytesImpl`, `GetProtectMode()`, `FileLockBytesImpl_*` vtable methods, `grfLocksSupported` includes `LOCK_EXCLUSIVE|LOCK_ONLYONCE|WINE_LOCK_READ`.
- **Dependencies:** Win32 file APIs (`ReadFile`, `WriteFile`, `SetFilePointerEx`, `LockFileEx`, `UnlockFileEx`), COM/OLE types (`ILockBytes`, `STATSTG`), Wine `storage32.h`.
- **Integration role:** Storage substrate used by OLE structured storage paths requiring byte-addressable persistence over files.
- **Risks / study notes:** `SetSize()` ignores `SetEndOfFile` failure; `Flush()` is a no-op; some `Stat` fields intentionally left unset; read/write loops treat short read as fault (strict semantics).

## FILE: `sources/gaming/wine/dlls/ole32/filemoniker.c`
- **Purpose:** COM File Moniker implementation (`IMoniker`, `IPersistStream`, `IROTData`) and file display-name parsing helpers.
- **Important symbols/config:** `FileMonikerImpl`, `FileMonikerImpl_DecomposePath()`, `CreateFileMoniker()`, `FileMoniker_CreateFromDisplayName()`, custom marshalling via `MonikerMarshal_Create`.
- **Dependencies:** ROT (`IBindCtx`, `IRunningObjectTable`), stream persistence (`IStream`), class activation (`GetClassFile`, `IPersistFile`, `IClassFactory`), path conversion APIs.
- **Integration role:** Core name-binding component for file-based object activation, ROT identity/comparison, and moniker composition/reduction.
- **Risks / study notes:** Complex legacy stream format handling; partial/`FIXME` paths (notably class activator path); multiple manual alloc/free branches increase error-path fragility.

## FILE: `sources/gaming/wine/dlls/ole32/ftmarshal.c`
- **Purpose:** Class factory for free-threaded marshaler creation.
- **Important symbols/config:** Static `FTMarshalCFVtbl`; `FTMarshalCF_CreateInstance()` calls `CoCreateFreeThreadedMarshaler`.
- **Dependencies:** COM class-factory interfaces and OLE marshalling APIs.
- **Integration role:** Exposes FTM class object used by COM components needing apartment-neutral marshalling support.
- **Risks / study notes:** `LockServer()` is stubbed; static non-heap class factory uses fixed AddRef/Release semantics.

## FILE: `sources/gaming/wine/dlls/ole32/git.c`
- **Purpose:** `StdGlobalInterfaceTable` (GIT) implementation for cross-apartment interface cookies.
- **Important symbols/config:** `StdGITEntry`, singleton `std_git`, `git_section` lock, methods `RegisterInterfaceInGlobal`, `RevokeInterfaceFromGlobal`, `GetInterfaceFromGlobal`; cookies start at `0xf100`.
- **Dependencies:** COM marshal/unmarshal functions (`CoMarshalInterface`, `CoUnmarshalInterface`, `CoReleaseMarshalData`), in-memory streams, Wine list utilities.
- **Integration role:** Process-wide shared interface registry for deferred retrieval in correct apartment context.
- **Risks / study notes:** Cookie wraparound/long-run behavior not handled; API argument validation is uneven (e.g., cookie out-params not consistently guarded).

## FILE: `sources/gaming/wine/dlls/ole32/irot.idl`
- **Purpose:** Build-time IDL forwarding shim.
- **Important symbols/config:** `#pragma makedep header`; includes `wine/irot.idl`.
- **Dependencies:** Wine IDL generation toolchain.
- **Integration role:** Ensures local ole32 build consumes canonical `irot` interface definitions.
- **Risks / study notes:** Minimal logic; breakage risk is mainly include-path or IDL drift in upstream definition.

## FILE: `sources/gaming/wine/dlls/ole32/itemmoniker.c`
- **Purpose:** COM Item Moniker implementation (`IMoniker`, `IPersistStream`, `IROTData`) for item-in-container naming.
- **Important symbols/config:** `ItemMonikerImpl`, `container_lock` helper (locks `IOleItemContainer` via bind context), string-record load/save helpers, moniker vtables.
- **Dependencies:** `IOleItemContainer`, ROT/bind context interfaces, stream persistence, custom moniker marshaler.
- **Integration role:** Supports binding to embedded/named items inside container objects and parsing subordinate display names.
- **Risks / study notes:** Save/load format compatibility is sensitive; container lock lifecycle correctness is critical to avoid premature unlock; some operations intentionally return not-bindable/not-impl per COM semantics.

## FILE: `sources/gaming/wine/dlls/ole32/marshal.c`
- **Purpose:** Standard marshaler class-factory shim.
- **Important symbols/config:** `StdMarshalCF_CreateInstance()` routes only `IID_IUnknown` / `IID_IMarshal` to `InternalCoStdMarshalObject`.
- **Dependencies:** Internal COM marshalling implementation (`InternalCoStdMarshalObject`), class factory contract.
- **Integration role:** Entry point for standard COM marshaller activation inside ole32.
- **Risks / study notes:** Narrow interface support by design; unsupported IID path logs `FIXME` and returns `E_NOINTERFACE`.

## FILE: `sources/gaming/wine/dlls/ole32/moniker.c`
- **Purpose:** Core moniker infrastructure: Running Object Table (ROT), display-name parsing, class-file resolution, moniker enumeration, and shared moniker marshaler.
- **Important symbols/config:** `RunningObjectTableImpl`, `rot_entry`, `get_moniker_comparison_data()`, `reduce_moniker()`, `MkParseDisplayName()`, `GetClassFile()`, `EnumMonikerImpl`, `MonikerMarshal`.
- **Dependencies:** Internal irot RPC-like exports (`InternalIrot*`), COM marshal APIs, storage APIs (`Stg*`), registry lookup, path helpers (`PathCchFindExtension`).
- **Integration role:** Central binding/runtime naming subsystem used by multiple moniker types and ROT clients.
- **Risks / study notes:** Mixed local-cache + SCM/internal-irot paths are subtle; heavy manual memory management; behavior compatibility with Windows parsing/ROT edge cases is key.

## FILE: `sources/gaming/wine/dlls/ole32/moniker.h`
- **Purpose:** Shared declarations for moniker classes/utilities in ole32.
- **Important symbols/config:** CLSID definitions for moniker classes; factory/create function prototypes; anti-moniker helpers; moniker marshal factory.
- **Dependencies:** OLE GUID/macros and implementations in corresponding `.c` units.
- **Integration role:** Contract surface linking moniker modules and class-factory registration code.
- **Risks / study notes:** Header/implementation mismatch can break COM class registration or cross-module linkage.

## FILE: `sources/gaming/wine/dlls/ole32/nodrop.cur`
- **Purpose:** Binary cursor resource for “no drop” drag feedback.
- **Important symbols/config:** Multi-image CUR payload (runtime cursor bitmaps/masks).
- **Dependencies:** Cursor loader/resource plumbing in Wine/Win32.
- **Integration role:** User-facing forbidden-drop pointer state during OLE drag/drop.
- **Risks / study notes:** Binary-only maintenance; easier and safer to regenerate from SVG source.

## FILE: `sources/gaming/wine/dlls/ole32/nodrop.svg`
- **Purpose:** Source SVG for “no drop” cursor artwork with red prohibition overlay.
- **Important symbols/config:** Expected hotspot/cursor IDs plus embedded PNG fallbacks for 64/48/32.
- **Dependencies:** Same cursor asset naming conventions as other drag cursor SVGs.
- **Integration role:** Editable design source backing generated `nodrop.cur`.
- **Risks / study notes:** Contains a likely ID typo `hotspot;32` (semicolon) vs expected `hotspot:32`; this can break 32px hotspot extraction depending on tooling/parser strictness.

