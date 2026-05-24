# Research: sources/gaming/wine/dlls/jscript/tests/jscript.c

Source group: `group-018939-f2b4be7fbacd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/jscript/tests/jscript.c`

- **Purpose:** COM-level conformance test suite for Wine’s JScript ActiveScript engine (`CLSID_JScript`) and encoded variant (`CLSID_JScriptEncode`), validating host integration behavior rather than JS language syntax.
- **Important symbols/config:**
  - Expectation framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`, etc. for strict callback/order assertions.
  - Host stubs: custom `IDispatch` objects (`global_named_item`, `visible_named_item`, `persistent_named_item`, etc.) and `IActiveScriptSite` (`ActiveScriptSite` vtable).
  - State helpers: `test_state`, `test_no_script_dispatch`, `parse_script`.
  - Feature tests: `test_safety`, `test_invoke_versioning`, `test_named_items`, `test_code_persistence`, `test_typeinfo`, `test_case_sens`, `test_param_ids`.
  - 32/64-bit interface aliasing via `IActiveScriptParse32/64` macros.
- **Dependencies:** OLE/COM and Active Scripting headers (`ole2.h`, `activscp.h`, `objsafe.h`, `dispex.h`) and Wine test harness (`wine/test.h`).
- **Integration role:** Defines expected contract between script engine and host/container (state transitions, named item lookup, dispatch identity/scope behavior, `IObjectSafety`, `ITypeInfo`, parse flags like `SCRIPTTEXT_ISPERSISTENT`).
- **Risks/fragility:**
  - Highly order-sensitive callback expectations can fail from minor engine behavior shifts.
  - Includes compatibility exceptions (`broken(...)`, `win_skip`, `todo`-style expectations in related JS tests), so cross-engine parity is nuanced.
  - Heavy global mutable counters for reference tracking can mask issues if test flow changes.
  - TypeInfo assertions are strict and may fail on benign metadata differences.
- **Study notes:** Best read by feature clusters: lifecycle/state machine, dispatch/name resolution, scope isolation for named items, persistence semantics across `UNINITIALIZED`/`CLOSED`, then type library exposure.

---

### FILE: `sources/gaming/wine/dlls/jscript/tests/lang.js`

- **Purpose:** Large language-semantics regression script for JScript runtime behavior (truthiness, operators, scoping, eval, arguments object, prototypes, control flow, exceptions, deletion rules, labels, `with`, constructors, `instanceof`, etc.).
- **Important symbols/config:**
  - Assertions via `ok(...)`, `todo_wine_ok(...)`, and final `reportSuccess()`.
  - Host-provided helpers and fixtures: `getVT`, `v_date`, `v_cy`, `throwInt`, `throwEI`, `createArray`, `nullDisp`, `testObj`, `pureDisp`, `invokeVersion`.
  - Version-gated behavior paths (notably `invokeVersion >= 2`, `ScriptEngineMinorVersion() >= 8`).
  - Intentional edge constructs: function hoisting quirks, duplicate params, no-newline rule, overriding globals (`ActiveXObject`, `Object`, `undefined`, `NaN`, `Infinity`, `Math`) at end.
- **Dependencies:** External test host injects assertion APIs, COM/VARIANT bridge helpers, and engine metadata functions.
- **Integration role:** Acts as end-to-end script-level compatibility baseline for Wine JScript against historical Microsoft JScript behaviors, including non-standard legacy quirks.
- **Risks/fragility:**
  - Strong global-state coupling and ordering assumptions (especially late global overrides).
  - Includes behavior that is intentionally non-ES5/ES6-modern; easy to misinterpret as bugs.
  - Some expectations reflect legacy JScript-specific semantics, not generic JavaScript engines.
- **Study notes:** Partition mentally into coercion/arithmetic, execution context (`this`, `arguments`, `eval`), object/prototype model, control flow/exception semantics, and host interop value types (VT_* checks).

---

### FILE: `sources/gaming/wine/dlls/jscript/tests/regexp.js`

- **Purpose:** Dedicated regex behavior suite covering `RegExp` object semantics and string regex APIs (`exec`, `test`, `match`, `replace`, `split`, `search`).
- **Important symbols/config:**
  - Validates `lastIndex` lifecycle/coercion (numbers, strings, objects with `valueOf`, negatives, globals/non-globals).
  - Checks static match context fields: `RegExp.leftContext`, `RegExp.rightContext`, and capture statics `$1..$9`.
  - Replacement token semantics (`$$`, `$&`, `$'`, ``$` ``, numeric backrefs), replacement callback argument shapes.
  - `source` and `toString()` normalization, constructor overload behavior, flag parsing (`g/i/m`).
  - Explicit expected failure for named capture syntax `(?<a>b)` with specific JScript error number.
- **Dependencies:** Test harness functions `ok` and `reportSuccess`; engine-specific error numbering and legacy RegExp statics.
- **Integration role:** Guards one of the most compatibility-sensitive subsystems, including known legacy “standard violation” behaviors explicitly documented in comments.
- **Risks/fragility:**
  - Many assertions depend on JScript-specific legacy semantics that differ from modern ECMAScript engines.
  - Static RegExp context state can be brittle across unrelated operations.
  - Error-code assertions are platform/runtime specific.
- **Study notes:** Track tests by API (`exec/test`, `match`, `replace`, `split/search`) and separately by mutable global state (`lastIndex`, RegExp statics, captures).

---

### FILE: `sources/gaming/wine/dlls/jscript/tests/rsrc.rc`

- **Purpose:** Resource script embedding JS test files into the test module as `RCDATA`-style entries (`type 40`), with build dependency annotations.
- **Important symbols/config:**
  - `/* @makedep: ... */` lines declare source dependencies for build tooling.
  - Resource mappings like `lang.js 40 "lang.js"` and `regexp.js 40 "regexp.js"`.
  - Also packages additional suites (`api.js`, `cc.js`, SunSpider-derived scripts).
- **Dependencies:** Wine build/resource pipeline and the C test harness that loads these named resources at runtime.
- **Integration role:** Connects script test assets to executable test binary without filesystem runtime dependency.
- **Risks/fragility:**
  - Resource name/id mismatches can silently break test loading.
  - Adding/removing JS files requires synchronized updates to this manifest.
- **Study notes:** Treat as packaging manifest; when a JS test seems “missing,” verify this file first.

