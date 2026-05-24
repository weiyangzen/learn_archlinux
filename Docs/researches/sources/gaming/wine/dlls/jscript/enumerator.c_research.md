# Research: sources/gaming/wine/dlls/jscript/enumerator.c

Source group: `group-018934-962d3c843d36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/jscript/decode.c`
- **Purpose:** Implements decoding for script blocks encoded by Microsoft `screnc.exe` (`#@~^ ... ^#~@`) before JScript parsing/execution.
- **Key symbols/config:** `pick_encoding[64]`, `dictionary[][3]`, and `digits[]` define the transformation tables; `decode_dword()` decodes 6-char packed values plus `==`; `decode_source()` performs full stream decode with checksum validation.
- **Behavioral details:** Supports escape sequences after `@` (`@#`, `@&`, `@!`, `@*`, `@$`) and only ASCII payload bytes (`< 128`) for dictionary lookup.
- **Dependencies/integration:** Uses JScript error codes (`JS_E_INVALID_CHAR`), `HRESULT`, and Wine debug macros; designed as an input pre-processing step for engine/compiler pipeline.
- **Risks:** Strict format assumptions; unsupported escape/char paths return `E_FAIL`; checksum or marker mismatch hard-fails decode; only partial charset support.
- **Study notes:** Track where `decode_source()` is called in script loading to confirm when encoded blocks are accepted and how mixed encoded/plain segments are handled.

## `sources/gaming/wine/dlls/jscript/dispex.c`
- **Purpose:** Core dynamic object/property system (`jsdisp_t`) implementing `IDispatchEx` behavior, prototype-chain resolution, property descriptors, host-object bridging, and GC support.
- **Key symbols/config:** `prop_type_t` (`PROP_JSVAL`, `PROP_BUILTIN`, `PROP_PROTREF`, `PROP_ACCESSOR`, `PROP_DELETED`, `PROP_EXTERN`), hash/indexing (`string_hash`, `get_props_idx`, `GOLDEN_RATIO`), and flags (`PROPF_*`, `fdex*`, `FDEX_VERSION_MASK`).
- **Major subsystems:**  
  - Property lookup/create/update (`find_prop_name*`, `ensure_prop_name`, `update_external_prop`).  
  - Get/put/invoke semantics (`prop_get`, `prop_put`, `invoke_prop_func`, DispatchEx vtbl).  
  - Descriptor semantics (`jsdisp_define_property`, writable/configurable enforcement).  
  - Enumeration (`jsdisp_next_prop`, prototype ref filling).  
  - Object lifecycle + mark/sweep-like GC (`gc_run`, `gc_process_linked_*`, `unlink_jsdisp`).
- **Dependencies/integration:** Heavy coupling with `engine.c` call/invoke paths, `engine.h` bytecode semantics, host interfaces (`IWineJSDispatchHost`), COM typeinfo (`ITypeInfo/ITypeComp`), and many helpers in `jscript.h`.
- **Risks:** Complexity around `PROP_PROTREF` invalidation, volatile external props, case-insensitive name collisions (TypeInfo ambiguity), and GC unlink ordering; correctness depends on strict refcount discipline.
- **Study notes:** Follow call chains from `DispatchEx_InvokeEx` and `jsdisp_define_property` to verify ES3/ES5 compliance edges; GC traversal hooks (`builtin_info->gc_traverse`) are critical extension points.

## `sources/gaming/wine/dlls/jscript/engine.c`
- **Purpose:** Bytecode interpreter and execution engine for JScript language semantics, including scope handling, call frames, expression references, exceptions, and operator execution.
- **Key symbols/config:** `exprval_t` abstraction (`JSVAL`, `IDREF`, `STACK_REF`, `INVALID`), fixed VM stack (`stack_size = 0x40000`), call/scope structures (`call_frame_t`, `scope_chain_t`), and opcode dispatch via `op_funcs[]` / `op_move[]`.
- **Major execution flow:** `exec_source()` builds frame/scope/variable object state; `enter_bytecode()` runs opcode loop; errors unwind through `unwind_exception()` and `except_frame_t` catch/finally metadata.
- **Language/runtime integration:** Implements ECMA operations (property access, calls/new, arithmetic/comparison, `typeof`, `instanceof`, `in`, control flow, `with`, try/catch/finally, eval path); routes object operations through `dispex.c` (`disp_*`, `jsdisp_*`).
- **Dependencies:** Uses compiler output (`bytecode_t`, `function_code_t`), conversion helpers (`to_number`, `to_object`, `to_string`), error pipeline (`throw_error`, `set_error_value`), COM dispatch (`IDispatch/IDispatchEx`).
- **Risks:** High statefulness and many ref/ownership transfers; detached-scope logic for closures/eval is subtle; stack/base offset correctness is safety-critical; host interop paths can diverge from internal object semantics.
- **Study notes:** Validate closure-detach behavior (`detach_scope_chain`, `detach_variable_object`) and mixed native/bytecode call transitions (`EXEC_RETURN_TO_INTERP`) when debugging hard runtime bugs.

