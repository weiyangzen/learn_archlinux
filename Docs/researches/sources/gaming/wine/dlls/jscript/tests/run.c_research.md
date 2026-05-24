# Research: sources/gaming/wine/dlls/jscript/tests/run.c

Source group: `group-018940-1c71cc3dc8ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/jscript/tests/run.c`

### Purpose
Comprehensive Wine conformance test harness for JScript Active Scripting behavior. It validates host/script COM interop (`IActiveScript`, `IActiveScriptParse`, `IDispatchEx`), invocation flags, property semantics, error reporting, eval/procedure parsing, encoding handling (`JScript.Encode`), object lifetime/GC interactions, and compatibility across invoke-version modes (`0` and `2`).

### Important symbols and configuration
- Engine selection:
  - `CLSID_JScript`, `CLSID_JScriptEncode`
  - `engine_clsid` switches normal vs encoded engine tests.
- 32/64 interface mapping:
  - `_WIN64` macro remaps `IActiveScriptParse*`/`IActiveScriptParseProcedure2*` calls to 64-bit or 32-bit variants.
- Expectation framework:
  - `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` track exact callback/invocation order.
- Host dispatch surface:
  - `Global` (`IDispatchEx`) emulates named-item host object and routes many test DISPIDs in `Global_GetDispID` + `Global_InvokeEx`.
  - Additional host/test objects: `testObj`, `pureDisp`, `dispexFunc`, `testcallerobj`, `testDestrObj`, enum object, bind-event handler object.
- Key global toggles/state:
  - `strict_dispid_check`, `testing_expr`, `invoke_version`, `use_english`, `script_disp`, `script_engine`, `script_error`.
- Error constants and DISPIDs:
  - Explicit JScript HRESULTs (`JS_E_*`) and large DISPID map for deterministic dispatch behavior checks.

### Dependencies
- Windows COM/Active Scripting APIs:
  - `ole2.h`, `dispex.h`, `activscp.h`
  - interfaces like `IActiveScriptSite`, `IActiveScriptError`, `IActiveScriptProperty`, `IDispatchEx`.
- Wine test runtime:
  - `wine/test.h` macros (`ok`, `todo_wine`, `win_skip`, `trace`, etc.).
- Embedded script resources:
  - `lang.js`, `api.js`, `regexp.js`, `cc.js`, benchmark scripts (`dna.js`, `base64.js`, `validateinput.js`).

### Integration role
This is a high-value compatibility gate for Wine’s JScript implementation. It models real host behavior (named items, service provider/caller propagation, event binding, deletion semantics, exceptions, locale behavior) and ensures script engine behavior matches native expectations, including edge cases and known deviations flagged with `todo_wine`.

### Risks and fragility points
- Locale/UI-language sensitivity:
  - Error-string checks are hardcoded English; guarded by `is_lang_english()` but still brittle.
- Heavy global mutable state:
  - Many tests rely on globals and ordered expectations; can create inter-test coupling.
- COM lifetime assumptions:
  - Several stubs use fixed `AddRef/Release` returns; good for test isolation but easy to misuse in refactor.
- Native-behavior drift:
  - Multiple `todo_wine` and `broken(...)` branches encode platform/version quirks; changing engine internals can regress subtle behavior.
- Encoding/BOM edge cases:
  - `run_encoded_tests` and `run_bom_tests` assert specific parser failures/successes that may vary by parser changes.

### Study notes
- Core execution pipeline:
  - `create_script` → `set_script_prop(SCRIPTPROP_INVOKEVERSIONING)` → `parse_script` / `parse_script_expr` / `invoke_procedure`.
- Best anchors for behavior understanding:
  - `Global_GetDispID` and `Global_InvokeEx` (host contract),
  - `test_error_reports` (error model),
  - `test_invokeex` + `test_members` + `test_destructors` (dispatch semantics, prototype resolution, GC/lifetime),
  - `run_tests` (master scenario matrix).
- Entry point behavior:
  - `START_TEST(run)` performs environment capability checks (`check_jscript`), runs full suite in invoke versions 0 and 2, then encoded/procedure/optional benchmark paths.

