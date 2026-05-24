# Research: sources/gaming/wine/dlls/vbscript/tests/noexplicit.vbs

Source group: `group-019575-131dd6d82098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vbscript/tests/lang.vbs`

**Purpose**
- Master conformance suite for VBScript language/runtime behavior in Wine.
- Validates parser, expression semantics, type coercion, control flow, procedures/functions, classes/properties, arrays, dynamic code execution, error mapping, and locale behavior.

**Important symbols / configuration**
- `Option Explicit` enabled; undeclared names should fail unless explicitly tested through dynamic code.
- Core harness calls: `ok(...)`, `reportSuccess()`, `getVT(...)`, `isNull(...)`, `isNullDisp(...)`, plus host objects like `testObj`, `collectionObj`, `indexedObj`, `unkObj`.
- Heavy use of `On Error Resume Next` + `Err.Number` assertions for exact VBScript error-code compatibility.
- Defines many local test helpers (`testOctalLiteralErrors`, `TestNumericOverflow`, `testLogicalBstrErr`, `test_index_non_array`, etc.) and many inline classes to probe dispatch/property semantics.

**Dependencies**
- VBScript test host providing assertion/report helpers and COM fixtures (`testObj`, collection/indexed objects, unknown object).
- COM automation components: `Scripting.Dictionary`, `vbscript.regexp`.
- OLE Automation behavior (variant type tags and `Var*` operator semantics) is assumed and cross-checked.

**Integration role**
- High-value regression net for `dlls/vbscript`: parser/interpreter changes, variant coercion paths, dispatch invocation, and runtime error translation.
- Also indirectly guards `oleaut32` interaction (notably variant comparisons/operators) from VBScript-facing regressions.

**Risks / fragility**
- Extremely broad/brittle: small parser or coercion changes can break many assertions.
- Locale-sensitive parts (`SetLocale`, `Format*`, date parsing) depend on LCID behavior; failures may appear environment-specific.
- Some behavior differs by arch/host (`VT_I8`/`UI*` handling comments indicate 32/64-bit variance).
- Dynamic `Execute`/`ExecuteGlobal` tests are sensitive to compilation-unit scoping implementation details.

**Study notes**
- Best read by thematic blocks: literals/coercion, operators, flow, procedures/classes, arrays, dynamic execution, errors, locale.
- Error expectations are part of contract (e.g., 13 type mismatch, 91 object variable not set, 1002 syntax error, 1031 invalid number).
- File doubles as spec-like documentation of “native VBScript compatibility,” especially around tricky literal-vs-nonliteral comparison paths.

---

## `sources/gaming/wine/dlls/vbscript/tests/noexplicit.vbs`

**Purpose**
- Focused behavioral test for scripts **without** `Option Explicit`.

**Important symbols / configuration**
- Intentionally omits `Option Explicit`.
- Checks:
  - write to undeclared variable creates it (`x = 1`);
  - read undeclared variable yields `Empty` (`getVT(y) = "VT_EMPTY*"`, `y = ""`);
  - indexed assignment to undeclared variable errors (`13`);
  - `Erase` undeclared variable errors as type mismatch (`13`) in this mode.
- Ends with `reportSuccess()`.

**Dependencies**
- Test harness helpers: `ok`, `getVT`, `reportSuccess`.

**Integration role**
- Complements `lang.vbs` by isolating implicit-variable semantics, preventing regressions when explicit/implicit symbol resolution logic changes.

**Risks / fragility**
- Small file but semantically sensitive: engine symbol-table policy changes can silently alter all outcomes.
- Error-number exactness is required.

**Study notes**
- Useful as a minimal reproducer for undeclared-variable behavior differences between explicit vs non-explicit compilation units.

---

## `sources/gaming/wine/dlls/vbscript/tests/regexp.vbs`

**Purpose**
- Conformance tests for VBScript `RegExp` object behavior and API surface.

**Important symbols / configuration**
- `Option Explicit`.
- Creates regex via both `CreateObject("vbscript.regexp")` and `New RegExp`.
- Validates defaults: `Pattern=""`, `IgnoreCase=False`, `Global=False`, `Multiline=False`.
- Exercises:
  - `Test`, `Execute`, match collections (`Count`, `Item`, `FirstIndex`, `Length`, `SubMatches`);
  - grouping/submatch typing (`VT_BSTR` vs `VT_EMPTY`);
  - case sensitivity, escaping, alternation/captures;
  - replace semantics including `$'`, ``$` ``, `$&`, `$$`, numeric/string/bool replacements;
  - global vs single replacement behavior.
- Uses helper `test_replace(...)` controlled by `test_global`.

**Dependencies**
- COM `RegExp` implementation exposed by vbscript.
- Harness: `ok`, `getVT`, `reportSuccess`.

**Integration role**
- Regression coverage for regex COM object, dispatch properties/methods, and replacement-token expansion semantics.

**Risks / fragility**
- Regex semantics can vary subtly; replacement token behavior is particularly regression-prone.
- Depends on exact COM behavior and collection object contracts.

**Study notes**
- Good compact spec for expected VBScript RegExp interop surface and replacement-string rules.

---

## `sources/gaming/wine/dlls/vbscript/tests/rsrc.rc`

**Purpose**
- Resource script embedding test `.vbs` files into the test binary/resources.

**Important symbols / configuration**
- `@makedep` annotations for each script: `api.vbs`, `error.vbs`, `lang.vbs`, `noexplicit.vbs`, `regexp.vbs`.
- Resource entries like `lang.vbs 40 "lang.vbs"` use resource type/id `40`.

**Dependencies**
- Wine build/resource tooling honoring `@makedep` and compiling RC resources.

**Integration role**
- Connects script files to test harness runtime loading; without this, VBScript test scripts are not packaged/available.

**Risks / fragility**
- Missing `@makedep` or resource entry can cause stale builds or runtime “script not found” behavior.
- Resource type/id coupling (`40`) must match loader expectations.

**Study notes**
- This file is the packaging glue; functional test logic lives in the `.vbs` files, but discovery/execution depends on these resource bindings.

