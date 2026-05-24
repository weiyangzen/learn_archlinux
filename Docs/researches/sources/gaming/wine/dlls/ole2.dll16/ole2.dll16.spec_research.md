# Research: sources/gaming/wine/dlls/ole2.dll16/ole2.dll16.spec

Source group: `group-019281-969269cc8128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ole2.dll16/Makefile.in`
- **Purpose**: Build script for Wine’s 16-bit `ole2.dll16` shim module.
- **Key configuration**:
  - `MODULE = ole2.dll16`
  - `IMPORTS = uuid ole32 user32 gdi32`
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ole32.dll` (16-bit build, tied to `ole32.dll` as main module context).
  - `SOURCES = memlockbytes.c, ole2.c`
- **Dependencies**: Relies on UUID/COM identity (`uuid`), core OLE32 behavior, and user/gdi APIs for icon/metafile paths.
- **Integration role**: Declares this DLL as a compatibility bridge layer rather than full standalone OLE implementation.
- **Risks**: Any ABI mismatch between 16-bit exports and 32-bit backing module (`ole32.dll`) will break interop at runtime.
- **Study notes**: This file indicates scope quickly: only two C units implement all non-stub behavior.

### `sources/gaming/wine/dlls/ole2.dll16/ifs.h`
- **Purpose**: Defines 16-bit-flavored OLE/COM interface types (`ILockBytes16`, `IStream16`, `IStorage16`) and related structs.
- **Important symbols**:
  - `OLECHAR16`, `LPOLESTR16`, `LPCOLESTR16` mapped to ANSI char pointers.
  - `STDMETHOD16CALLTYPE __cdecl` and `STDMETHOD16*` macros define 16-bit vtable signatures.
  - `STATSTG16` struct mirrors storage metadata for 16-bit callers.
- **Dependencies**: Pulls from `windef.h`, `winbase.h`, `objbase.h`; extends standard COM model with segmented/legacy calling expectations.
- **Integration role**: Contract header used by both implementation (`memlockbytes.c`, `ole2.c`) and WOW callback bridges.
- **Risks**:
  - Mixed use of 16-bit and 32-bit types (`STATSTG16` exists, but some methods still take `STATSTG*`) can cause subtle layout/interop bugs.
  - ANSI-based `LPOLESTR16` may diverge from Unicode assumptions in modern OLE paths.
- **Study notes**: Treat this as ABI-critical; small signature changes cascade into callback and spec export breakage.

### `sources/gaming/wine/dlls/ole2.dll16/memlockbytes.c`
- **Purpose**: Implements a 16-bit `ILockBytes` over `HGLOBAL16` (`HGLOBALLockBytesImpl16`).
- **Important symbols/logic**:
  - `HGLOBALLockBytesImpl16` stores interface, refcount, backing handle, `deleteOnRelease`, and cached size.
  - Constructor dynamically populates vtable using `GetProcAddress16` then `MapLS` (segmented pointer exposure).
  - Core methods: `ReadAt`, `WriteAt`, `SetSize`, `Stat`, plus COM lifetime (`QueryInterface/AddRef/Release`).
  - Exported factory: `CreateILockBytesOnHGlobal16`.
- **Dependencies**: 16-bit memory APIs (`GlobalAlloc16/Lock16/ReAlloc16/Free16`), WOW pointer mapping (`MapLS/MapSL`), COM GUIDs/IIDs.
- **Integration role**: One of the few concrete functional components in this DLL; enables storage-like byte container behavior for legacy OLE callers.
- **Risks**:
  - Uses low-part size math (`ULARGE_INTEGER.u.LowPart`) only; no true >4GB handling.
  - `ReadAt` returns `STG_E_READFAULT` on short read (including EOF cases) which may differ from expected partial-read semantics.
  - Minimal argument validation (e.g., `pv` null checks absent in read/write paths).
- **Study notes**: Good reference for Wine’s 16<->flat memory bridging pattern and COM vtable export indirection.

### `sources/gaming/wine/dlls/ole2.dll16/ole2.c`
- **Purpose**: 16-bit OLE2 entrypoint layer; mostly forwards to 32-bit OLE where possible, with many stubs.
- **Important symbols/flows**:
  - Pass-throughs: `OleBuildVersion16`, `OleInitialize16`, `OleUninitialize16`, `OleFlushClipboard16`.
  - `OleMetafilePictFromIconAndLabel16`: converts 16-bit icon + ANSI strings to 32-bit call, then repackages into `METAFILEPICT16`.
  - `ReadClassStg16` / `ReadClassStm16`: invoke 16-bit interface methods via `WOWCallback16Ex` and segmented vtable addresses (`GET_SEGPTR_METHOD_ADDR`).
  - Many APIs return `E_NOTIMPL`/stub (`DllGetClassObject16`, moniker creation, clipboard get, conversion helpers, etc.).
- **Dependencies**: `ole2`, `wownt32`, 16-bit Wine headers (`winbase16`, `wingdi16`, `winuser16`), COM/storage interfaces from `ifs.h`.
- **Integration role**: Compatibility facade for legacy binaries, with selective functional islands (class ID read, metafile pict conversion).
- **Risks**:
  - Stubbed APIs sometimes return success (`RegisterDragDrop16`, `RevokeDragDrop16`, `OleSetClipboard16`, `OleIsCurrentClipboard16`) without behavior, risking silent app misbehavior.
  - Callback bridge correctness depends on exact segmented pointer/vtable layout.
  - Memory/resource handling in icon/metafile conversion is complex and error-prone if upstream assumptions differ.
- **Study notes**: Prioritize auditing “stub returns success” functions; they are high regression risk for app logic.

### `sources/gaming/wine/dlls/ole2.dll16/ole2.dll16.spec`
- **Purpose**: Export table/specification for `ole2.dll16`, defining ordinals, calling conventions, and symbol bindings.
- **Important configuration**:
  - Maps implemented wrappers (`OleInitialize16`, `ReadClassStg16`, `CreateILockBytesOnHGlobal16`, etc.).
  - Large number of `stub` exports preserve ABI surface expected by 16-bit clients.
  - Ordinals `500-509` expose `HGLOBALLockBytesImpl16_*` methods for vtable binding by name.
  - Includes IID variable exports (`120+`) for COM identity compatibility.
- **Dependencies**: Must stay consistent with implementations in `ole2.c`/`memlockbytes.c` and 16-bit caller expectations.
- **Integration role**: ABI contract file; loader/runtime resolution depends on these exact entries.
- **Risks**:
  - Wrong calling convention/arg type in spec causes hard crashes or stack corruption.
  - Stub-heavy coverage can satisfy import resolution but fail feature behavior at runtime.
- **Study notes**: Compare spec-to-code coverage when debugging missing behavior; ordinals often matter more than names in legacy apps.

