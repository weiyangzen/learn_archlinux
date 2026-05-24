### `sources/gaming/wine/dlls/oleaut32/tests/typelib.c` (chunk `f9c4d78b210d-00002-of-00002`)

**Purpose (this chunk)**
- Implements the back half of Wine’s `oleaut32` typelib test suite, focused on `ITypeLib`/`ITypeInfo(2)` correctness for metadata, custom data, creation/edit APIs, registration, activation-context lookup, and cross-arch behavior.

**Important symbols and configuration**
- Metadata fixtures (continuation of `info[]`): `custdata_struct`, `custdata_union`, `custdata_typedef`, `custdata_dispatch` with per-type/function/param/var custom data GUID payloads.
- Validation helpers:
  - `check_variant_info` validates `VARIANT` by `VARTYPE`.
  - `check_type` validates `ELEMDESC` type + flags.
  - `parse_guid` converts ANSI GUID string to `GUID`.
- High-value test entry points:
  - `test_dump_typelib()` deep structural comparison of loaded typelib vs expected model (`TYPEATTR`, `FUNCDESC`, `VARDESC`, names, custom data).
  - `test_create_typelib_lcid()` / `test_create_typelibs()` verify LCID/header encoding and `LIBFLAG_FHASDISKIMAGE`.
  - `test_register_typelib()` + `test_register_typelib_64()` verify registration footprints, interface proxy CLSIDs, WoW64 visibility.
  - `test_LoadTypeLib()`, `test_FindName()`, `test_GetLibAttr()` cover argument validation and API semantics.
  - `test_LoadRegTypeLib()` uses activation context manifests (`manifest_dep`, `manifest_main`) to resolve typelibs without registry registration.
  - `test_SetTypeDescAlias()` + `TDATests[]` exhaustively validate alias size/alignment across `VARTYPE`s, incl pointer-size and `VT_VARIANT` 32/64-bit nuance.
  - Mutator tests: `test_SetVarHelpContext`, `test_SetFuncAndParamNames`, `test_SetDocString`, `test_DeleteImplType`, `test_DeleteFuncDesc`.
- Orchestration: `START_TEST(typelib)` runs full matrix (win32/win64 creation, deps, registration, stub, delete paths).

**Dependencies**
- COM/OLE Automation APIs: `CreateTypeLib2`, `LoadTypeLib(Ex)`, `LoadRegTypeLib`, `ITypeLib*`, `ITypeInfo*`, `ITypeInfo2*`, `ICreateTypeInfo2*`.
- Win32 platform APIs: file I/O, temp files, registry (`RegOpenKeyEx*` etc.), activation context (`CreateActCtxW`, `ActivateActCtx`), WOW64 checks.
- External typelib: `stdole2.tlb`.
- Wine test harness macros/utilities: `ok`, `ole_check`, `todo_wine`, `broken`, `win_skip`, context push/pop.

**Integration role**
- Acts as regression guard for Wine’s `oleaut32` typelib implementation and registry/actctx integration behavior.
- Especially important for compatibility-sensitive edges: dual interfaces, proxy/stub registration, typelib version/LCID fallback, and cross-bitness alias layout.

**Risks / fragility**
- Privilege/environment sensitivity: registration tests can skip on `TYPE_E_REGISTRYACCESS`.
- Architecture sensitivity: many assertions branch on `SYSKIND`, pointer size, WOW64 reflection behavior.
- Version-dependent behavior acknowledged via `broken()` and `todo_wine` (legacy Windows differences).
- Hardcoded binary header/registry expectations may break if serializer/registration semantics shift.

**Study notes**
- Read `test_dump_typelib()` first: it defines the expected invariants for type/func/var/custom data.
- Then map themed blocks:
  1. Creation/edit API correctness (`Set*`, `Delete*` tests).
  2. Registration + WOW64 behavior (`test_register_*`, `test_stub`).
  3. Lookup resolution (`FindName`, `LoadRegTypeLib` + actctx manifests).
  4. Data layout model (`TDATests[]`, `test_SetTypeDescAlias`).
- `START_TEST` gives practical execution order and dependency flow for debugging failures.
