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
