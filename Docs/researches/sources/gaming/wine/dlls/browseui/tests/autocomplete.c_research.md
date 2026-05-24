# Research: sources/gaming/wine/dlls/browseui/tests/autocomplete.c

Source group: `group-018503-bfdc14c4dbbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/browseui/tests/Makefile.in`
- **Purpose**: Declares the Wine test module build inputs for `browseui` tests.
- **Important configuration**
  - `TESTDLL = browseui.dll`: associates tests with the `browseui` DLL test target.
  - `IMPORTS = ole32`: links COM/OLE runtime support needed by tests.
  - `SOURCES = autocomplete.c progressdlg.c`: defines the two test translation units included in this test binary.
- **Dependencies**: Build-time dependency on Wine test infrastructure and `ole32` import.
- **Integration role**: Entry point for the test build system; controls which browseui COM-behavior tests are compiled and run.
- **Risks**
  - Missing `IMPORTS` entries can cause unresolved symbols at link/runtime.
  - Omitting a source file silently drops test coverage.
- **Study notes**: This file is the authoritative list for browseui test coverage surface in this directory.

### `sources/gaming/wine/dlls/browseui/tests/autocomplete.c`
- **Purpose**: Unit-tests COM autocomplete components, mainly `CLSID_ACLMulti` aggregation behavior and `CLSID_ACListISF` interface identity/round-tripping.
- **Important symbols / behaviors**
  - `TestACL` mock object implements both `IEnumString` and `IACList`.
  - Vtables: `TestACLVtbl`, `TestACL_ACListVtbl`.
  - Core mock methods:
    - `TestACL_Next` enumerates predefined strings via COM-allocated buffers.
    - `TestACL_Reset` rewinds enumeration.
    - `TestACL_Expand` tracks call count and returns programmable HRESULT (`expret`).
  - `test_ACLMulti()` validates:
    - `QueryInterface` support (`IEnumString`, `IACList`, `IObjMgr`, optional `IEnumACString`).
    - default empty enumeration semantics.
    - append/remove behavior through `IObjMgr`.
    - merge/enumeration ordering across multiple appended ACLs.
    - `Expand` propagation and HRESULT handling across ACL list members, including XP/Vista behavioral variance comments.
  - `test_ACListISF()` validates interface consistency (`IACList` <-> `IEnumString`) on same object instance.
- **Dependencies**
  - COM and shell interfaces from `shlobj.h`, `shldisp.h`, `shlwapi.h`, `shlguid.h`.
  - Wine test macros (`ok`, `win_skip`, `todo_wine`, `trace`).
- **Integration role**: Regression guard for browseui autocomplete COM contract compatibility against Windows behavior (including version quirks).
- **Risks**
  - Mock `Release` does not free object memory; tests rely on explicit `CoTaskMemFree`, so reuse outside this pattern risks leaks.
  - Assertions compare only first character in `expect_str`; could miss full-string mismatches.
  - OS-version-dependent expectations (`XP` vs `Vista`) can hide behavior drift if not interpreted carefully.
- **Study notes**
  - Good reference for how Wine tests model multi-interface COM mocks.
  - Useful map of expected `ACLMulti` error-propagation rules (`S_OK` tolerance vs hard errors like `E_OUTOFMEMORY`, `E_FAIL`).

### `sources/gaming/wine/dlls/browseui/tests/progressdlg.c`
- **Purpose**: Minimal COM interface compliance test for `CLSID_ProgressDialog`.
- **Important symbols / behaviors**
  - `test_IProgressDialog_QueryInterface()` checks:
    - object creation via `CoCreateInstance(..., IID_IProgressDialog)`.
    - `QueryInterface(IID_IUnknown, NULL)` returns `E_POINTER`.
    - successful QI to `IUnknown` and `IOleWindow`.
    - round-trip QI from `IOleWindow` back to `IProgressDialog`.
  - Uses `win_skip` when ProgressDialog is unavailable.
- **Dependencies**
  - `shlobj.h` for `IProgressDialog` / CLSID / interface IDs.
  - COM runtime (`CoInitialize`, `CoUninitialize`).
  - Wine test framework macros.
- **Integration role**: Smoke/regression test for browseui progress dialog COM identity and interface exposure.
- **Risks**
  - Narrow coverage: only QI semantics, no behavioral API testing (`StartProgressDialog`, progress updates, cancel flow).
  - Environment-dependent availability may reduce effective coverage if frequently skipped.
- **Study notes**: Treat this as a baseline COM conformance check; additional functional tests would be needed for dialog behavior/state transitions.

