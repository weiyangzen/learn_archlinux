# Research: sources/gaming/wine/dlls/oleaut32/typelib.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/oleaut32/typelib.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/typelib.c/chunk-ddfb8e884c73-00001-of-00002_research.md` |
| 2 | 262144-359387 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/typelib.c/chunk-ddfb8e884c73-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ddfb8e884c73-00001-of-00002`

## `sources/gaming/wine/dlls/oleaut32/typelib.c` (chunk `00001/00002`)

### Purpose
Implements much of Wine `oleaut32` type library support: locating/loading typelibs, parsing MSFT/SLTG binary formats, registry registration/unregistration, COM `ITypeLib2`/`ITypeInfo2` behavior, and runtime `Invoke`/`DispCallFunc` plumbing for Automation calls.

### Important symbols and configuration
- `QueryPathOfRegTypeLib`, `LoadTypeLib(Ex)`, `LoadRegTypeLib`, `RegisterTypeLib`, `UnRegisterTypeLib` are core entrypoints.
- `query_typelib_path()` handles activation context redirection + registry fallback with LCID fallback logic.
- `TLB_ReadTypeLib()` resolves file path/index (`path\N` resource syntax), checks cache, then loads via:
  - `TLB_PEFile_Open` (PE `TYPELIB` resource),
  - `TLB_NEFile_Open` (legacy NE resource via `lzexpand`),
  - `TLB_Mapping_Open` (raw mapped file).
- Binary parsers:
  - `ITypeLib2_Constructor_MSFT` + helpers `MSFT_Read*`, `MSFT_DoTypeInfo`, `MSFT_DoFuncs/Vars/ImplTypes`.
  - `ITypeLib2_Constructor_SLTG` + helpers `SLTG_*`.
- Key constants/flags:
  - `DISPATCH_HREF_OFFSET`, `DISPATCH_HREF_MASK` for synthetic dispatch inheritance mapping.
  - `TLB_REF_INTERNAL`, `TLB_REF_NOT_FOUND`, `TLB_REF_USE_GUID` for ref resolution.
  - Endian macros (`FromLEWord`, `FromLEDWord`) and `is_win64`.
- Cache:
  - Global `tlb_cache` + `cache_section`; explicit comment says deliberate memory leak tradeoff.
- Invocation pipeline:
  - `ITypeInfo_fnInvoke` does argument mapping/conversion/default handling, then calls arch-specific `DispCallFunc`.
  - `typedescvt_to_variantvt()` / `userdefined_to_variantvt()` map COM type descriptions to `VARIANT` types.

### Dependencies
- Heavy Win32/COM/Automation APIs: registry, activation context, file mapping, resource loading, `ITypeLib/ITypeInfo`, `Variant*`, `SafeArray*`, `CoCreateInstance`, `GetActiveObject`, `IDispatch::Invoke`.
- Wine internals: `wine/debug.h`, `wine/list.h`, architecture asm trampolines (`call_method`, `call_double_method`, etc.).
- Legacy loader support via `lzexpand` for NE modules.

### Integration role
- Acts as the runtime bridge between COM clients and typelib metadata.
- Feeds both compile-time style reflection (`GetTypeInfo*`, `FindName`, `Bind`) and runtime dispatch (`Invoke`, `DispCallFunc`).
- Also manages registry metadata for typelib/interface coupling (`Interface\{GUID}` with `ProxyStubClsid*`, `TypeLib`, version).

### Risks and weak points observed in this chunk
- Multiple `FIXME`/stub paths (`CreateTypeLib`, partial docs/statistics, unhandled VARTYPE/TKIND cases).
- Known historical limitations documented in file header (slow lookups, guessed error returns, partial locale behavior).
- Parser robustness concerns: many manual offset walks and limited sanity checks while decoding untrusted binary structures.
- Complex cross-arch calling code is correctness-sensitive (ABI/register/stack rules, variant coercion edge cases).
- `RegisterTypeLibForUser`/`UnRegisterTypeLibForUser` currently route to system-wide registration behavior (not true per-user semantics).
- Name/member lookups are mostly linear scans; scalability risk for large typelibs.
- Caching is intentionally non-evicting; memory growth risk in long-lived processes.

### Study notes
- Follow the main load path first: `LoadTypeLibEx -> TLB_ReadTypeLib -> (MSFT|SLTG constructor)`.
- Then study registry behavior separately: `query_typelib_path`, `RegisterTypeLib`, `UnRegisterTypeLib`.
- For runtime behavior, trace `ITypeInfo_fnInvoke` with one property-get and one method call to understand default/named/[retval]/[lcid] handling.
- This chunk ends mid-function (`ITypeInfo2_fnGetVarCustData`), so remaining `ITypeInfo2`/creation paths are in chunk `00002/00002`.

### Chunk 2: `chunk-ddfb8e884c73-00002-of-00002`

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
