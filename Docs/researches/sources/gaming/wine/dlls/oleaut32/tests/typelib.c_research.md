# Research: sources/gaming/wine/dlls/oleaut32/tests/typelib.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/oleaut32/tests/typelib.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/tests/typelib.c/chunk-f9c4d78b210d-00001-of-00002_research.md` |
| 2 | 262144-348457 | `Docs/researches/chunks/sources/gaming/wine/dlls/oleaut32/tests/typelib.c/chunk-f9c4d78b210d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f9c4d78b210d-00001-of-00002`

## `sources/gaming/wine/dlls/oleaut32/tests/typelib.c` (chunk `f9c4d78b...` 1/2)

### Purpose
This file is a comprehensive Wine conformance test suite for `oleaut32` type library/type info behavior (`ITypeLib`, `ITypeInfo`, `ITypeComp`, `CreateTypeLib2`, `DispCallFunc`, registration/path lookup, inheritance, and invocation semantics).  
This chunk covers setup, many major tests, and a large expected-metadata corpus used for deep structural validation.

### Important symbols and configuration
- Assertion helpers/macros: `expect_*`, `ole_expect`, `EXPECT_REF`, `compare_wstr`.
- Arch/calling-convention gates:
  - `ARCH`, `is_win64`, `is_wow64`, `abi_supports_stdcall`.
- Dynamically resolved APIs:
  - `pRegisterTypeLibForUser`, `pUnRegisterTypeLibForUser`,
  - `pIsWow64Process`, `pRegDeleteKeyExW`.
- Mock COM dispatch objects for invoke-path tests:
  - `collection` (`ICollectionVtbl`), `invoketest` (`IInvokeTestVtbl`).
- Key test entry points in this chunk:
  - `test_TypeComp`, `test_CreateDispTypeInfo`, `test_TypeInfo`,
  - `test_DispCallFunc`, `test_QueryPathOfRegTypeLib`,
  - `test_inheritance`, `test_CreateTypeLib`.
- Registry helpers:
  - `myRegDeleteTreeW`, `do_typelib_reg_key` (with WOW64 view handling).
- Resource/type library helpers:
  - `write_typelib`, `create_test_typelib`.

### Dependencies
- Wine test framework: `<wine/test.h>`.
- COM/OLE headers: `objbase.h`, `oleauto.h`, `ocidl.h`, `olectl.h`, `tmarshal.h`.
- Win32/registry/shlwapi APIs: `winbase.h`, `shlwapi.h`.
- Local test IDL/resource headers: `test_reg.h`, `test_tlb.h`, `test_simple.h`.
- External runtime artifacts:
  - system `stdole2.tlb`,
  - test module `TYPELIB` resources,
  - HKCR `TypeLib` registry branch.

### Integration role
- Acts as a compatibility contract for Wine’s `oleaut32` implementation versus Windows behavior.
- Validates ABI/calling-convention correctness across CPU targets.
- Verifies typelib creation/persistence/readback, dispatch invoke routing, inheritance flattening, and registry lookup policy.
- Uses `todo_wine`/`broken(...)` to encode known Windows/Wine divergences and guard regressions.

### Risks and fragility points
- Heavy architecture sensitivity (`stdcall`, VTable offsets, parameter extension rules).
- Registry-mutating tests can be brittle if cleanup paths fail (mitigated by recursive delete helpers).
- Environment variance risk:
  - depends on `stdole2.tlb`,
  - WOW64 view behavior,
  - locale/codepage conversions.
- Monolithic size and dense assertions increase maintenance cost and debugging time.
- Chunk is partial (ends mid-initializer of large `info[]` dataset), so full control flow/use-sites are not yet visible.

### Study notes
- Focus first on `test_CreateTypeLib` and `test_TypeInfo`; they define most invariants for layout, flags, memids, docs, and defaults.
- `test_DispCallFunc` is the key ABI marshalling stress test (integer/float/variant/instance call paths).
- The `#if 0` generator block explains how expected metadata tables were produced; the active `info[]` data under `#else` is likely consumed later in chunk 2 for structural comparisons.
- Track every `todo_wine_if(sys != native_sys)` and `broken(...)` as intentional cross-platform exception points, not simple failures.

### Chunk 2: `chunk-f9c4d78b210d-00002-of-00002`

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
