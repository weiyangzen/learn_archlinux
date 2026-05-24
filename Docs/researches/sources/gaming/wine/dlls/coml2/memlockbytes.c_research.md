# Research: sources/gaming/wine/dlls/coml2/memlockbytes.c

Source group: `group-018547-ac47c1473f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/coml2/Makefile.in`

**Purpose**
Build config for Wine’s `coml2.dll` module (COM structured storage/property helpers).

**Important symbols / configuration**
- `MODULE = coml2.dll`
- `IMPORTLIB = coml2`
- `EXTRADEFS = -DWINOLE32API=`: forces/adjusts export decoration behavior for these sources.
- `IMPORTS = uuid`: links UUID/GUID support.
- `SOURCES`: `memlockbytes.c`, `stg_prop.c`, `storage32.c`.

**Dependencies**
- Wine build system conventions (`Makefile.in` fields).
- `uuid` import library.

**Integration role**
Defines the exact compilation unit boundary for this DLL; aligns with exports listed in `coml2.spec`.

**Risks**
- If `coml2.spec` exports don’t match implementations in listed sources, runtime entrypoints may remain stubbed or unresolved.
- `WINOLE32API` define behavior may be fragile if headers/macros change upstream.

**Study notes**
- Verify symbol coverage by cross-checking built exports vs `coml2.spec`.
- Useful starting point for understanding what this DLL actually implements vs stubs.

---

## `sources/gaming/wine/dlls/coml2/coml2.spec`

**Purpose**
Declares DLL export surface and calling conventions for `coml2.dll`.

**Important symbols / configuration**
- Many ordinal/name exports are `stub` (unimplemented placeholders), including:
  - `StgCreateDocfile`, `StgOpenStorage`, `StgCreateStorageEx`, etc.
- Implemented exports (as declared):
  - `CreateILockBytesOnHGlobal`, `GetHGlobalFromILockBytes`
  - `FmtIdToPropStgName`, `PropStgNameToFmtId`
  - `ReadClassStg`, `ReadClassStm`, `WriteClassStg`, `WriteClassStm`
  - `GetConvertStg`, `StgCreatePropSetStg`, `StgIsStorageFile`, `StgIsStorageILockBytes`
- Uses `stdcall` signatures for public APIs.

**Dependencies**
- ABI contract with Windows apps expecting COM/OLE storage APIs.
- Must stay consistent with C implementations and parameter types.

**Integration role**
Primary compatibility contract layer: defines what callers can import and whether APIs are functional or stubbed.

**Risks**
- Stubbed core storage creation/open APIs significantly limit app compatibility.
- Signature mismatch here would cause hard ABI/runtime failures.

**Study notes**
- Prioritize implemented-vs-stub matrix when debugging app behavior.
- Stubs around `StgOpen*`/`StgCreate*` likely high-impact for legacy COM apps.

---

## `sources/gaming/wine/dlls/coml2/memlockbytes.c`

**Purpose**
Implements `ILockBytes` backed by `HGLOBAL`, plus helper APIs:
- `CreateILockBytesOnHGlobal`
- `GetHGlobalFromILockBytes`

**Important symbols / behavior**
- `struct HGLOBALLockBytesImpl`:
  - `ILockBytes_iface`, refcount, `supportHandle`, `deleteOnRelease`, `byteArraySize`.
- COM vtable `HGLOBALLockBytesImpl_Vtbl` implements full `ILockBytes`.
- `SetSize` uses `GlobalReAlloc`; `ReadAt`/`WriteAt` use `GlobalLock` + `memcpy`.
- `LockRegion`/`UnlockRegion` return `STG_E_INVALIDFUNCTION` (not supported).

**Dependencies**
- Win32 memory APIs (`GlobalAlloc/ReAlloc/Lock/Unlock/Free`).
- COM interfaces and HRESULT/STG codes.
- Wine debug/logging macros.

**Integration role**
Provides in-memory byte-store foundation for structured storage paths that operate on `ILockBytes` rather than files.

