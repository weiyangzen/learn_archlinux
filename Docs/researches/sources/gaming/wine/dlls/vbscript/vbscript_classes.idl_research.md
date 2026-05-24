# Research: sources/gaming/wine/dlls/vbscript/vbscript_classes.idl

Source group: `group-019573-219ce5f64f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vbscript/vbscript.c`
- **Purpose:** Core VBScript engine COM implementation (`IActiveScript`, parsing, debug stub, procedure parsing, object safety) plus runtime state/error plumbing.
- **Important symbols/config:** `VBScript` state container, `VBScriptError`, `change_state`/`decrease_state`, `exec_global_code`, `lookup_named_item`, `report_script_error`, `VBScriptFactory_CreateInstance`; 32/64-bit vtbl aliasing via `CTXARG_T`/interface typedef macros.
- **Dependencies:** `vbscript.h` runtime types, Active Scripting COM APIs, Wine list/rbtree helpers, security/object safety (`objsafe.h`), compiler/exec helpers (`compile_script`, `exec_script`, etc.) from other units.
- **Integration role:** Runtime coordinator between host (`IActiveScriptSite`), compiled code objects (`vbscode_t`), named host items, and script/global dispatch objects.
- **Risks:** Many `E_NOTIMPL` paths (thread APIs, debug attrs, typelib add, clone); thread-affinity checks (`thread_id`) can cause host surprises; manual memory/list lifecycle is complex; global function replacement may hide earlier definitions.
- **Study notes:** Trace `SetScriptSite` → `InitNew` → `ParseScriptText` → `SetScriptState(STARTED)` for startup behavior; inspect pending execution semantics and persistent named item/script reuse on re-init.

### `sources/gaming/wine/dlls/vbscript/vbscript.h`
- **Purpose:** Central internal ABI for VBScript runtime/compiler/executor.
- **Important symbols/config:** `script_ctx_t`, `vbscode_t`, `function_t`, `ScriptDisp`, `named_item_t`; opcode table `OP_LIST`/`vbsop_t`; `SP_CALLER_UNINITIALIZED`; version macros (`5.8`, build `16978`).
- **Dependencies:** Win32/COM headers (`ole2`, `dispex`, `activscp`, `activdbg`), Wine list/rbtree, generated class/dispatch constants headers.
- **Integration role:** Contract layer tying parser, bytecode executor, COM dispatch wrappers, global builtins, and regexp support.
- **Risks:** High coupling; header constant drift vs IDL/RC possible; inline identifier compare (`vbs_wcsicmp`) assumes ASCII-only identifiers.
- **Study notes:** Treat this as index of subsystems; opcode metadata is key for interpreter semantics and operand encoding.

### `sources/gaming/wine/dlls/vbscript/vbscript.rc`
- **Purpose:** Resource strings for VBScript compile/runtime errors and engine captions.
- **Important symbols/config:** `VBSE_*` IDs mapped to English messages; `VBS_COMPILE_ERROR`/`VBS_RUNTIME_ERROR`; includes `vbscript.rgs` as `WINE_REGISTRY`.
- **Dependencies:** `vbscript_defs.h` numeric IDs; Win32 resource loader (`LoadStringW` usage in `vbscript_main.c`).
- **Integration role:** User-facing/localizable error text source and registry embedding in DLL resources.
- **Risks:** Message-ID mismatch with `vbscript_defs.h` breaks diagnostics; only English table shown here.
- **Study notes:** Verify all raised HRESULT/error codes can map to these strings.

### `sources/gaming/wine/dlls/vbscript/vbscript.rgs`
- **Purpose:** COM/progid/file-association registration script.
- **Important symbols/config:** CLSIDs `{B54F3741..43...}` for engine/author/encode; `VBScript.RegExp`; implemented categories; `VBSFile` shell commands (`wscript`, `cscript`, `notepad`).
- **Dependencies:** Consistency with `vbscript_classes.idl` and class factory support in DLL.
- **Integration role:** Makes scripting engine discoverable/launchable via COM and `.vbs`-style shell verbs.
- **Risks:** Registration drift from actual supported classes/interfaces; host behavior depends on correct category GUIDs.
- **Study notes:** Cross-check CLSID/progid mapping against `DllGetClassObject` coverage.

### `sources/gaming/wine/dlls/vbscript/vbscript.spec`
- **Purpose:** Export definition for DLL entrypoints.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Implementations elsewhere in module.
- **Integration role:** Defines binary-facing COM server contract.
- **Risks:** Missing/mismatched exports would break COM activation/registration.
- **Study notes:** Minimal surface; useful for confirming intended external ABI.

