# Research: sources/gaming/wine/dlls/oleaut32/tests/tmarshal.idl

Source group: `group-019305-45245e5ad448`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/tmarshal.c`

- **Purpose**: End-to-end COM/OLE Automation marshaling test suite for `oleaut32`, focused on typelib-driven proxy/stub behavior, `IDispatch::Invoke`, parameter direction semantics (`[in]/[out]/[in,out]`), interface/coclass marshalling, and external connection tracking.
- **Important symbols/configuration**:
  - Threaded host/marshal helpers: `host_object_proc`, `start_host_object*`, `end_host_object`.
  - Test COM objects: `Widget` (`IWidget`), `KindaEnum` (`IKindaEnumWidget`), `StaticWidget`, `NonOleAutomation`, `disp_obj`, `coclass_obj`, `TestDual`/secondary interfaces.
  - Typelib wiring: `register_current_module_typelib()`, `get_type_info()`, `Widget_Create()` (`CreateStdDispatch`), `START_TEST(tmarshal)` registers/unregisters `LIBID_TestTypelib` v2.5.
  - Behavior toggles/state: `testmode`, `external_connections`, `expect_last_release_closes`.
  - Coverage helpers: `test_marshal_*` functions for base types, pointers, iface/coclass, BSTR/VARIANT/SAFEARRAY/struct/array.
- **Dependencies**:
  - Win32/COM APIs: `CoMarshalInterface`, `CoUnmarshalInterface`, `CreateStdDispatch`, `ITypeInfo_Invoke`, `SafeArray*`, `Variant*`, message loop APIs.
  - Generated declarations from `tmarshal.idl` via `tmarshal.h`.
  - Wine test framework (`ok`, `todo_wine`, `win_skip`, `trace`).
- **Integration role**:
  - Consumes the typelib generated from `tmarshal.idl` and validates runtime marshaling paths in `oleaut32`.
  - Acts as broad compatibility/regression coverage across direct vtable calls and `IDispatch` automation calls.
- **Risks / fragility points**:
  - Locale/ABI/platform sensitivity (`float` ABI checks, `LCID` assumptions, `SYS_WIN32/SYS_WIN64` unregister path).
  - Timing/threading dependence (message queue creation + cross-thread marshal lifecycle).
  - Many `todo_wine` blocks mark known behavior gaps vs Windows; easy to regress silently around these edges.
  - Manual refcount expectations can fail if proxy behavior shifts.
- **Study notes**:
  - Read this together with `tmarshal.idl`; DISPIDs and attributes drive most expectations.
  - Use `testmode` branches to understand intended byref/null-pointer semantics.
  - `test_external_connection()` is key for `IExternalConnection` lifetime semantics under different marshal flags (`NORMAL`, `TABLEWEAK`).

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/tmarshal.idl`

- **Purpose**: Authoritative typelib/IDL contract for `tmarshal` tests; defines interfaces, coclasses, structs, typedefs, DISPIDs, and attributes used to validate marshaling and automation conversion.
- **Important symbols/configuration**:
  - Library identity: `library TestTypelib`, `uuid(d96d8a3e-...)`, `version(2.5)`.
  - Core test interface: `IWidget` (large matrix of signatures: vararg, optional/default, byref, arrays, SAFEARRAY, structs, interface ptrs, coclass ptrs, restricted members, lcid params).
  - Support types: `STATE`, `MYSTRUCT`, `myint_t [public]`, `array_t`, `struct thin`, `struct complex`.
  - Interop targets: `ItestDual`, `ITestSecondIface`, `ITestSecondDisp`, `ICoclass1/2`, `ISomethingFromDispatch`, `INonOleAutomation`.
  - Dispids: `enum IWidget_dispids` plus negative restricted ID (`DISPID_TM_NEG_RESTRICTED = -26`).
- **Dependencies**:
  - Imports `ocidl.idl`; references standard OLE types (`IDispatch`, `OLE_COLOR`, `SAFEARRAY`, etc.).
  - `importlib("stdole2.tlb")`.
- **Integration role**:
  - Feeds generated headers/type library consumed by `tmarshal.c`; effectively the schema under test.
  - Also includes additional interface hierarchies/dispinterfaces likely used by broader `oleaut32` test coverage.
- **Risks / fragility points**:
  - Attribute-heavy signatures (`vararg`, `restricted`, `[lcid]`, byref arrays) are easy places for marshaler divergence.
  - Negative DISPID + `restricted` behavior can vary and is explicitly tested.
  - IDL edits can invalidate many existing test expectations at once.