## `sources/gaming/wine/dlls/jscript/engine.h`
- **Purpose:** Interpreter ABI contract: opcode list, bytecode/instruction formats, function metadata, call/scope structures, and core execution API declarations.
- **Key symbols/config:** `OP_LIST` macro is the single opcode registry used to build `jsop_t`, dispatch tables, and argument expectations (`ARG_*`); execution flags (`EXEC_GLOBAL`, `EXEC_CONSTRUCTOR`, `EXEC_RETURN_TO_INTERP`, `EXEC_EVAL`).
- **Data model:** `instr_t`, `function_code_t` (nested functions, vars/params, scope-indexed locals), `bytecode_t` pools/heaps/source mapping, `vars_buffer`, `scope_chain_t`, `call_frame_t`, `jsexcept_t`.
- **Dependencies/integration:** Shared by parser/compiler and runtime (`engine.c`, other runtime modules); links bytecode generation to VM semantics through consistent opcode and operand layout.
- **Risks:** Any mismatch between `OP_LIST` ordering and runtime tables (`op_funcs`, `op_move`) is catastrophic; struct layout changes affect many modules.
- **Study notes:** Treat `OP_LIST` as the authoritative ISA; when adding/changing opcodes, audit compiler emission and interpreter handlers together.

## `sources/gaming/wine/dlls/jscript/enumerator.c`
- **Purpose:** Implements JScript `Enumerator` object (legacy IE/JScript collection iteration wrapper over COM `_NewEnum`/`IEnumVARIANT`).
- **Key symbols/config:** `EnumeratorInstance` holds `enumvar`, current `item`, and `atend`; builtins: `atEnd`, `item`, `moveFirst`, `moveNext`; constructor path via `EnumeratorConstr_value`.
- **Behavioral details:** On construction, invokes target object’s `DISPID_NEWENUM`, queries `IEnumVARIANT`, prefetches first item, and advances via `enumvar_get_next_item()`.
- **Dependencies/integration:** Uses variant/jsval conversion, `init_dispex` object model, and GC hook (`Enumerator_gc_traverse`) to mark current item references.
- **Risks:** Non-collection or unexpected `_NewEnum` return types fail; error path handling depends on COM variant correctness; iteration state can silently end (`atend`) on `Next` failure.
- **Study notes:** Useful interop hotspot when scripting COM collections; verify `_NewEnum` host behavior and VT types when debugging Enumerator failures.

## `sources/gaming/wine/dlls/jscript/error.c`
- **Purpose:** Implements JScript error objects/constructors (`Error`, `TypeError`, etc.), conversion from runtime HRESULTs to script-visible exceptions, and message/source population.
- **Key symbols/config:** `Error_toString`, `error_constr`, `init_error_constr`, `throw_error`, `handle_dispatch_exception`, `set_error_location`, `create_builtin_error`; mapping from `JS_E_*` to specific constructor in `create_builtin_error`.
- **Behavioral details:** Creates error instances with `number`, `message`, `description`; supports both function/constructor invocation for error constructors; formats resource-string messages via `LoadStringW`.
- **Dependencies/integration:** Tied to interpreter exception lifecycle (`engine.c` unwind path), property system (`jsdisp_define_data_property`), and host COM exceptions (`EXCEPINFO` conversion).
- **Risks:** Correct HRESULT-to-error-class mapping is essential for compatibility; resource-string assumptions affect localized messages; partial/unimplemented invoke flags return `E_NOTIMPL`.
- **Study notes:** When exception behavior differs from Windows JScript, inspect `create_builtin_error` classification and `Error_toString` ES-version-specific branches first.

