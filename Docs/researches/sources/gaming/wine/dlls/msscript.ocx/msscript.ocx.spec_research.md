# Research: sources/gaming/wine/dlls/msscript.ocx/msscript.ocx.spec

Source group: `group-019123-ec96bc2030bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msscript.ocx/Makefile.in`
- Purpose: Build definition for Wine’s `msscript.ocx` (Microsoft Script Control ActiveX emulation).
- Important symbols/configuration: `MODULE = msscript.ocx`; `IMPORTS = gdi32 user32 ole32 oleaut32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; sources are `msscript.c`, `msscript.idl`, `msscript.rc`.
- Dependencies: Core COM/OLE/Automation/user32-gdi32 runtime DLLs.
- Integration role: Wires code + typelib + registry resources into one OCX module that can be COM-activated.
- Risks: `--prefer-native` can shift behavior depending on native DLL availability, which may hide Wine implementation gaps during some runs.
- Study notes: This file is the top-level linkage map; use it to quickly infer runtime surface and exported resource inputs.

## `sources/gaming/wine/dlls/msscript.ocx/msscript.c`
- Purpose: Main implementation of Script Control COM object (`CLSID_ScriptControl`) and related automation interfaces (`IScriptControl`, modules/procedures/errors, OLE control plumbing, class factory).
- Important symbols/configuration: `ScriptControl`, `ScriptHost`, `ScriptModule`, `ScriptProcedureCollection`, `ScriptError`; typelib cache (`typelib`, `typeinfos[]`); engine startup via `init_script_host`; execution via `parse_script_text` and `run_procedure`; safety toggle via `set_safety_opts`; exported factory path `DllGetClassObject` -> `ScriptControl_CreateInstance`.
- Dependencies: Active Scripting (`IActiveScript`, `IActiveScriptParse`, `IActiveScriptSite*`), COM automation (`IDispatch`, `ITypeInfo`, `ITypeComp`), OLE control interfaces (`IOleObject`, `IViewObjectEx`, etc.), Wine list/debug infrastructure.
- Integration role: Acts as adapter between Automation clients (VB/VBA/COM hosts) and underlying script engines selected by `Language` ProgID; exposes module/procedure introspection and error object to mimic MSScriptControl behavior.
- Risks: Large `FIXME`/`E_NOTIMPL` surface (events, many OLE verbs, connection point advise, timeout enforcement, service provider behavior) can break host compatibility; timeout property is mostly ignored; some lifecycle paths are subtle (shared host across modules, cached type info/dispatch invalidation on state changes); thread model assumptions are mostly apartment-style with limited explicit synchronization beyond refcount atomics.
- Study notes: Start from `ScriptControl_put_Language` (engine creation lifecycle), then `AddCode/Eval/Run` path, then `IScriptModuleCollection`/`IScriptProcedureCollection` enumeration and caching. For bug triage, prioritize stubs marked `FIXME` and script error propagation (`OnScriptError` + `IScriptError` lazy fill).

## `sources/gaming/wine/dlls/msscript.ocx/msscript.idl`
- Purpose: Declares the COM type library for MSScriptControl (interfaces, DISPIDs, coclasses, library/progid metadata).
- Important symbols/configuration: `library MSScriptControl` (`LIBID 0e59f1d2...`), `ScriptControlStates` enum, interfaces `IScriptControl`, `IScriptError`, `IScriptModule*`, `IScriptProcedure*`, event dispinterface `DScriptControlSource`, coclass `ScriptControl` with ProgIDs `MSScriptControl.ScriptControl(.1)`.
- Dependencies: `oaidl.idl`, `stdole2.tlb`; drives generated headers/proxies/typeinfo used by runtime dispatch.
- Integration role: Contract source that `msscript.c` implements via `get_typeinfo`/`ITypeInfo_Invoke` and that registration exposes to COM clients.
- Risks: Any IDL/runtime mismatch (DISPID signatures, optional params, vararg semantics for `Run`) causes automation failures that are hard to diagnose.
- Study notes: Treat as authoritative ABI. Cross-check each implemented method in `msscript.c` against IDL before changing behavior.

## `sources/gaming/wine/dlls/msscript.ocx/msscript.ocx.spec`
- Purpose: Wine export specification for OCX entrypoints.
- Important symbols/configuration: Stubs `DLLGetDocumentation`; private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- Dependencies: Wine loader/export machinery.
- Integration role: Defines what external callers and COM registration infrastructure can invoke from the built module.
- Risks: Stubbed/non-implemented exports may limit compatibility with consumers expecting full ActiveX/doc support.
- Study notes: Validate exported names/calling conventions when investigating activation/registration issues.

## `sources/gaming/wine/dlls/msscript.ocx/msscript.rc`
- Purpose: Resource script embedding registry script for COM class registration.
- Important symbols/configuration: `2 WINE_REGISTRY msscript.rgs` with makedep on `msscript.rgs`.
- Dependencies: Wine resource compiler + registry script parser.
- Integration role: Pulls registration data into module so `DllRegisterServer` machinery can apply it.
- Risks: If `.rgs` diverges from IDL/implementation CLSIDs or categories, registration succeeds but runtime activation/host behavior breaks.
- Study notes: This is a thin wrapper; real registration semantics are in `msscript.rgs`.

## `sources/gaming/wine/dlls/msscript.ocx/msscript.rgs`
- Purpose: COM registry template for ScriptControl class/progid/category registration.
- Important symbols/configuration: Registers `CLSID {0e59f1d5...}`; sets `Control`, `MiscStatus` (`'1'='132499'`), implemented categories (safety/active script related CATIDs), ProgID tree for `ScriptControl` and `MSScriptControl.ScriptControl.1`.
- Dependencies: Windows/Wine COM registry conventions and category manager expectations.
- Integration role: Enables COM lookup by ProgID/CLSID and advertises control capabilities/safety categories to hosts.
- Risks: Category flags directly affect whether hosts permit script execution in trusted/untrusted contexts; incorrect `MiscStatus` bits can change container behavior.
- Study notes: Compare CATIDs and status flags against native MSScriptControl when debugging host policy or design-time activation differences.