- **Study notes**:
  - Map each `DISPID_TM_*` to corresponding assertions in `tmarshal.c`.
  - Pay attention to pointer depth and direction attributes; they explain null-clearing/ownership expectations.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/tmarshal.rc`

- **Purpose**: Resource metadata for the `oleaut32` test executable.
- **Important symbols/configuration**:
  - `VER_FILEDESCRIPTION_STR`, `VER_INTERNALNAME_STR`, `VER_FILETYPE`.
  - Includes shared version template `common.ver`.
- **Dependencies**:
  - Build-time resource compiler + shared Wine version resource definitions.
- **Integration role**:
  - Packaging/metadata only; no marshaling logic.
- **Risks**:
  - Minimal; mostly consistency with test binary identity.
- **Study notes**:
  - Useful only for build/resource completeness, not runtime behavior analysis.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/usrmarshal.c`

- **Purpose**: Low-level wire-format validation for user marshal helpers (`BSTR_User*`, `VARIANT_User*`, `LPSAFEARRAY_User*`) used by OLE automation marshaling.
- **Important symbols/configuration**:
  - Wire inspectors: `check_safearray()`, `check_bstr()`, `check_variant_header()`.
  - Marshal callback setup: `init_user_marshal_cb()` with `USER_MARSHAL_CB`.
  - Type mapping helpers: `get_union_type()`, `get_cell_count()`, `elem_wire_size()`.
  - `HeapUnknown` test COM object to observe refcount behavior during interface marshalling.
  - Main suites: `test_marshal_LPSAFEARRAY`, `test_marshal_BSTR`, `test_marshal_VARIANT`.
- **Dependencies**:
  - `objbase.h`, `propidl.h` (for user marshal routines), COM allocator/memory APIs, Wine test framework.
- **Integration role**:
  - Verifies NDR/user-marshaler conformance details beneath higher-level `IDispatch` tests.
  - Complements `tmarshal.c`: this file validates serialized shape/size and ownership behavior directly.
- **Risks / fragility points**:
  - Strong dependence on wire size/alignment and platform differences (many win64 offsets and `broken()/todo_wine` allowances).
  - Version-specific Windows behavior around interface marshalling/refcounts may differ.
  - Tests rely on exact/near-exact layout constants, so internal marshaler changes can cause broad failures.
- **Study notes**:
  - Start with `VARIANT_UserSize/UserMarshal/UserUnmarshal` cases to understand alignment and byref allocation/reuse expectations.
  - SAFEARRAY tests cover many tricky modes: VT-less descriptors, `FADF_VARIANT`, `FADF_HAVEIID`, interface element arrays.

---

## FILE: `sources/gaming/wine/dlls/oleaut32/tests/varformat.c`

- **Purpose**: Functional tests for formatting APIs (`VarFormat*`, `VarWeekdayName`, `VarTokenizeFormatString`, `VarFormatFromTokens`, `GetAltMonthNames`) across numeric/date/string/currency scenarios.
- **Important symbols/configuration**:
  - Macro-driven checks: `FMT_NUMBER`, `VARFMT`, `VARWDN`.
  - Data tables: `VarFormat_results`, `VarFormat_date_results`, `VarFormat_namedtime_results`.
  - Test entry points: `test_VarFormatNumber`, `test_VarFormat`, `test_VarWeekdayName`, `test_VarFormatFromTokens`, `test_GetAltMonthNames`, `test_VarFormatCurrency`, `test_VarFormatDateTime`.
- **Dependencies**:
  - Locale/NLS APIs (`GetLocaleInfo*`, LCID construction), OLEAUT formatting/tokenization APIs, Wine test framework.
- **Integration role**:
  - Regression coverage for user-visible formatting behavior and locale-sensitive conversions in `oleaut32`.
  - Validates both success and argument/error paths (`E_INVALIDARG`, `DISP_E_TYPEMISMATCH`, etc.).
- **Risks / fragility points**:
  - Locale-dependent assumptions (English language, decimal separator `.`, time format) cause intentional skips in non-matching environments.
  - Some expectations are sensitive to regional settings and platform-specific formatting quirks.
- **Study notes**:
  - Separate invariant checks (error handling, null behavior) from locale-conditioned assertions.
  - `VarFormatFromTokens` tests clearly show locale-dependent parsing/formatting differences (e.g., `6,90` behavior in EN vs DE LCID).

