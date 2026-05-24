# Research: sources/gaming/wine/dlls/atl100/tests/Makefile.in

Source group: `group-018479-76edc5cef0a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/atl100/tests/Makefile.in`

**Purpose**
- Defines the Wine test DLL build for ATL 10.0 test coverage (`atl100.dll` test module).

**Important symbols/config**
- `TESTDLL = atl100.dll`: target test binary.
- `IMPORTS = uuid atl100 oleaut32 ole32 advapi32 user32`: explicit runtime/link dependencies.
- `EXTRADEFS = -D_ATL_VER=_ATL_VER_100`: forces ATL version macro path for ATL100-specific behavior.
- `SOURCES = atl.c`: single test source file.

**Dependencies**
- ATL runtime (`atl100`) plus COM/OLE and Win32 APIs (`ole32`, `oleaut32`, `advapi32`, `user32`, `uuid`).

**Integration role**
- Hooks this test into Wine’s test harness for the `atl100` DLL implementation.
- Ensures tests compile against ATL 10 interfaces/ABI assumptions.

**Risks**
- Version define hard-codes ATL100; behavior drift vs newer ATL versions is expected and intentional.
- Dependency list implies tests may fail/skew when COM security/registry/windowing subsystems differ.

**Study notes**
- This file is minimal but critical: it documents the exact test surface and version pinning.
- Any added test source or new API usage should update `IMPORTS` here first.

---

## `sources/gaming/wine/dlls/atl100/tests/atl.c`

**Purpose**
- Comprehensive behavioral test suite for Wine’s ATL100 implementation, focused on COM helpers, ActiveX hosting helpers, type library resolution, registry category registration, and module/class-object helper APIs.

**Important symbols/configuration**
- Test GUID constants:
  - `CLSID_Test`, `CATID_CatTest1`, `CATID_CatTest2` (+ string forms) for registry category tests.
- Input strings for ActiveX creation paths:
  - ProgID/CLSID URL/MSHTML/file-path inputs (`progid1W`, `clsid1W`, `url1W`, `mshtml*`, `html_str`).
- Privilege/UAC helpers:
  - `is_token_admin()`, `is_process_limited()` gate registry-writing tests.
- Core test blocks:
  - `test_winmodule()` (`AtlWinModuleInit`, create-window-data list behavior).
  - `test_regcat()` (`AtlRegisterClassCategoriesHelper`, per-user registration query).
  - `test_typelib()` (`AtlLoadTypeLib` with `scrrun.dll` and `mshtml.dll`).
  - `test_cp()` (`AtlAdvise`/`AtlUnadvise`) using stub `IConnectionPoint(Container)`.
  - `test_source_iface()` (`AtlGetObjectSourceInterface`) via stub `IDispatch`, optional `IProvideClassInfo2`, `IPersist`.
  - `test_ax_win()`, `test_AtlAxAttachControl()`, `test_AtlAxCreateControl()` for ATL ActiveX window/control creation flows.
  - `test_AtlComModuleGetClassObject/RegisterClassObjects/RevokeClassObjects()` for null/empty object map edge cases.
- `todo_wine` usage marks known Wine divergence from expected Windows behavior.

**Dependencies**
- Win32/COM headers and APIs (`windef`, `winbase`, `winuser`, COM interfaces).
- ATL APIs from `atlbase.h`.
- MSHTML/exdisp type info and CLSIDs (`mshtml.h`, `exdisp.h`).
- Wine test framework (`wine/test.h`) for assertions and expected-failure tracking.

**Integration role**
- Acts as a conformance/compatibility guardrail for Wine ATL100 behavior against Windows semantics.
- Covers both API return contracts and side effects (registry keys, window class registration, object/container outputs, thread-bound list extraction).

**Risks**
- Environment-sensitive tests:
  - Admin/UAC-dependent registry checks (`HKCR`) can skip or vary.
  - Requires COM components like `WebBrowser`, `mshtml`, `scrrun`; missing components alter outcomes.
- File-system side effects:
  - Creates/deletes temp `test.html`; failure cleanup can impact reruns.
- Potential fragility in string/path assertions (e.g., typelib path suffix checks).
- `todo_wine` blocks indicate unresolved compatibility gaps that may hide regressions if not revisited.

**Study notes**
- Good map of ATL helper expectations for null args and partial initialization cases.
- Stubbed COM vtables isolate ATL behavior cleanly; useful pattern for future tests.
- `START_TEST(atl)` execution order is meaningful: initializes COM once, runs all focused subtests, then uninitializes.

