# Research: sources/gaming/wine/dlls/oleaut32/tests/test_simple.idl

Source group: `group-019304-49dd72c13654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/Makefile.in`

- **Purpose**: Build manifest for `oleaut32` test DLL (`oleaut32.dll`) in Wine’s test suite.
- **Important config/symbols**:
  - `TESTDLL = oleaut32.dll`
  - `IMPORTS = oleaut32 ole32 rpcrt4 user32 gdi32 advapi32`
  - `SOURCES` enumerates all test translation units and IDL/RC inputs.
- **Dependencies**: Links COM/OLE Automation core plus UI/GDI and RPC libs needed by font/picture/dispatch/safearray tests.
- **Integration role**: Declares all test modules and generated typelib inputs so Wine test harness can compile and run full OLEAUT32 behavioral coverage.
- **Risks**: Missing imports or source entries silently drop coverage; IDL artifacts are build-critical for typelib/registration tests.
- **Study notes**: Use this as the index of test surface area; each listed source maps to a major OLEAUT32 subsystem.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/dispatch.c`

- **Purpose**: Verifies `DispGetParam` coercion/error semantics and `CreateStdDispatch` argument validation.
- **Important symbols/config**:
  - Macros: `INIT_DISPPARAMS`, `INIT_VARARG`, `CLEAR_VARARG`, `ok_bstr`.
  - Tests: `test_DispGetParam()`, `test_CreateStdDispatch()`.
  - Stub COM object: `test_unk` + `unkvtbl` for controlled `IUnknown` behavior.
- **Dependencies**: `oaidl.h`/COM automation APIs (`DispGetParam`, `Variant*`, `CreateStdDispatch`, `LoadTypeLib`).
- **Integration role**: Locks down argument indexing (reverse-order DISPPARAMS), type coercion (`VT_I2/I4/BSTR`), and expected HRESULTs for Wine compatibility with Windows.
- **Risks**:
  - Notes explicit native crash cases (NULL `pdispparams`, inconsistent named args), so tests avoid undefined-crash paths.
  - Error-index expectations are precise and easy to regress.
- **Study notes**: Good reference for canonical `DispGetParam` behavior matrix (valid, not found, type mismatch, overflow, bad vartype).

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/olefont.c`

- **Purpose**: Exhaustive behavioral tests for OLE font COM object (`IFont`, `IFontDisp`) and `OleCreateFontIndirect`.
- **Important symbols/config**:
  - Dynamic proc: `pOleCreateFontIndirect`.
  - Core tests: interface exposure, type info/invoke, `GetIDsOfNames`, event sink (`IFontEventsDisp`), size/ratio math, equality, HFONT cache lifetime, realization/charset changes, API return contracts.
  - Uses `FONTDESC`, `CY`, connection points, DISPID constants.
- **Dependencies**: `olectl.h`, `ocidl.h`, GDI (`HFONT`, `LOGFONT`, `GetObjectType`), COM/OLE init and class factory paths.
- **Integration role**: Validates automation dispatch and resource/lifetime semantics that ActiveX/VB-style clients rely on.
- **Risks**:
  - DPI-dependent assertions can vary; guarded with `skip`.
  - Multiple `todo_wine`/version-conditional outcomes indicate known divergence.
  - HFONT cache/reference behavior is subtle and regression-prone.
- **Study notes**: Focus on `test_hfont_lifetime()` and `test_font_events_disp()` for the hardest ownership and event-contract logic.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/olepicture.c`

- **Purpose**: Validates picture loading/rendering/persistence for `IPicture`/`IPictureDisp` across formats and stream types.
- **Important symbols/config**:
  - Dynamic procs: `pOleLoadPicture`, `pOleLoadPictureEx`.
  - Embedded fixtures: GIF/JPEG/BMP variants, metafile/enhmetafile/APM blobs.
  - Custom stream impl: `NoStatStreamImpl` (non-statable/non-seekable behavior).
  - Key tests: load from streams, empty-image handling, `Invoke`, `OleCreatePictureIndirect`, `Render`, path loading, himetric conversion, save/load for BMP/DIB/ICON/EMF/empty.
- **Dependencies**: OLE/COM (`olectl`, `objidl`), GDI/User for handles/render/DCs, `urlmon` for URL/path loading HRESULTs.
- **Integration role**: Exercises interoperability edge cases common in VB/COM apps: malformed headers, stream capability limits, dispatch invocation, and serialization format fidelity.
- **Risks**:
  - 64-bit dispatch quirk: pointer argument still modeled as `VT_I4` in `DISPID_PICT_RENDER` path.
  - Many OS-version conditionals (`broken(...)`, `todo_wine`) and format-specific behaviors.
  - Heavy handle/resource lifecycle requires strict cleanup.
- **Study notes**: `test_pic_with_stream()` + `NoStatStreamImpl` are central for stream-contract behavior; `test_OleLoadPicturePath()` captures path/URL protocol differences.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/safearray.c`

