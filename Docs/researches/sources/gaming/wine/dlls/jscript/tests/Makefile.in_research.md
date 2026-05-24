# Research: sources/gaming/wine/dlls/jscript/tests/Makefile.in

Source group: `group-018938-fc0fcc847588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/jscript/tests/Makefile.in`
- **Purpose:** Build definition for the `jscript.dll` Wine test module in this directory.
- **Important configuration:** `TESTDLL = jscript.dll`; `IMPORTS = oleaut32 ole32 advapi32`; `SOURCES` includes `activex.c`, `caller.c`, `jscript.c`, `rsrc.rc`, `run.c`.
- **Dependencies:** COM/OLE (`ole32`), automation/variant and scripting plumbing (`oleaut32`), registry APIs (`advapi32`).
- **Integration role:** Wires native C test entrypoints plus resource/script packaging into one test DLL consumed by Wine’s test runner.
- **Risks:** `api.js`/`cc.js` are not listed directly here, so their execution path depends on `rsrc.rc`/`run.c`; if resource wiring drifts, JS tests can silently stop being exercised.
- **Study notes:** Start with `run.c` and `rsrc.rc` next to map how JS files are embedded/loaded at runtime.

### `sources/gaming/wine/dlls/jscript/tests/activex.c`
- **Purpose:** End-to-end ActiveXObject behavior test for JScript host integration, especially security policy checks and COM object activation.
- **Important symbols/config:**
  - Expectation harness macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`.
  - Security knobs: `QS_SecMgr_hres`, `ProcessUrlAction_*`, `QueryCustomPolicy_*`, `AllowIServiceProvider`.
  - Test COM identities: `CLSID_JScript`, `CLSID_TestObj`, `TESTOBJ_CLSID`, `GUID_CUSTOM_CONFIRMOBJECTSAFETY`.
  - Host/test COM implementations: `IInternetHostSecurityManager`, `IServiceProvider`, `IObjectWithSite`, `IClassFactory`, `IDispatchEx`, `IActiveScriptSite`.
- **Dependencies:** Active Scripting (`activscp.h`), dispatch extensions (`dispex.h`), object safety (`objsafe.h`), URL security policy (`urlmon.h`, `mshtmhst.h`), registry/class object registration (`advapi32` + COM).
- **Integration role:** Simulates a browser-like host around JScript and verifies call ordering and failure semantics for `new ActiveXObject(...)`, including `SetSite`, security manager access, and policy gates.
- **Risks:**
  - Highly order-sensitive; tiny engine call-sequence changes can break tests.
  - Uses HKCR writes (`Wine.Test\CLSID`) and class registration; cleanup failures can leak state.
  - Error assertions rely on exact legacy JScript number (`-2146827859`) behavior.
- **Study notes:** Focus on `create_script()`, `test_ActiveXObject()`, `ServiceProvider_QueryService()`, and `InternetHostSecurityManager_*()` to understand the trust/activation pipeline.

### `sources/gaming/wine/dlls/jscript/tests/api.js`
- **Purpose:** Large behavioral conformance suite for JScript built-ins, host objects, coercion rules, exceptions, and legacy engine quirks.
- **Important symbols/config:**
  - Error code constants (`JS_E_*`) and `exception_array` mapping expected `name` + `number`.
  - Harness utilities: `ok(...)`, `testException(...)`, `testSyntaxError(...)`, `testFunctions(...)`, `testObjectInherit(...)`.
  - Version gating with `invokeVersion` (notably JSON behavior and legacy differences).
  - Host-provided interop helpers/objects: `reportSuccess`, `testObj`, `nullDisp`, `createArray`, `getVT`, `isWin64`.
- **Dependencies:** Runs inside Wine JScript harness, relying on host-exposed COM/automation bridge and test helpers from native side.
- **Integration role:** Acts as the broad regression net for language/runtime semantics, including `String/Array/Date/Math/Function/Error`, `eval` direct vs indirect semantics, `VBArray`, `Enumerator`, and JSON parse/stringify walk behavior.
- **Risks:**
  - Very broad and brittle; changes in any coercion edge-case can cascade.
  - Locale/time variability is partly mitigated (many checks use invariant properties), but date parsing expectations are strict.
  - Legacy-compat branches (`invokeVersion < 2`) can hide regressions if version detection is wrong.
- **Study notes:** Read by thematic blocks (coercion, exceptions, JSON, Date, function binding, host interop) rather than linearly; the file is effectively a spec-by-example.

### `sources/gaming/wine/dlls/jscript/tests/caller.c`
- **Purpose:** Validates caller-context propagation and variant conversion services exposed during script invocation.
- **Important symbols/config:**
  - Expectation points: `testArgConv`, `testGetCaller`, `testGetCallerJS`, `testGetCallerNested`, `OnEnterScript`, `OnLeaveScript`.
  - Core interfaces: `IVariantChangeType` via `SID_VariantConversion`, caller resolution via `SID_GetCaller`.
  - Conversion test machinery: `test_change_type()`, `test_change_types()`, `conv_results_t`.
  - Host dispatch surface: `testObj` with DISPIDs for argument-conversion and caller tests.
- **Dependencies:** Active Scripting + COM dispatch extensions; relies on script site callbacks and service-provider querying behavior.
- **Integration role:** Ensures JScript provides expected service objects during host/native callbacks and nested script calls, and that conversion semantics match JScript rules for VT types.
- **Risks:**
  - Sensitive to callback ordering (`OnEnterScript`/`OnLeaveScript` expectations).
  - Checks identity equality for service objects (`change_type == script_change_type`), so implementation refactors can break tests without semantic regressions.
- **Study notes:** `run_scripts()` is the control flow hub; follow it to see initial JS setup, dispatch extraction, and invocation with/without external caller SP.

### `sources/gaming/wine/dlls/jscript/tests/cc.js`
- **Purpose:** Tests JScript conditional compilation (CC) syntax/semantics (`@cc_on`, `@if/@elif/@else/@end`, `@set`) and predefined `@_...` variables.
- **Important symbols/config:**
  - CC predefineds: `@_jscript`, `@_jscript_version`, `@_jscript_build`, architecture flags (`@_win32/@_win64/@_x86/@_amd64`).
  - Error mapping for CC parser failures: `exception_map` with `JS_E_*`.
  - Validation helper `testException(src,id)` for compile-time/parse-time failures.
- **Dependencies:** Requires a JScript engine mode that supports classic Microsoft conditional compilation extensions.
- **Integration role:** Guards legacy compatibility behavior still expected by Windows-script-host-era code; complements `api.js` by covering non-ECMAScript extensions.
- **Risks:**
  - CC syntax is non-standard and parser-fragile; tokenizer/preprocessor changes can break many expectations.
  - Architecture-dependent assertions branch on `isWin64`, so host wiring for that flag must be correct.
- **Study notes:** Treat this as parser/preprocessor tests, not runtime JS logic; many lines intentionally contain non-parseable JS outside CC-ignored regions.

