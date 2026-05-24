# Research: sources/gaming/wine/dlls/vbscript/tests/Makefile.in

Source group: `group-019574-3316fa57ee7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vbscript/tests/Makefile.in`
**Purpose**
- Build manifest for the `vbscript` test module in Wine’s test framework.

**Important symbols/configuration**
- `TESTDLL = vbscript.dll`: tests are bound to the VBScript DLL test target.
- `IMPORTS = oleaut32 ole32 advapi32`: core COM/OLE/registry/security runtime dependencies for test executables.
- `SOURCES`: mixes C harness tests (`caller.c`, `createobj.c`, `run.c`, `vbscript.c`), resources (`rsrc.rc`), and IDL (`vbsregexp55.idl`).

**Dependencies**
- Wine test infrastructure plus COM/OLE libraries via imports.
- IDL and resource compilation stages are required for full test binary generation.

**Integration role**
- Central wiring point that determines which VBScript behavior tests are compiled and linked into this test DLL.

**Risks**
- Missing source entries here silently exclude test coverage.
- Import list drift can break runtime COM behavior coverage in subtle ways.

**Study notes**
- Use this file first to understand test surface area and where to look next for behavior-level assertions.


## `sources/gaming/wine/dlls/vbscript/tests/api.vbs`
**Purpose**
- Large VBScript conformance suite validating builtin constants, conversion routines, string/date/math functions, locale behavior, error codes, and variant type semantics.

**Important symbols/configuration**
- Helper routines: `GetDimensions`, `ToString`, and many `Test*` wrappers normalize assertions.
- Relies heavily on host-provided helpers like `ok`, `getVT`, `isEnglishLang`, `doubleAsString`, `collectionObj`, `firstDayOfWeek`, `reportSuccess`.
- Uses custom classes (`EmptyClass`, `ValClass`, default-property classes) to stress dispatch/default-member coercion paths.
- Contains explicit locale switching via `SetLocale` / `GetLocale` and restoration logic.

**Dependencies**
- VBScript engine runtime and standard intrinsic function set.
- Host test harness exposing assertion and diagnostics helpers.
- COM object usage in-script (`CreateObject("Scripting.Dictionary")`, `new RegExp`).

**Integration role**
- End-to-end behavioral oracle for VBScript semantics from script level.
- Complements C-side COM-host tests by asserting final language-visible outcomes and exact `Err.Number`/variant type behavior.

**Risks**
- Highly locale-sensitive branches (`isEnglishLang`, `SetLocale`) can produce environment-specific failures.
- Very broad surface means failures may be hard to localize without grouping by function family.
- Some checks intentionally encode legacy quirks (rounding, coercion, null propagation), so “cleanups” can cause regressions.

**Study notes**
- Best read by domains: constants/types, string ops, conversion funcs, date/time funcs, math funcs, escape/filter/byte-string funcs, locale APIs.
- Pay attention to explicit error expectations (`94`, `13`, `5`, `450`, etc.); these are key compatibility contracts.


## `sources/gaming/wine/dlls/vbscript/tests/caller.c`
**Purpose**
- Tests `IServiceProvider` caller-context propagation and `SID_GetCaller` behavior through `IDispatchEx::InvokeEx` and nested script calls.

