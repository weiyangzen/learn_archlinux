# Research: sources/gaming/wine/dlls/ole32/storage32.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ole32/storage32.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ole32/storage32.c/chunk-27ccfe7b073f-00001-of-00002_research.md` |
| 2 | 262144-288623 | `Docs/researches/chunks/sources/gaming/wine/dlls/ole32/storage32.c/chunk-27ccfe7b073f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-27ccfe7b073f-00001-of-00002`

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

### Chunk 2: `chunk-27ccfe7b073f-00002-of-00002`

## `sources/gaming/wine/dlls/ole32/storage32.c` (chunk `27ccfe7b073f-00002-of-00002`)

### Purpose in this chunk
Implements the OLE 1.0/OLE 2.0 storage-stream conversion tail end:
- OLESTREAM -> IStorage (`OleConvertOLESTREAMToIStorage`)
- IStorage -> OLESTREAM (`OleConvertIStorageToOLESTREAM`)
- Stream helpers for `\1CompObj`, `\2OlePres000`, `\1Ole10Native`, and `\1Ole`
- Convert-flag toggling via `SetConvertStg`
- `OleConvertIStorageToOLESTREAMEx` is present but stubbed (`E_NOTIMPL`)

### Important symbols and configuration
- `OLECONVERT_GetOLE20FromOLE10`: writes OLE data buffer to temp file, opens as storage, copies into destination `IStorage`.
- `OLECONVERT_WriteOLE20ToBuffer`: copies source `IStorage` into temp docfile, reads file bytes into heap buffer.
- `OLECONVERT_CreateCompObjStream`: creates `\1CompObj` from ProgID/CLSID/registry default name; writes binary layout pieces and class ID.
- `OLECONVERT_CreateOlePresStream`: creates `\2OlePres000`; writes fixed header variants plus extents and metafile payload.
- `OLECONVERT_CreateOle10NativeStream`: creates `\1Ole10Native` with `[DWORD size][raw bytes]`.
- `OLECONVERT_GetOLE10ProgID`: reads ProgID from `\1CompObj`, or falls back to `IStorage_Stat` + `ProgIDFromCLSID`.
- `OLECONVERT_GetOle10PresData` / `OLECONVERT_GetOle20PresData`: build two-element `OLECONVERT_OLESTREAM_DATA` output for save path.
- Exported entry points:
  - `OleConvertOLESTREAMToIStorage`
  - `OleConvertIStorageToOLESTREAM`
  - `OleConvertIStorageToOLESTREAMEx` (stub)
  - `SetConvertStg`
- `enum stream_1ole_flags`:
  - `OleStream_LinkedObject = 0x1`
  - `OleStream_Convert = 0x4`

### Dependencies
- COM storage/stream APIs: `IStorage_*`, `IStream_*`, `StgOpenStorage`, `StgCreateDocfile`, `WriteClassStm`.
- Win32 file/temp APIs: `GetTempPathW`, `GetTempFileNameW`, `CreateFileW`, `ReadFile`, `WriteFile`, `DeleteFileW`, `GetFileSize`.
- Registry/progid APIs: `CLSIDFromProgID`, `open_classes_key`, `RegQueryValueA`, `ProgIDFromCLSID`.
- Heap and string utilities: `HeapAlloc/HeapFree`, `strcpy/strlen/memcpy/memset`.

### Integration role
This chunk is the operational bridge between legacy OLESTREAM serialization and compound-file storage, including reconstruction of required side streams (`\1CompObj`, `\2OlePres000`, `\1Ole`). It is central to interop with old OLE1 data while still supporting OLE2 structured storage expectations.

### Risks and weak spots visible here
- Temp-file conversion path is disk-based and lightly checked; several `ReadFile/WriteFile` results are not validated strictly.
- Multiple `strcpy` calls into fixed-size struct fields risk overflow if incoming strings exceed expected bounds.
- `GetFileSize` + single allocation/read has no large-file guarding.
- Several functions overwrite `hRes` repeatedly without consolidating per-write failures.
- Binary layout uses hardcoded headers and assumptions (noted by existing TODO comments), making compatibility fragile.
- `OleConvertIStorageToOLESTREAMEx` is unimplemented, so callers needing Ex semantics get `E_NOTIMPL`.

### Study notes
- Cross-read earlier definitions of `OLECONVERT_OLESTREAM_DATA`, `OLECONVERT_ISTORAGE_COMPOBJ`, `OLECONVERT_ISTORAGE_OLEPRES`, `STORAGE_magic`, and `OLECONVERT_LoadOLE10/SaveOLE10` to confirm exact wire format.
- Compare behavior with native Windows for edge cases:
  - missing `\1CompObj`
  - malformed `\2OlePres000`
  - large/invalid native payloads
  - convert-bit handling in `\1Ole` stream header.