**Risks**
- 32-bit size assumptions: many operations use `LowPart` only; `HighPart != 0` mostly unsupported.
- `GetHGlobalFromILockBytes` generic fallback allocates by `cbSize.LowPart`; truncation risk for >4GB data.
- `ReadAt` returns `STG_E_READFAULT` on short read at end; behavior is deliberate here but worth compatibility checking.
- No explicit null-check for `supportHandle` failure in create path after `GlobalAlloc`.

**Study notes**
- Key interoperability path: non-native `ILockBytes` fallback copy in `GetHGlobalFromILockBytes`.
- Good candidate for large-stream edge-case tests (offset/size overflow, realloc failure).

---

## `sources/gaming/wine/dlls/coml2/stg_prop.c`

**Purpose**
Implements property-set format ID/name conversion:
- `FmtIdToPropStgName`
- `PropStgNameToFmtId`

**Important symbols / behavior**
- Well-known names:
  - `\5SummaryInformation`
  - `\5DocumentSummaryInformation`
- Special handling for:
  - `FMTID_SummaryInformation`
  - `FMTID_DocSummaryInformation`
  - `FMTID_UserDefinedProperties` (mapped to DocSummary name here).
- Custom encoding/decoding path uses 5-bit character packing with map:
  - `"abcdefghijklmnopqrstuvwxyz012345"`
- Case-insensitive matching for known names in reverse conversion.

**Dependencies**
- OLE property-set GUID/FMTID types.
- Win32 string helpers (`lstrcpyW`, `lstrcmpiW`).
- Wine debug macros.

**Integration role**
Bridges GUID-based property set identifiers with stream/storage naming conventions used in compound files.

**Risks**
- TODO notes call out partial support and potential malformed-file overread risk.
- Mapping `FMTID_UserDefinedProperties` to DocSummary naming is subtle and could surprise readers/integrators.
- Decoder validity checks may reject unusual but possibly tolerated names.

**Study notes**
- This file is conversion logic only; actual property stream parse/write is elsewhere.
- Important for compatibility with Office-like metadata storage naming.

---

## `sources/gaming/wine/dlls/coml2/storage32.c`

**Purpose**
Implements selected structured-storage helper APIs (class ID read/write, storage signature checks, conversion flag check, property set storage QI).

**Important symbols / behavior**
- `STORAGE_magic` signature: `D0 CF 11 E0 A1 B1 1A E1` (OLE compound file magic).
- Implemented APIs:
  - `WriteClassStg` -> `IStorage_SetClass`
  - `ReadClassStg` -> `IStorage_Stat(...).clsid`
  - `WriteClassStm` / `ReadClassStm` for CLSID binary I/O
  - `GetConvertStg` reads `\1Ole` stream header and checks convert flag
  - `StgIsStorageILockBytes` checks magic via `ILockBytes_ReadAt`
  - `StgIsStorageFile` checks on-disk file header
  - `StgCreatePropSetStg` returns `IID_IPropertySetStorage` via `QueryInterface`
- `GetConvertStg` expects version magic `0x02000001`.

**Dependencies**
- COM `IStorage`, `IStream`, `IPropertySetStorage`.
- Win32 file I/O (`CreateFileW`, `ReadFile`, `CloseHandle`).
- Shared constants/types from `ole2.h`.

**Integration role**
Supplies thin but important compatibility helpers around compound storage objects/files; complements missing heavier storage creation/open routines (stubbed in `.spec`).

**Risks**
- `StgIsStorageILockBytes` ignores HRESULT from `ReadAt`; relies on `read` count only.
- `GetConvertStg` assumes stream format and reads fixed header without extra validation.
- Many core storage APIs remain unimplemented in module export table, limiting end-to-end usage.

**Study notes**
- Useful “probe” APIs (`StgIsStorage*`) are implemented even though full creation/open paths are not.
- Combine with `.spec` to understand practical capability envelope of `coml2.dll`.

