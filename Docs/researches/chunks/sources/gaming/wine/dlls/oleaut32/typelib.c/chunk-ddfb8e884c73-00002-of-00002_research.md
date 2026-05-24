## `sources/gaming/wine/dlls/oleaut32/typelib.c` (chunk `ddfb8e884c73-00002-of-00002`)

### Purpose
This chunk implements the “write/build side” of Wine’s OLE Automation typelib stack plus part of `ITypeInfo2`/`ITypeComp` runtime access:
- Exposes/custom-data retrieval APIs on `ITypeInfo2`.
- Builds dynamic dispatch type info (`CreateDispTypeInfo`).
- Implements `CreateTypeLib2` / `ICreateTypeLib2` / `ICreateTypeInfo2` mutation APIs.
- Serializes typelib state into MSFT `.tlb` binary segments (`SaveAllChanges` pipeline).
- Provides `ClearCustData` cleanup helper.

### Important symbols and configuration
- Vtables: `tinfvt`, `tcompvt`, `CreateTypeLib2Vtbl`, `CreateTypeInfo2Vtbl`.
- Serialization structs: `WMSFT_TLBFile`, `WMSFT_SegContents`, `WMSFT_ImpFile`, `WMSFT_RefChunk`.
- Core compile pipeline functions:
  - `WMSFT_compile_names`, `WMSFT_compile_strings`, `WMSFT_compile_guids`
  - `WMSFT_append_typedesc`, `WMSFT_append_arraydesc`
  - `WMSFT_encode_variant`, `WMSFT_compile_custdata`
  - `WMSFT_compile_typeinfo_aux`, `WMSFT_compile_typeinfo`, `WMSFT_compile_typeinfo_seg`
  - `WMSFT_compile_impfile`, `WMSFT_compile_impinfo`
  - `WMSFT_fixup_typeinfos`, `WMSFT_free_file`
- Public entry points in this chunk:
  - `CreateDispTypeInfo`
  - `CreateTypeLib2`
  - `ICreateTypeLib2_fnSaveAllChanges`
  - `ClearCustData`
- Key flags/behavior:
  - Uses `CP_ACP` for string conversion.
  - Sets typelib header fields (`magic`, LCID, varflags/syskind, help/doc/name offsets).
  - `TYPEFLAG_FDUAL` causes `IDispatch` ref injection in `SetTypeFlags`.
  - Layout (`LayOut`) assigns vtable offsets and auto-generates memids when `MEMBERID_NIL`.

### Dependencies
- Heavy reliance on internal helpers/types from earlier file parts: `TLB_*`, `TypeLibImpl_Constructor`, `ITypeInfoImpl_*`, list utilities.
- COM/OLE APIs: `Variant*`, `LoadTypeLib`, `QueryPathOfRegTypeLib`, `ITypeLib/ITypeInfo` methods.
- Win32 file I/O: `CreateFileW`, `WriteFile`, `CloseHandle`.
- Charset conversion: `WideCharToMultiByte`.
- Binary format coupling: MSFT typelib structs (`MSFT_Header`, `MSFT_TypeInfoBase`, etc.).

### Integration role
This is the bridge from in-memory typelib/typeinfo editing to on-disk MSFT typelib format, while also serving runtime name/member binding (`ITypeComp::Bind`) and metadata/custom-data retrieval (`ITypeInfo2`). Other COM layers depend on this for automation metadata correctness and persistence.

### Risks and gaps
- Multiple `FIXME`/`E_NOTIMPL` stubs (`DeleteTypeInfo`, func/param/var custdata setters, help-string-context setters, invalidate, dll entry, etc.) mean API surface is incomplete.
- `WMSFT_write_segment` ignores `WriteFile` result; segment write failures after header/segdir writes can go undetected.
- Many `malloc/realloc` calls are unchecked in compile path; possible null deref/OOM instability.
- `WMSFT_encode_variant` supports limited variant types; unsupported types return `-1` and may poison offsets.
- Uses `CP_ACP` (lossy/non-portable for non-ANSI chars), impacting typelib fidelity.
- Size/offset arithmetic uses `DWORD` and repeated accumulation; potential overflow on very large metadata sets.
- Some code computes indexed pointers before bounds checks in a few getters/setters patterns; usually not dereferenced first, but brittle.

### Study notes
- Read this chunk as a two-phase flow:
  1. `ICreateTypeInfo2` mutators build normalized in-memory descriptors (`needs_layout`, memid/vft fixups).
  2. `SaveAllChanges` compiles hash/name/string/guid/type/aux/custom-data segments and writes MSFT layout.
- Pay special attention to `WMSFT_compile_typeinfo_aux`: it encodes function/var optional fields compactly and is central to binary compatibility.
- `AddRefTypeInfo` and `dispatch_href` handling are key for cross-typelib refs and dual/dispatch semantics.