- **Purpose**: Broad conformance suite for SAFEARRAY creation, typing, indexing, locking, copying, redim, variant conversion, and record arrays.
- **Important symbols/config**:
  - Dynamic APIs: `SafeArrayAllocDescriptorEx`, `SafeArrayGetVartype`, `SafeArrayGetRecordInfo`, `SafeArrayCreateEx`.
  - Capability probes: `has_i8`, `has_int_ptr`.
  - Type matrix: `vttypes[]` with expected element sizes and `FADF_*` flags.
  - Instrumented fake `IRecordInfoImpl` tracks `GetSize`, `RecordCopy`, `RecordClear`, refcount.
- **Dependencies**: `oleauto.h` SAFEARRAY/VARIANT APIs; COM interfaces for `IUnknown` and `IRecordInfo`.
- **Integration role**: Defines expected low-level semantics for automation marshaling and language interop behavior, including historical Windows quirks.
- **Risks**:
  - High behavioral variance across Windows versions (`broken`, old-version crashes).
  - Feature flags (`FADF_*`) and lock/refcount handling are easy places for subtle regressions.
  - VT conversion rules (especially array↔BSTR and unsupported VTs) are strict.
- **Study notes**: Prioritize `test_safearray()`, `test_SafeArrayCreateEx()`, and `test_SafeArrayDestroyData()` for core invariants and tricky ownership rules.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/test_reg.idl`

- **Purpose**: Typelib fixture focused on registration and invocation behavior across interface styles.
- **Important symbols/config**:
  - Library `register_test` with fixed UUID/version/id.
  - Interface variants: non-oleautomation, `oleautomation`, `dual`, and `IDispatch`-derived forms.
  - Dispinterfaces for direct and inherited interface mapping.
  - `IInvokeTest`/`ICollection` include `DISPID_VALUE`, `propget/propputref`, retval edge signatures.
  - `module TestGetDllEntry` tests `dllname("test.dll")` + `entry(...)`.
- **Dependencies**: `oaidl.idl`, imported `stdole2.tlb`; built as typelib via `#pragma makedep typelib`.
- **Integration role**: Input for tests validating typelib registration metadata and dispatch/method signature interpretation.
- **Risks**: GUID/signature coupling with C tests; intentionally unusual combinations can expose parser/runtime incompatibilities.
- **Study notes**: Compare with `test_tlb.idl` for overlapping GUID/struct collision scenario (`test_struct3` UUID reuse note).

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/test_simple.idl`

- **Purpose**: Minimal typelib fixture for simple inheritance/reference scenarios.
- **Important symbols/config**:
  - Library `base` with UUID/id.
  - Single `IDispatch` interface `IBaseIface` exposing `simple_test()`.
- **Dependencies**: `oaidl.idl`, `stdole2.tlb`.
- **Integration role**: Lightweight baseline typelib used where full complex metadata is unnecessary.
- **Risks**: Low complexity; primary risk is UUID/signature drift versus dependent tests.
- **Study notes**: Useful as control case when isolating failures caused by complex attributes in other IDLs.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/test_tlb.idl`

- **Purpose**: Rich typelib stress fixture for `ITypeLib`/`ITypeInfo` dumping and metadata verification.
- **Important symbols/config**:
  - Library-level custom data (`custom(...)`) and identifiers.
  - Wide type coverage: structs/unions/enums/typedefs, dual/dispatch interfaces, inheritance, `[restricted]/[hidden]/[public]/[version]/[helpcontext]`.
  - Custom-data annotations at library/interface/method/param/field/property levels for `ITypeInfo2`/`ITypeLib2` checks.
  - Includes GUID-distinct but layout-identical structs (`test_struct`, `test_struct2`) used in comparisons.
- **Dependencies**: `oaidl.idl`, `stdole2.tlb`, widl/midl pragmas.
- **Integration role**: Canonical metadata corpus for typelib parser/serializer conformance tests (`typelib.c` references this).
- **Risks**: Dense attribute interactions; minor IDL edits can cause broad expected-output diffs.
- **Study notes**: Treat as golden schema; when failures appear, inspect custom-data and attribute emission first, then inheritance/dispinterface sections.

