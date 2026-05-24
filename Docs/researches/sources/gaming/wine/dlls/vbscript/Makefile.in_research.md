# Research: sources/gaming/wine/dlls/vbscript/Makefile.in

Source group: `group-019570-ae5b40c66a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/vbscript/Makefile.in`

- **Purpose:** Build definition for Wine’s `vbscript.dll` implementation.
- **Important symbols/configuration:** `MODULE = vbscript.dll`; `IMPORTS = oleaut32 ole32 user32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; version metadata (`5,8,7601,16978`); source list spans parser/compiler/interpreter/runtime glue (`parser.y`, `compile.c`, `interp.c`, `global.c`, `vbdisp.c`, regex files, IDLs, resources).
- **Dependencies:** COM/OLE automation and Win32 user APIs via imported DLLs.
- **Integration role:** Declares the full compilation unit set for the VBScript engine layer in Wine; ties parsing, bytecode generation, execution, dispatch objects, and typelib/COM definitions together.
- **Risks:** `--prefer-native` can change runtime behavior in mixed native/builtin environments; source list implies multiple semantic subsystems that must stay in sync (AST/opcodes/interpreter/dispatch).
- **Study notes:** Start from this file to map subsystem boundaries quickly; use it as the canonical inventory for VBScript engine components.

## FILE: `sources/gaming/wine/dlls/vbscript/compile.c`

- **Purpose:** Translates parsed VBScript AST into Wine VBScript bytecode (`instr_t` stream in `vbscode_t`), including functions/classes, control flow, declarations, and compile-time error mapping.
- **Important symbols/configuration:**  
  `compile_ctx_t`, `statement_ctx_t`; instruction emitters (`push_instr_*`); label system (`LABEL_FLAG`, `alloc_label`, `resolve_labels`); expression/statement compilers (`compile_expression`, `compile_statement` and per-node helpers); function/class builders (`create_function`, `compile_class`); collision checks (`check_script_collisions`); entrypoints (`compile_script`, `compile_procedure`).
- **Dependencies:** Parser output/types (`parse.h`, `parser.tab.h`, `parser_ctx_t`); VM opcode contract (`OP_*`, `instr_info` from `OP_LIST`); script runtime structures (`script_ctx_t`, `ScriptDisp`, named items/classes/functions); COM types (`BSTR`, `DATE`, `SAFEARRAYBOUND`).
- **Integration role:** Core “front-end to VM” bridge: parser AST in, executable code objects out; establishes symbol tables/locals/consts/class metadata consumed later by interpreter/dispatch.
- **Risks:**  
  Manual memory/lifetime management across mixed allocators (`heap_pool`, `malloc/realloc`, BSTR pool); many semantic edge-paths (error trapping via `OP_catch`, stack discipline for loops/with/foreach); explicit `FIXME`/`E_NOTIMPL` branches for unsupported syntax/semantics; correctness tightly coupled to opcode argument typing and label patching invariants.
- **Study notes:**  
  Read in order: `compile_script` orchestration -> `compile_func` lifecycle -> `compile_statement` switch -> expression emitters; then inspect collision rules and recent native-compat comments (literal-compare flags, cross-parse class name checks).

## FILE: `sources/gaming/wine/dlls/vbscript/global.c`

- **Purpose:** Implements VBScript global built-ins and constants (including `Err`) via a custom COM `IDispatch` object (`BuiltinDisp`), plus helpers for conversion, formatting, security-gated object creation, and dynamic `Eval/Execute`.
- **Important symbols/configuration:**  
  `BuiltinDisp` COM vtable methods (`Builtin_Invoke`, `Builtin_GetIDsOfNames`); builtin metadata table `global_props[]` (name, handler, flags, arity, constants); `err_props[]`; conversion/return helpers (`to_int`, `to_string`, `return_*`); security/object helpers (`get_sec_mgr`, `create_object`, `GUID_CUSTOM_CONFIRMOBJECTSAFETY`); dynamic execution (`Global_Eval`, `Global_Execute`, `Global_ExecuteGlobal`) using `compile_script`.
- **Dependencies:** OLE Automation (`VariantChangeType*`, `Var*`, SAFEARRAY APIs, BSTR); Active Scripting site interfaces (`IActiveScriptSite*`, UI/security services); COM activation/monikers (`CoGetClassObject`, `MkParseDisplayName`); Win32 locale/date/time/messagebox APIs.
- **Integration role:** Runtime standard library surface for scripts; central dispatch path for most intrinsic VBScript functions/constants and error object semantics; links script execution context to host security/UI services.
- **Risks:**  
  Compatibility-sensitive behavior across locale/codepage/date math and string byte-vs-char APIs; multiple `E_NOTIMPL` areas (`InputBox`, `LoadPicture`, `Erase`, some property puts); security behavior depends on `safeopt` and host-provided security manager; large monolithic table/function surface increases regression risk.
- **Study notes:**  
  Use `global_props[]` as the capability map; verify behavior families separately (coercion, string ops, date/time, array helpers, formatting, dynamic execution, COM object creation); pay attention to null/empty/nothing error-code semantics and locale-first parsing/formatting paths.