### `sources/gaming/wine/dlls/vbscript/vbscript_classes.idl`
- **Purpose:** COM coclass declarations for VBScript engine and RegExp class.
- **Important symbols/config:** Coclasses `VBScript`, `VBScriptAuthor`, `VBScriptEncode`, `VBScriptRegExp`; threading model annotations (`both` vs `apartment`); progids.
- **Dependencies:** Registration/type library generation toolchain.
- **Integration role:** Authoritative metadata feeding registry/type info expectations.
- **Risks:** Threading/progid metadata must match runtime behavior and registration scripts.
- **Study notes:** Compare UUIDs/progids directly with `.rgs` and factory dispatch logic.

### `sources/gaming/wine/dlls/vbscript/vbscript_defs.h`
- **Purpose:** Numeric constant catalog: DISPIDs and VBScript error codes.
- **Important symbols/config:** Large `DISPID_GLOBAL_*` set, `DISPID_ERR_*`, regexp DISPIDs, `VBSE_*` error numbers, `VBS_*` engine error IDs.
- **Dependencies:** Consumed by IDL interfaces and runtime dispatch/error mapping.
- **Integration role:** Stable ABI glue for late-bound automation and error translation.
- **Risks:** Any renumbering/regression is ABI-breaking; shared constants span multiple typelibs (`GlobalObj`, regex).
- **Study notes:** Use as source of truth when debugging wrong method/property invocation IDs.

### `sources/gaming/wine/dlls/vbscript/vbscript_main.c`
- **Purpose:** DLL bootstrap: class factories, module lifecycle, heap arena utilities, shared `IDispatch` typeinfo cache.
- **Important symbols/config:** `heap_pool_*` allocator, `get_vbscript_string`, `DllMain`, `DllGetClassObject`, static factories for `VBScript` and `VBScriptRegExp`.
- **Dependencies:** `vbscript.h`, `vbsglobal.h`, `vbsregexp55.h`, COM/type library APIs.
- **Integration role:** Entry hub that wires COM activation to engine/regexp constructors and provides common infra.
- **Risks:** Custom allocator correctness/perf sensitivity; singleton `dispatch_typeinfo` lifetime/thread race handled via interlocked CAS but still subtle.
- **Study notes:** Heap pool behavior explains many allocations in parser/runtime structs; inspect on leak/corruption issues.

### `sources/gaming/wine/dlls/vbscript/vbsglobal.idl`
- **Purpose:** Type library contract for VBScript global functions/constants and `Err` object.
- **Important symbols/config:** `library VBScript_Global`; `dispinterface GlobalObj` (large builtins surface) and `ErrObj`; DISPID mapping from `vbscript_defs.h`.
- **Dependencies:** `stdole2.tlb`, OLE Automation, dispatch IDs in shared defs header.
- **Integration role:** Defines automation-visible scripting API shape used by hosts and late-binding clients.
- **Risks:** Signature/DISPID drift from implementation causes runtime dispatch failures; optional-arg semantics are fragile.
- **Study notes:** This is the canonical API list for conformance testing of builtins.

### `sources/gaming/wine/dlls/vbscript/vbsregexp10.idl`
- **Purpose:** VBScript RegExp 1.0 type library definitions.
- **Important symbols/config:** `IRegExp`, `IMatch`, `IMatchCollection`; basic properties (`Pattern`, `IgnoreCase`, `Global`) and methods (`Execute`, `Test`, `Replace` with `BSTR` replacement).
- **Dependencies:** Shared regexp DISPIDs from `vbscript_defs.h`.
- **Integration role:** Back-compat automation contract for older regexp clients.
- **Risks:** Must remain binary-compatible with legacy scripting clients expecting 1.0 signatures.
- **Study notes:** Compare with 5.5 IDL to understand API evolution.

### `sources/gaming/wine/dlls/vbscript/vbsregexp55.idl`
- **Purpose:** VBScript RegExp 5.5 type library (extended regex object model).
- **Important symbols/config:** Adds `IRegExp2` (`Multiline`, `Replace(VARIANT)`), `IMatch2` (`SubMatches`), `IMatchCollection2`, `ISubMatches`; same coclass CLSID `RegExp` defaulting to newer interface.
- **Dependencies:** Same DISPID constants and OLE Automation infrastructure.
- **Integration role:** Primary modern regexp automation surface used by many hosts/apps.
- **Risks:** Interface versioning/dual-interface compatibility must be preserved; replacement argument widening (`VARIANT`) can introduce coercion edge cases.
- **Study notes:** Key compatibility point is exposing both older and newer interface UUIDs while keeping DISPID behavior aligned.

