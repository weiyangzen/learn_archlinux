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
