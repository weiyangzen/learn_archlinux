# Research: sources/gaming/wine/dlls/jscript/jscript_classes.idl

Source group: `group-018935-5ebb44eec291`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/jscript/function.c`
- **Purpose:** Implements JScript function objects (`Function`, interpreted functions, host/native/bound functions) plus `arguments` object behavior.
- **Important symbols/config:**
  - Core polymorphic type: `FunctionInstance` + `function_vtbl_t` (`call`, `toString`, `get_code`, `destructor`, `gc_traverse`).
  - Concrete variants: `InterpretedFunction`, `NativeFunction`, `BindFunction`, `HostFunction`, `HostConstructor`.
  - Builtin metadata tables: `Function_info`, `FunctionInst_info`, `InterpretedFunction_info`, `BindFunction_info`, etc.
  - Version/compat branches: `ctx->version < SCRIPTLANGUAGEVERSION_ES5`, `ctx->html_mode`.
- **Dependencies:** `jsdisp` property system, interpreter/compiler (`exec_source`, `compile_script`), GC traversal helpers, COM/IDispatch host bridge (`IWineJSDispatchHost_*`), call-frame/scope-chain internals.
- **Integration role:** Central call dispatch layer for all function invocation paths (`call/apply/bind/new`), plus constructor bootstrapping via `init_function_constr`.
- **Risks/edge cases:**
  - Several stubs: `Arguments_value`, `FunctionProt_value` are `E_NOTIMPL`.
  - Complex lifetime logic around `arguments` detachment and reference cycles; subtle bugs likely around frame teardown.
  - Bound function argument copying and GC links are manual and error-prone.
  - Host call marshaling uses manual VARIANT arrays and reverse argument order; conversion failures can leak semantics.
- **Study notes:** Trace from `Function_invoke` → vtable `call` and compare `NativeFunction_call` vs `InterpretedFunction_call`; then follow `setup_arguments_object`/`detach_arguments_object` to understand activation-object coupling.

## FILE: `sources/gaming/wine/dlls/jscript/global.c`
- **Purpose:** Implements global builtins (`eval`, `parseInt`, `parseFloat`, URI codecs, `escape/unescape`, engine version helpers, global object initialization).
- **Important symbols/config:**
  - URI classification via `uri_char_table`, `is_uri_reserved`, `is_uri_unescaped`.
  - `builtin_eval` executes compiled code with `EXEC_EVAL`/`EXEC_GLOBAL`.
  - Global properties table: `JSGlobal_props`; global init entrypoint: `init_global`.
  - ES-version branching influences property mutability and feature installation (`JSON` if `version >= 2`, `__proto__` accessor if ES6+).
- **Dependencies:** compiler/interpreter (`compile_script`, `exec_source`), object/constructor creators (`create_*_constr`), GC (`CollectGarbage`), string/number conversion helpers, Windows UTF conversion APIs.
- **Integration role:** Builds the runtime’s global namespace and wires all constructor objects onto `ctx->global`.
- **Risks/edge cases:**
  - Legacy `parseInt` behavior defaults leading `0` to octal (non-modern JS semantics).
  - `GetObject` is unimplemented.
  - URI decode paths mix custom errors and `E_FAIL` in some branches; may diverge from expected JScript URIError behavior.
  - Constructor init sequence is long and failure-sensitive; partial-init cleanup relies on higher-level teardown.
- **Study notes:** Compare `JSGlobal_decodeURI` vs `JSGlobal_decodeURIComponent` error handling and UTF-8 parsing strategy; validate against expected IE/JScript compatibility tests.

## FILE: `sources/gaming/wine/dlls/jscript/jscript.c`
- **Purpose:** Main COM Active Scripting engine implementation (`IActiveScript`, parse interfaces, properties, safety, Wine-specific extension interface).
- **Important symbols/config:**
  - Engine object: `JScript` with multiple COM vtables and state (`safeopt`, `version`, `html_mode`, queues).
  - Error wrapper: `JScriptError` + `enter_script` / `leave_script` exception plumbing.
  - State machinery: `change_state`, `decrease_state`, `exec_queued_code`.
  - Parse entrypoints: `JScriptParse_ParseScriptText`, `JScriptParseProcedure_ParseProcedureText`.
- **Dependencies:** `script_ctx_t` runtime, compiler/executor, named-item lookup, COM site callbacks (`IActiveScriptSite_*`), `init_global`, thread-local `thread_data`.
- **Integration role:** Host-facing orchestration layer controlling lifecycle, script ingestion, execution timing, error reporting, and host object bridging (`IWineJScript` methods).
- **Risks/edge cases:**
  - Many COM methods still `E_NOTIMPL` (thread APIs, clone, AddScriptlet, some properties).
  - Strong thread-affinity checks (`thread_id`) return `E_UNEXPECTED` cross-thread.
  - `ParseScriptText` behavior differs if `pvarResult` is non-null (forces immediate execution).
  - State transitions and persistent/queued code movement are subtle; regressions likely in re-init flows.
- **Study notes:** Follow one full host flow: `SetScriptSite` → `InitNew` → `ParseScriptText` (queued vs immediate) → `SetScriptState(STARTED)`.

## FILE: `sources/gaming/wine/dlls/jscript/jscript.h`
- **Purpose:** Core internal header defining runtime types, flags, error codes, and cross-module APIs.
- **Important symbols/config:**
  - Property flags/version masks: `PROPF_*`, `PROPF_HTML/ES5/ES6`.
  - Internal dispatch flags: `DISPATCH_JSCRIPT_CALLEREXECSSOURCE`.
  - Runtime classes enum `jsclass_t` (including typed arrays, map/set/weakmap, host).
  - `builtin_info_t` contract for all JS object implementations.
  - `script_ctx_t` structure: global constructors/prototypes, call stack, GC/thread/security state.
  - Full JScript error code map via `MAKE_JSERROR(...)`.
- **Dependencies:** Windows COM headers, Wine containers (`list`, `rbtree`), `jsval.h`, dispatch/host IDL-generated interfaces.
- **Integration role:** Shared ABI for nearly every `dlls/jscript` compilation unit.
- **Risks/edge cases:**
  - `script_ctx_t` layout assumptions guarded by `C_ASSERT`; changes can silently break global object indexing.
  - Extensive inline helpers/macros can hide versioned behavior differences.
- **Study notes:** Keep this open while reading implementation files; most subtle behavior is encoded as flags/macros here.

## FILE: `sources/gaming/wine/dlls/jscript/jscript.rc`
- **Purpose:** Resource strings for JScript error messages and registry script inclusion.
- **Important symbols/config:** `STRINGTABLE` entries mapped to `IDS_*` constants used by `MAKE_JSERROR`; includes `jscript.rgs` as registry resource.
- **Dependencies:** `resource.h`, error code constants in C code.
- **Integration role:** User-visible error text for exceptions and host reports.
- **Risks/edge cases:** Message wording compatibility matters for tests/apps that compare exact strings.
- **Study notes:** Cross-check new `JS_E_*` additions against corresponding `IDS_*` string entries.

## FILE: `sources/gaming/wine/dlls/jscript/jscript.rgs`
- **Purpose:** COM registration script for JScript CLSIDs, ProgIDs, categories, and file association hints.
- **Important symbols/config:**
  - CLSIDs: `JScript`, `JScript Author`, `JScript.Encode`.
  - Implemented category GUIDs for scripting engine capabilities.
  - ProgID aliases (`JavaScript`, `ECMAScript`, versioned aliases, authoring aliases).
- **Dependencies:** Consumes class IDs from `jscript_classes.idl`/generated headers.
- **Integration role:** Makes engine discoverable to COM hosts and scripting subsystem.
- **Risks/edge cases:** Misregistration breaks host discovery; alias coverage affects legacy compatibility.
- **Study notes:** Validate CLSID/progid consistency with `DllGetClassObject` and IDL declarations.

## FILE: `sources/gaming/wine/dlls/jscript/jscript.spec`
- **Purpose:** Wine export definition file for DLL entrypoints.
- **Important symbols/config:** Exposes only `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` as private stdcall exports.
- **Dependencies:** Implementations in module sources (`jscript_main.c` and registration helpers).
- **Integration role:** Controls binary ABI/export surface.
- **Risks/edge cases:** Export signature/order mismatch can break COM loading.
- **Study notes:** Minimal file; mainly ABI bookkeeping.

## FILE: `sources/gaming/wine/dlls/jscript/jscript_classes.idl`
- **Purpose:** Declares COM coclasses for JScript variants.
- **Important symbols/config:** `JScript`, `JScriptAuthor`, `JScriptEncode` with canonical UUIDs and ProgIDs.
- **Dependencies:** Used by registration/type generation pipeline.
- **Integration role:** Canonical metadata source reflected in registry and class factory dispatch.
- **Risks/edge cases:** UUID/ProgID drift vs `.rgs` or runtime class factory logic causes activation failures.
- **Study notes:** Treat as authoritative identity mapping.

## FILE: `sources/gaming/wine/dlls/jscript/jscript_main.c`
- **Purpose:** DLL entrypoint/module-level infrastructure: TLS/thread data, class factories, COM exports.
- **Important symbols/config:**
  - Global refcount `module_ref`, TLS index `jscript_tls`.
  - `thread_data` lifecycle (`get_thread_data`/`release_thread_data`) and weak-ref RB-tree setup.
  - Class factories for normal and encoded engine (`create_jscript_object(FALSE/TRUE)`).
  - `DllMain`, `DllGetClassObject`, `DllCanUnloadNow`.
- **Dependencies:** runtime init helpers (`init_strings`, `free_strings`), CLSIDs from generated headers, Wine COM plumbing.
- **Integration role:** Process/module bootstrap and object creation gateway for hosts.
- **Risks/edge cases:**
  - TLS allocation or string init failure blocks DLL attach.
  - Thread data ref management is critical for GC/weak references.
  - `dispatch_typeinfo` singleton initialization relies on interlocked publication.
- **Study notes:** Good starting point for activation/lifetime debugging before diving into runtime internals.

## FILE: `sources/gaming/wine/dlls/jscript/jsdisp.idl`
- **Purpose:** Defines Wine-specific JS dispatch interfaces and shared property metadata.
- **Important symbols/config:**
  - `struct property_info` and property flags (`PROPF_METHOD`, `PROPF_CONSTR`, attribute flags).
  - `IWineJSDispatch` (engine-side object control) and `IWineJSDispatchHost` (host bridge contract).
  - `IWineJScript` extension API for host/object interop.
  - Script version constants: `SCRIPTLANGUAGEVERSION_HTML/ES5/ES5_1/ES6`.
- **Dependencies:** Extends `IDispatchEx` via `dispex.idl`; consumed by C modules (`function.c`, host integration, global init).
- **Integration role:** Contract boundary between engine core and external host objects.
- **Risks/edge cases:** Host implementers must satisfy strict call/property semantics; mismatch can surface as `E_UNEXPECTED` or conversion failures.
- **Study notes:** Map these interfaces directly to calls in `HostFunction_*` and `HostConstructor_*` in `function.c`.

## FILE: `sources/gaming/wine/dlls/jscript/jsglobal.idl`
- **Purpose:** Type library definitions for JScript global/object dispinterfaces and DISPIDs.
- **Important symbols/config:** `library JSGlobal` with `GlobalObj`, constructor objects, and instance dispinterfaces (`ArrayInstance`, `FunctionInstance`, etc.).
- **Dependencies:** Includes `jsglobal_dispid.h` numeric IDs; imported by COM/type-info tooling.
- **Integration role:** Provides automation/type-info compatibility surface expected by COM clients.
- **Risks/edge cases:** IDL method/property set includes legacy members; implementation gaps can cause runtime `E_NOTIMPL` despite typelib exposure.
- **Study notes:** Compare IDL surface vs actual builtin tables to detect missing or intentionally deferred features.

## FILE: `sources/gaming/wine/dlls/jscript/jsglobal_dispid.h`
- **Purpose:** Central DISPID constant map for global and builtin objects.
- **Important symbols/config:** Dense ranges for `GlobalObj`, `MathObj`, `ArrayInstance`, `FunctionInstance`, etc.
- **Dependencies:** Referenced by `jsglobal.idl` and dispatch/type-info logic.
- **Integration role:** Ensures stable member IDs for automation invocation.
- **Risks/edge cases:** Changing numeric IDs is binary-compat breaking for automation consumers.
- **Study notes:** Use when tracing `IDispatchEx`/DISPID-based call paths.

## FILE: `sources/gaming/wine/dlls/jscript/json.c`
- **Purpose:** Implements `JSON.parse` and `JSON.stringify` (ES5-era behavior) plus JSON object creation.
- **Important symbols/config:**
  - Parse context: `json_parse_ctx_t`, recursive `parse_json_value`.
  - String decode: `parse_json_string`, `unescape_json_string`; `html_mode` chooses unescape behavior.
  - Reviver support via `transform_json_object`.
  - Stringify context: buffer/stack/gap/replacer handling, cycle detection via stack membership.
- **Dependencies:** parser helpers (`parse_decimal`, identifier checks), object/array creation, property enumeration via `IDispatchEx`, conversion helpers.
- **Integration role:** Exposed as global `JSON` object in `init_global` for `version >= 2`.
- **Risks/edge cases:**
  - Multiple `FIXME` paths (`toJSON` not used, array replacer unsupported, generic syntax failures).
  - Error returns often `E_FAIL` instead of fully modeled JS `SyntaxError`/`TypeError`.
  - Manual UTF/unescape and recursive traversal may diverge from strict modern semantics.
- **Study notes:** Verify behavior against ES5 tests focusing on reviver deletions, cycle detection, and whitespace/gap formatting.

## FILE: `sources/gaming/wine/dlls/jscript/jsregexp.c`
- **Purpose:** Implements RegExp objects, constructor behavior, execution (`exec/test`), global match state, and static RegExp constructor properties (`$1..$9`, contexts).
- **Important symbols/config:**
  - Runtime object: `RegExpInstance` with compiled `regexp_t *`, source string, `lastIndex` cached as both int and `jsval_t`.
  - Core execution path: `do_regexp_match_next`, `regexp_match_next`, `run_exec`.
  - Builtins metadata: `RegExp_info`, `RegExpInst_info`, `RegExpConstr_info`.
  - Flag parser: `parse_regexp_flags` supports `g`, `i`, `m`, `y`.
- **Dependencies:** regex engine (`regexp_new`, `regexp_execute`), temp heap pool, array/object constructors, global match state in `script_ctx_t`.
- **Integration role:** Supplies `RegExp` constructor/object behavior used throughout string methods and global state (`ctx->last_match`, parens, contexts).
- **Risks/edge cases:**
  - Some flag/semantics support is partial or legacy-biased; constructor call modes have limited flag handling.
  - `lastIndex` coercion and zero-length match progression are manual and bug-prone.
  - Uses shared global match context side effects that may differ by version/host expectations.
- **Study notes:** Examine `regexp_match_next` flags (`REM_*`) and how they control context updates; that is key to compatibility with replace/match/test behaviors.

