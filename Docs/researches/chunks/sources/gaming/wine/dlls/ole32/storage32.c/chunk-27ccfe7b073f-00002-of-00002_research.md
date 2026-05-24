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

