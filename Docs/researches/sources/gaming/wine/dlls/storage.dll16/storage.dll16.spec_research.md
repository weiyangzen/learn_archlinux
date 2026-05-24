# Research: sources/gaming/wine/dlls/storage.dll16/storage.dll16.spec

Source group: `group-019492-49737e415e14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/storage.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `storage.dll16` module (compound storage compatibility layer).
- **Important configuration**
  - `MODULE = storage.dll16`
  - `IMPORTS = uuid ole32` (links to COM/GUID + OLE storage support)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ole32.dll` (16-bit build, tied to `ole32.dll` as main module context)
  - Single compilation unit: `storage.c`
- **Dependencies**: Wine build system, 16-bit thunking/toolchain support, `ole32`/`uuid` runtime.
- **Integration role**: Declares this DLL as a compatibility shim in Wine’s OLE/storage stack, not a standalone modern implementation.
- **Risks / notes**
  - Single-source module means most behavior and technical debt are concentrated in `storage.c`.
  - `--main-module,ole32.dll` coupling suggests runtime behavior depends on OLE32-side expectations.

---

### `sources/gaming/wine/dlls/storage.dll16/ifs.h`
- **Purpose**: 16-bit COM-style interface declarations used by `storage.dll16` for `ILockBytes16`, `IStream16`, `IStorage16`, plus 16-bit type aliases.
- **Important symbols**
  - 16-bit string typedefs: `OLECHAR16`, `LPOLESTR16`, `LPCOLESTR16` mapped to ANSI `CHAR`/`LPSTR` forms.
  - Calling convention macros: `STDMETHOD16CALLTYPE`, `STDMETHOD16`, `STDMETHOD16_`.
  - Interfaces: `ILockBytes16`, `IStream16`, `IStorage16`.
  - Struct: `STATSTG16` (16-bit-flavored metadata container).
- **Dependencies**: `windef.h`, `winbase.h`, `objbase.h`; relies on COM/IUnknown and storage-related Win32 types.
- **Integration role**: Contract boundary between 16-bit callers and Wine’s implementation in `storage.c`, including WOW thunk callback targets.
- **Risks / notes**
  - Type/model mismatch hazards: 16-bit aliases over ANSI plus mixed use of `STATSTG`/`STATSTG16` in signatures.
  - Interface inheritance references 32-bit COM base types (`ISequentialStream`, `IEnumSTATSTG`) and depends on careful thunk correctness.

---

### `sources/gaming/wine/dlls/storage.dll16/storage.c`
- **Purpose**: Core implementation of 16-bit compound storage (`Stg*16`, `IStorage16_*`, `IStream16_*`) over OLE DocFile/FAT-like block chains.
- **Important symbols / architecture**
  - On-disk structures: `storage_header`, `storage_pps_entry`.
  - Block constants: `BIGSIZE=512`, `SMALLSIZE=64`, and chain sentinels (`FREE`, `ENDOFCHAIN`, etc.).
  - Access abstraction: `stream_access16` supports either file handle (`hf`) or `ILockBytes16` (`lockbytes`).
  - Core chain/block helpers: `STORAGE_get/put_big_block`, `STORAGE_get/put_small_block`, `STORAGE_set_*_chain`, free-block allocators.
  - COM impl structs: `IStorage16Impl`, `IStream16Impl`; vtable bootstrap via `_create_istorage16` / `_create_istream16`.
- **Dependencies**
  - Wine internals: WOW thunk helpers (`WOWCallback16Ex`, `MapSL`, `MapLS`, `UnMapLS`, `WOWGlobalAllocLock16`), debug channels.
  - Win32 APIs: file I/O, handle duplication, heap alloc, time conversion.
  - OLE32: `StgIsStorageFile` used in `StgIsStorageFile16`.
- **Integration role**
  - Bridges legacy 16-bit COM/storage calls into Wine’s 32-bit environment.
  - Exposes exported entrypoints listed in `.spec`, including `StgOpenStorageOnILockBytes16` and stream/storage method relays.
- **Risks**
  - Explicitly incomplete/stubbed behavior (many methods not implemented).
  - Multiple `FIXME` markers: no transacted mode, partial metadata semantics, known 64-bit seek limitation.
  - Heavy `assert()` usage can turn malformed/corrupt input into crashes in debug/assert-enabled contexts.
  - Chain migration logic (small<->big block transitions around `0x1000`) is complex and high-risk for corruption.
  - Memory ownership edge cases (e.g., `IStorage16_fnStat` maps allocated name with no obvious paired free here).
- **Study notes**
  - Read path first: `StgOpenStorage16` -> PPS lookup -> `IStream16_fnRead`.
  - Then write/resize path: `IStream16_fnWrite` (truncate/extend/migrate).
  - Compare behavior against modern `ole32/stg` expectations only where this file explicitly handles 16-bit compatibility.

---

### `sources/gaming/wine/dlls/storage.dll16/storage.dll16.spec`
- **Purpose**: Export map and calling-convention contract for `storage.dll16`.
- **Important symbols/configuration**
  - Public exports (`1-7`, `103`) include `StgCreateDocFile16`, `StgOpenStorage16`, `StgIsStorageFile16`, `StgOpenStorageOnILockBytes16`.
  - Many exports intentionally `stub` (notably `StgCreateDocFileOnILockBytes`, `StgSetTimes`, `DllGetClassObject`).
  - Internal relay-style exports `500+` for `IStorage16_*` and `IStream16_*` (`cdecl`), noted as non-real exports used for 16->32 relays.
- **Dependencies**: Must match function names/signatures in `storage.c`; ABI-sensitive for 16-bit callers.
- **Integration role**: Defines exactly which methods are callable and which are no-ops/stubs, shaping real runtime capability.
- **Risks / notes**
  - File comment warns enabling some commented methods can cause **data loss**.
  - ABI drift risk: any signature mismatch between `.spec` and C implementation breaks thunk/dispatch behavior.
  - Stub-heavy surface means callers may succeed at load/link but fail functionally at runtime.