**Important symbols/configuration**
- 32/64-bit parser interface macro mapping (`IActiveScriptParse32/64`).
- Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`) enforce call-order and event behavior.
- Custom objects:
- `sp_caller_obj`: fake caller `IServiceProvider`.
- `testObj` (`IDispatchEx`): exposes `testGetCaller*` methods.
- `ActiveScriptSite`: supplies named item `"test"` and enter/leave callbacks.
- DISPID constants: `DISPID_TEST_TESTGETCALLER`, `...VBS`, `...NESTED`.

**Dependencies**
- COM scripting interfaces: `IActiveScript`, `IActiveScriptParse`, `IDispatchEx`, `IActiveScriptSite`, `IServiceProvider`.
- Wine test framework (`wine/test.h`).

**Integration role**
- Verifies host/engine contract for caller service visibility across:
- direct script invocation,
- host-initiated `InvokeEx` with/without caller SP,
- nested script re-entry.
- Validates `OnEnterScript` / `OnLeaveScript` event sequencing around nested execution.

**Risks**
- Sensitive to exact invocation semantics and call ordering; small engine changes can break expectations.
- Uses stubbed refcounts and minimal COM implementations; suitable for contract tests, not lifecycle stress tests.

**Study notes**
- Follow flow in `run_scripts()` first, then inspect `Test_InvokeEx()` switch cases for behavioral assertions.
- The `SID_GetCaller` + `IID_NULL` negative query checks are key edge cases.


## `sources/gaming/wine/dlls/vbscript/tests/createobj.c`
**Purpose**
- Validates `CreateObject`/`GetObject` behavior under security manager policies, class factory outcomes, object safety checks, and `IObjectWithSite` integration.

**Important symbols/configuration**
- Configurable globals emulate host/security outcomes:
- `QS_SecMgr_hres`, `ProcessUrlAction_policy/hres`,
- `CreateInstance_hres`,
- `QueryCustomPolicy_*`,
- `QI_IObjectWithSite_hres`, `SetSite_hres`.
- Test COM identities:
- `CLSID_TestObj`, `CLSID_TestObjInst`,
- `GUID_CUSTOM_CONFIRMOBJECTSAFETY`.
- Stubbed components:
- `IInternetHostSecurityManager`,
- host/caller `IServiceProvider::QueryService`,
- `IClassFactory`,
- script-visible `IDispatchEx` objects (`reportSuccess`, global `ok`).
- `set_safety_options()` toggles `INTERFACE_USES_SECURITY_MANAGER`.

**Dependencies**
- Active Scripting, `urlmon` security policy APIs, `mshtmhst` (`CONFIRMSAFETY`), COM registry/class registration.
- Wine test runtime and Windows registry manipulation for ProgID/CLSID mapping.

**Integration role**
- Exercises the host-security-object-creation pipeline end to end:
- policy lookup,
- URL action gating,
- class instantiation,
- custom safety policy,
- optional `IObjectWithSite::SetSite`,
- script method invocation.
- Also covers `GetObject` moniker paths and error returns.

**Risks**
- State-heavy global knobs can leak between scenarios if not reset.
- Registry/class registration dependency can be environment-fragile.
- Some platform-specific behavior is already marked (`broken(...)`, skip paths).

**Study notes**
- Start with `create_script()` for baseline environment and safety mode.
- Then read `test_CreateObject()` as a matrix of failure-injection scenarios.
- `test_GetObject()` adds moniker-specific and access-denial semantics.


## `sources/gaming/wine/dlls/vbscript/tests/error.vbs`
**Purpose**
- Script-level error-semantics suite: `On Error` behavior, HRESULT-to-VB error mapping, control-flow interactions, object-required failures, and `Err` object field propagation.

**Important symbols/configuration**
- Extensive HRESULT constants plus VB-specific expected numbers (e.g., `VB_E_FORLOOPNOTINITIALIZED`, `VB_E_OBJNOTCOLLECTION`).
- Core probes:
- `testThrow` (exception interaction with `If/Do/While/For/Select/With`),
- `testOnError`, `testOnErrorClear`,
- `testWithError`, `testWithError2`,
- `testHresMap`, `testVBErrorCodes`,
- `testDivisionByZero`, `testObjectRequired`.
- Uses host-provided helpers/functions (`throwInt`, `throwWithDesc`, `ok`, `reportSuccess`).

**Dependencies**
- VBScript runtime error subsystem (`Err`) and engine statement semantics.
- External harness functions that intentionally throw HRESULTs.

**Integration role**
- Ensures runtime preserves VBScript-compatible error state transitions and numeric mappings in complex execution contexts.
- Acts as regression guard for parser/runtime changes affecting control-flow exception behavior.

**Risks**
- Depends on specific legacy error-number mapping contracts; cross-engine differences can surface.
- `Option Explicit` tests intentionally rely on undeclared variable faults; parser behavior changes can impact these assertions.

**Study notes**
- Separate concerns while reading:
1. error state lifecycle (`Err.clear`, `On Error` modes),
2. mapping layer (HRESULT → `Err.Number`),
3. control-flow side effects when exceptions occur,
4. object-required cases (`Is`, `With`, `Nothing` handling).


