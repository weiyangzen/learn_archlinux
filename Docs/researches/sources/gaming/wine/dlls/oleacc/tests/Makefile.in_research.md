# Research: sources/gaming/wine/dlls/oleacc/tests/Makefile.in

Source group: `group-019298-ebec6740933a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleacc/tests/Makefile.in`
- **Purpose**: Declares the Wine test module build for `oleacc` tests.
- **Important configuration**
  - `TESTDLL = oleacc.dll`: test target is attached to `oleacc` test suite.
  - `IMPORTS = ole32 oleacc oleaut32 user32`: links COM/OLE, accessibility APIs, automation types, and windowing runtime.
  - `SOURCES = main.c`: single test source file.
- **Dependencies**: Build-time dependency on Wine test infrastructure and these imported DLLs.
- **Integration role**: Entry point for wiring the runtime/ABI dependencies so `main.c` tests run under Wine’s test harness.
- **Risks / notes**
  - If any import changes ABI availability (especially `oleacc` exports), tests may skip/fail early.
  - Minimal file; behavior is fully driven by `main.c`.

## `sources/gaming/wine/dlls/oleacc/tests/main.c`
- **Purpose**: Large conformance/regression suite for MSAA/`oleacc` behavior (API return codes, COM identity, proxy/wrapper behavior, default accessible objects for common controls, focus/state/role semantics).
- **Important symbols / structure**
  - **Expectation macros**: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` enforce call-order/occurrence in mocked interfaces.
  - **Mock COM objects**
    - `Accessible` / `Accessible_child` implement `IAccessible` + `IOleWindow` with controllable behavior.
    - `Object` (`IUnknown`) used for `LresultFromObject` / `ObjectFromLresult` reference and marshaling tests.
  - **Special constants/IDs**
    - `NAVDIR_INTERNAL_HWND` (`10`) used in `accNavigate` path to expose HWND for wrapper logic.
    - `SID_AccFromDAWrapper` service GUID used to unwrap Dynamic Annotation wrapper via `IServiceProvider`.
  - **Test window procs**
    - `test_window_proc` handles `WM_GETOBJECT` for several `OBJID_*` paths.
    - `test_query_class` validates `OBJID_QUERYCLASSNAMEIDX` query behavior.
- **Key dependency surfaces**
  - Win32/UI: window classes, focus APIs, hit-testing, message loop/threading.
  - COM/OLE: `CoInitializeEx`, `IUnknown`, `IServiceProvider`, `IOleWindow`, `IEnumVARIANT`.
  - Accessibility APIs: `GetRoleText*`, `GetStateText*`, `AccessibleObjectFrom*`, `CreateStdAccessibleObject`, `AccessibleChildren`, `WindowFromAccessibleObject`, `LresultFromObject`.
- **Integration role**
  - Validates Wine `oleacc` against Windows-observed behavior, including edge cases and historical quirks (`todo_wine`, `broken(...)` markers).
  - Exercises both direct objects and proxy/wrapper layers (`IIS_IsOleaccProxy`, DA wrapper service).
- **Risks / fragile areas**
  - **OS-version variance** explicitly encoded (`broken`, comments for XP/Win98/Win10 differences), so expected results are intentionally non-uniform.
  - **Focus/foreground dependence** can be timing/environment sensitive in CI/headless runs.
  - **Cross-process object marshaling path** (`CreateProcessA` child invocation) is sensitive to command-line parsing and process startup behavior.
  - **Reference-count correctness** is critical; many checks assume exact final refcounts (`Accessible.ref == 1`, etc.).
- **Study notes**
  - Start from `START_TEST(main)` to see execution order and init/skip gates (`GetProcessHandleFromHwnd` availability).
  - Read helper validators first: `iface_cmp`, `check_acc_state`, `check_acc_hwnd`, `check_acc_vals`.
  - Core behavior clusters to study in order:
    1. Text APIs: `test_getroletext`, `test_GetStateText`
    2. Object marshaling/window retrieval: `test_LresultFromObject`, `test_WindowFromAccessibleObject`
    3. Object acquisition routes: `test_AccessibleObjectFromWindow/Event/Point`
    4. Default object behavior: `test_default_client_accessible_object`, `test_default_edit_accessible_object`
    5. Class coverage/proxy service: `test_CreateStdAccessibleObject_classes`, `check_acc_proxy_service`

