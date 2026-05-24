# Research: sources/gaming/wine/dlls/msscript.ocx/tests/msscript.idl

Source group: `group-019124-121cea8fa1ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msscript.ocx/tests/Makefile.in`

- **Purpose**: Defines the Wine test module build inputs for `msscript.ocx`.
- **Important configuration**
  - `TESTDLL = msscript.ocx`: binds tests to the ScriptControl OCX target.
  - `IMPORTS = user32 gdi32 ole32 oleaut32 advapi32`: links GUI, COM/OLE automation, and registry APIs needed by tests.
  - `SOURCES = msscript.c msscript.idl`: test logic + IDL contract used by generated headers/proxies.
- **Dependencies**: Wine test harness/build system and Win32 COM/OLE libs listed in `IMPORTS`.
- **Integration role**: Entry point for compiling and wiring this test suite into Wine’s `dlls/msscript.ocx/tests`.
- **Risks / notes**: If imports drift from actual API usage, link/runtime failures can appear late; keep aligned with test code.

## FILE: `sources/gaming/wine/dlls/msscript.ocx/tests/msscript.c`

- **Purpose**: End-to-end behavioral test suite for `MSScriptControl.ScriptControl` in Wine, including COM interface surface, state machine behavior, script execution APIs, modules/procedures collections, and error propagation.
- **Important symbols and test scaffolding**
  - Expectation macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`, etc. enforce call ordering and side effects.
  - Custom fake script engine:
    - `CLSID_TestScript` + temporary registry entries (`init_registry`, `register_script_engine`).
    - Mock interfaces: `IClassFactory`, `IActiveScript`, `IActiveScriptParse`, `IObjectSafety`, `IDispatchEx`, `ITypeInfo`, `ITypeComp`, `IActiveScriptError`.
  - Global state controls: `site`, `emulated_script_state`, `parse_item_name`, `parse_flags`, `DispatchEx_available`, `TypeComp_available`, `ActiveScriptError_stage`.
  - Procedure metadata model: `custom_engine_funcs[]` + helper mapping/functions (`memid_to_func_index`, `get_func_desc`).
- **Dependencies**
  - COM/OLE and Active Scripting headers (`ole2.h`, `activscp.h`, `dispex.h`, `objsafe.h`, etc.).
  - Wine test runtime (`wine/test.h`) and Windows registry/class object registration APIs.
  - Runtime dependencies on installed script engines (VBScript/JScript) plus optional custom in-process fake engine path.
- **Integration role**
  - Validates Wine’s `msscript.ocx` against Windows-like behavior across:
    - object model (`Language`, `State`, `Timeout`, `AllowUI`, `UseSafeSubset`, `SitehWnd`)
    - execution (`AddCode`, `Eval`, `ExecuteStatement`, `Run`)
    - object/module/procedure collections and enumerators
    - connection points, view/control interfaces, `IOleObject`/`IOleControl`/`IQuickActivate`
    - script error object caching/fill-in semantics.
- **Risks / fragility**
  - Heavy reliance on exact HRESULTs/call sequences; implementation refactors can break tests despite equivalent behavior.
  - Version-specific behavior already acknowledged with `todo_wine`, `broken()`, and disabled crash-prone paths (`if (0)` blocks).
  - Global mutable test state increases coupling between subtests if cleanup/order changes.
  - Registry/class registration side effects (`HKEY_CLASSES_ROOT`) require reliable teardown (`init_registry(FALSE)`).
- **Study notes**
  - Read as two layers: native-engine black-box assertions, then custom-engine white-box call-flow assertions.
  - For debugging failures, start from unmet `CHECK_EXPECT*`/`CHECK_CALLED*` and inspect which mock interface path was exercised.
  - The custom engine path is especially useful for understanding expected Active Scripting host interactions.

## FILE: `sources/gaming/wine/dlls/msscript.ocx/tests/msscript.idl`

- **Purpose**: Declares COM type library contract for Microsoft Script Control 1.0 used by tests (and likely by Wine IDL generation).
- **Important symbols/configuration**
  - Library: `MSScriptControl` (`uuid 0e59f1d2-...`, version `1.0`).
  - Core enum: `ScriptControlStates` (`Initialized`, `Connected`).
  - Interfaces:
    - `IScriptControl` (primary automation surface)
    - `IScriptModuleCollection`, `IScriptModule`
    - `IScriptProcedureCollection`, `IScriptProcedure`
    - `IScriptError`
  - Event source dispinterface: `DScriptControlSource` (`Error`, `Timeout`).
  - Coclasses: `ScriptControl` plus noncreatable helper coclasses (`Procedure`, `Procedures`, `Module`, `Modules`, `Error`).
  - Dispatch IDs are explicitly fixed (important for automation compatibility).
- **Dependencies**
  - Imports `oaidl.idl` and `stdole2.tlb`; uses Automation types (`BSTR`, `VARIANT`, `SAFEARRAY`, `IDispatch`).
- **Integration role**
  - Canonical ABI/API contract that test code validates against; ensures dispatch IDs, signatures, and COM identity match expected Microsoft behavior.
- **Risks / notes**
  - Any IDL drift (UUIDs, DISPIDs, signatures) can silently break interop even if implementation compiles.
  - Case-insensitive and optional-argument semantics in runtime tests derive from this contract; changes need coordinated test updates.

