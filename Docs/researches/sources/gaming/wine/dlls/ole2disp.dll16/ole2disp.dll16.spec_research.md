# Research: sources/gaming/wine/dlls/ole2disp.dll16/ole2disp.dll16.spec

Source group: `group-019283-ece47ad612f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ole2disp.dll16/Makefile.in`
- **Purpose**: Build definition for the 16-bit `ole2disp` Wine module.
- **Important symbols/configuration**:
  - `MODULE = ole2disp.dll16`
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,oleaut32.dll` (forces 16-bit build mode and ties this DLL to `oleaut32.dll` as main module context).
  - `SOURCES = ole2disp.c` (single translation unit).
- **Dependencies**: Wine build system + 16-bit toolchain path (`-m16`) and Wine build wrapper flag (`-Wb,...`).
- **Integration role**: Declares this DLL as a legacy compatibility component under Wine’s OLE Automation/Dispatch surface.
- **Risks**:
  - Single-source module means all behavior bottlenecks in one C file.
  - 16-bit build/link flags are specialized and easy to regress if toolchain behavior changes.
- **Study notes**:
  - Confirm how `--main-module,oleaut32.dll` affects exported symbol resolution at load/runtime.
  - Compare with other `dll16` makefiles for consistency in flags and module coupling.

---

### `sources/gaming/wine/dlls/ole2disp.dll16/ole2disp.c`
- **Purpose**: Partial 16-bit OLE Automation support implementation: basic `SAFEARRAY` lifecycle/access helpers, 16-bit `BSTR` routines, `VariantInit16`, and many unimplemented stubs.
- **Important symbols/configuration**:
  - Error macros: `E_OUTOFMEMORY16`, `E_INVALIDARG16`.
  - 16-bit SAFEARRAY types: `SAFEARRAYBOUND16`, `SAFEARRAY16`.
  - Memory bridge helpers: `safearray_alloc/free` via `WOWGlobalAllocLock16`/`WOWGlobalUnlockFree16`.
  - Bounds/lock routines: `SafeArrayGetDim16`, `SafeArrayGetElemsize16`, `SafeArrayGetUBound16`, `SafeArrayGetLBound16`, `SafeArrayLock16`, `SafeArrayUnlock16`, `SafeArrayAccessData16`, `SafeArrayUnaccessData16`.
  - Allocation/destruction routines: `SafeArrayAllocDescriptor16`, `SafeArrayAllocData16`, `SafeArrayDestroyDescriptor16`, `SafeArrayDestroyData16`.
  - 16-bit BSTR API: `SysAllocString16`, `SysReAllocString16`, `SysAllocStringLen16`, `SysReAllocStringLen16`, `SysFreeString16`, `SysStringLen16`.
  - Stubs/partials: `VariantChangeType16` (`E_NOTIMPL`), `CreateDispTypeInfo16` (`E_NOTIMPL`), `CreateStdDispatch16` (returns `0`), `RegisterActiveObject16` (`E_NOTIMPL`), `VariantChangeTypeEx16`/`SetErrorInfo16` (`E_INVALIDARG`), `VariantInit16`.
- **Dependencies**:
  - Wine/WoW16 infrastructure: `MapSL`, `MapLS`, `UnMapLS`, segmented pointers (`SEGPTR`), WOW global memory APIs.
  - Win/OLE headers: `ole2.h`, `oleauto.h`, `wownt32.h`, `wine/windef16.h`, `wine/winbase16.h`.
  - Debug/logging: `WINE_DEFAULT_DEBUG_CHANNEL(ole)`, `TRACE`, `FIXME`.
- **Integration role**:
  - Supplies the implemented ordinals declared in `ole2disp.dll16.spec`.
  - Acts as a compatibility shim for legacy 16-bit apps expecting OLE automation entry points.
  - Bridges 16-bit segmented memory and 32-bit process heap semantics.
- **Risks**:
  - `SysAllocStringLen16` uses `strcpy` instead of length-bounded copy despite explicit `len`; potential overflow/read-overrun mismatch.
  - `SysReAllocString16`/`SysReAllocStringLen16` always return success and free old string without checking allocation failure.
  - `SafeArrayAllocData16` multiplies `cellcount * cbElements` without overflow checks.
  - Stub-heavy surface means many APIs compile/export but do not provide behavior.
  - `CreateStdDispatch16` returns `0` directly (interpretable as `S_OK`) despite being marked stub.
- **Study notes**:
  - Audit all BSTR routines against true OLE BSTR semantics (length prefix, byte length behavior) vs this simplified ISO-8859 far-pointer model.
  - Verify lock-count and destruction behavior against 32-bit `oleaut32` expectations.
  - Prioritize implementing/triaging high-use stub ordinals from the spec to reduce runtime `FIXME` paths.

---

### `sources/gaming/wine/dlls/ole2disp.dll16/ole2disp.dll16.spec`
- **Purpose**: Ordinal export map for the 16-bit `ole2disp` DLL, defining calling conventions and symbol bindings.
- **Important symbols/configuration**:
  - Maps ordinals to implemented functions (`SysAllocString16`, `VariantInit16`, SAFEARRAY functions, etc.).
  - Declares many `stub` exports (variant conversions, invoke helpers, error-info APIs, array ops).
  - Exposes COM IID variables: `_IID_IDispatch`, `_IID_IEnumVARIANT`, `_IID_IErrorInfo`, `_IID_ICreateErrorInfo`, `_IID_ISupportErrorInfo`.
  - Uses `pascal` calling convention and `-ret16` where needed.
- **Dependencies**:
  - Must stay synchronized with `ole2disp.c` implementations and signatures.
  - Loader/export behavior depends on Wine spec processing tooling.
- **Integration role**:
  - Defines ABI contract consumed by 16-bit callers.
  - Separates exported surface from implementation completeness (many ordinals intentionally stubbed).
- **Risks**:
  - ABI drift risk if function prototypes or behavior change in C without spec alignment.
  - Large stub surface can cause functional gaps in legacy applications that rely on conversion/invoke APIs.
  - Return-code consistency risk (some mapped functions return `E_NOTIMPL`, some `E_INVALIDARG`, some `0`).
- **Study notes**:
  - Create a coverage table: exported ordinal → implementation status → expected behavior parity with Windows/Wine32.
  - Validate IID variable values and byte ordering expectations for 16-bit consumers.

---

### `sources/gaming/wine/dlls/ole2disp.dll16/ole2disp.h`
- **Purpose**: Internal/public header for 16-bit OLE dispatch helpers and data types used by this module.
- **Important symbols/configuration**:
  - 16-bit string types: `OLECHAR16`, `LPOLESTR16`, `LPCOLESTR16`, `BSTR16`, `LPBSTR16`.
  - Function declarations for BSTR routines and realloc/free/len.
  - `VARIANT16`/`VARIANTARG16` definition with `VARTYPE` + segmented-pointer union fields (`SEGPTR` for COM pointers, SAFEARRAY pointers, byref variants, etc.).
- **Dependencies**:
  - Base Win/Wine type headers: `windef.h`, `winbase.h`, `wtypes.h`, `wine/windef16.h`.
- **Integration role**:
  - Shared contract between implementation (`ole2disp.c`) and any module consuming 16-bit OLE variant/string structures.
  - Encodes segmented memory model assumptions directly into data layout.
- **Risks**:
  - Layout compatibility is critical; any packing/type mismatch breaks ABI.
  - `BSTR16` model differs from canonical modern BSTR representation, increasing cross-layer mismatch risk.
- **Study notes**:
  - Verify `VARIANT16` field layout/size against expected 16-bit ABI docs.
  - Track where `VARIANT16` is marshaled to/from 32-bit `VARIANTARG` to identify conversion hazards.

