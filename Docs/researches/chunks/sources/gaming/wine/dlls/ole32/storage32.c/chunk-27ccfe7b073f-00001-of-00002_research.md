## CHUNK Research Notes: `sources/gaming/wine/dlls/ole32/storage32.c` (bytes `0-262144`)

### Purpose
This chunk implements most of Wine’s OLE Compound File (`IStorage`) engine: directory tree management, stream/block allocation, transaction wrappers, locking, and top-level `Stg*` entrypoints (`StgCreateDocfile`, `StgOpenStorage`, `StgCreateStorageEx`, etc.). It also includes OLE stream helpers (`OleLoadFromStream`, `OleSaveToStream`, `WriteFmtUserTypeStg`, part of OLE1 conversion).

### Important symbols and configuration
- Core object layers:
  - `StorageBaseImpl`: common `IStorage` behavior and virtual backend hooks.
  - `StorageImpl`: real docfile backend over `ILockBytes`/file.
  - `StorageInternalImpl`: child storage proxy delegating to parent backend.
  - `TransactedSnapshotImpl` and `TransactedSharedImpl`: two transacted models.
- Stream chain abstractions:
  - `BlockChainStream` for big-block streams.
  - `SmallBlockChainStream` for mini-stream data.
- Directory and tree helpers:
  - `findElement`, `findTreeParent`, `insertIntoTree`, `removeFromTree`.
  - `IEnumSTATSTGImpl` enumerates children via tree-order name traversal.
- STGM parsing/validation:
  - `validateSTGM`, `GetShareModeFromSTGM`, `GetAccessModeFromSTGM`, `GetCreationModeFromSTGM`.
- File format/header:
  - Magic signatures `STORAGE_magic` / `STORAGE_oldmagic`.
  - Header load/save in `StorageImpl_LoadFileHeader` / `StorageImpl_SaveFileHeader`.
  - Enforces expected sector/small-block parameters (512/4096 model constraints).
- Locking/concurrency:
  - Range-lock orchestration via `StorageImpl_GrabLocks`, `StorageImpl_LockRegionSync`, transaction lock helpers.
- Public API surface included here:
  - `StgCreateDocfile`, `StgCreateStorageEx`, `StgOpenStorageEx`, `StgOpenStorage`,
    `StgCreateDocfileOnILockBytes`, `StgOpenStorageOnILockBytes`, `StgSetTimes`.

### Dependencies
- COM/OLE interfaces: `IStorage`, `IStream`, `IEnumSTATSTG`, `IPropertySetStorage`, `IDirectWriterLock`, `ILockBytes`.
- Wine internals:
  - `storage32.h` (layout/constants/types like `DirEntry`, block markers, lock ranges).
  - `compobj_private.h`, `wine/debug.h`, list macros, endian helpers.
- Windows APIs: file I/O (`CreateFileW`), locking (`ILockBytes_LockRegion`), clipboard/progid helpers, memory allocators (`HeapAlloc`, `CoTaskMemAlloc`), GUID/class stream helpers.

### Integration role
This file is the foundational implementation behind structured storage behavior used by OLE embedding/linking and any component that opens/creates compound files in Wine. Higher-level COM/OLE code depends on this for persistence, transactional commit/revert semantics, and stream/tree traversal.

### Risks and notable gaps
- Explicit stubs / partial behavior:
  - `IDirectWriterLock` methods mostly `E_NOTIMPL`.
  - `MoveElementTo` stub.
  - `SetElementTimes` stub-like (`FIXME`, returns `S_OK`).
  - `StorageBaseImpl_Revert` non-transacted path is trivial (`S_OK`).
- Complex commit logic:
  - Transacted commit does copy-and-switch trees; robust but expensive and failure-sensitive.
- Locking complexity:
  - Many range-lock paths and compatibility shortcuts; high regression risk under multi-process contention.
- Possible compatibility quirks:
  - Some header/read faults map to non-obvious HRESULTs (e.g., short reads yielding `STG_E_FILEALREADYEXISTS` in places).
- Manual memory/cache management:
  - Multiple caches and ownership transitions (`blockChainCache`, transacted entry arrays) increase subtle corruption/leak risk if future edits are careless.

### Study notes (for next chunk/review)
- Continue into chunk 2 for:
  - Remaining OLE1 conversion functions (`OLECONVERT_SaveOLE10` is cut mid-function).
  - Any final constructors/destructors or API exports not visible yet.
- Good tracing anchors:
  - Open/create path: `StgOpenStorage`/`Storage_Construct`/`StorageImpl_Refresh`.
  - Stream I/O path: `StorageBaseImpl_OpenStream` → `StorageImpl_StreamReadAt/WriteAt` → block chain functions.
  - Transacted path: `Storage_ConstructTransacted` → `TransactedSnapshotImpl_Commit` / `TransactedSharedImpl_Commit`.
