# Research: sources/gaming/wine/dlls/scrobj/tests/Makefile.in

Source group: `group-019410-7e7ff0ce39eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/scrobj/tests/Makefile.in`
- **Purpose**: Defines the Wine test DLL target for `scrobj` tests and its build inputs.
- **Important symbols/configuration**:
  - `TESTDLL = scrobj.dll` ties tests to the `scrobj` module test harness.
  - `IMPORTS = oleaut32 ole32 advapi32 uuid` declares runtime linkage for COM, automation, registry, and GUID support.
  - `SOURCES = rsrc.rc scrobj.c` includes both C test logic and embedded test resource payload.
- **Dependencies**: Wine test build system, Windows COM/registry APIs via imported system DLLs.
- **Integration role**: Connects test code + resource script into a runnable Wine conformance test binary.
- **Risks**: Missing/changed import requirements can cause runtime failures even when compile succeeds.
- **Study notes**: Resource inclusion is essential here because test data (`.wsc`) is loaded from embedded resources, not filesystem source directly.

### `sources/gaming/wine/dlls/scrobj/tests/rsrc.rc`
- **Purpose**: Embeds `scrobj.wsc` into the test binary as a custom resource.
- **Important symbols/configuration**:
  - `/* @makedep: scrobj.wsc */` ensures build dependency tracking.
  - `scrobj.wsc 40 "scrobj.wsc"` stores the XML component file under resource type `40`.
- **Dependencies**: Windows resource compiler behavior and runtime resource APIs (`FindResource`, `LoadResource`, etc. in test code).
- **Integration role**: Provides deterministic in-binary test input for registration/object-creation scenarios.
- **Risks**: Hardcoded numeric resource type (`40`) must match loader logic in `scrobj.c`; mismatch breaks test setup.
- **Study notes**: This design avoids relying on external file paths during test execution.

### `sources/gaming/wine/dlls/scrobj/tests/scrobj.c`
- **Purpose**: Full conformance test for `scrobj.dll` `DllInstall` + scriptlet object creation/invocation pipeline, including COM registration behavior and ActiveScript host interactions.
- **Important symbols/configuration**:
  - `pDllInstall`: dynamic entrypoint fetched from `scrobj.dll`.
  - CLSIDs: `CLSID_WineTest` (object under test), `CLSID_TestScript`/`TESTSCRIPT_CLSID` (mock script engine registration).
  - Expectation framework macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`, etc.) enforce exact call ordering.
  - `parse_flags`, `support_clone`: control expected parser behavior and clone-path branching.
  - Mock COM implementations:
    - `IDispatchEx` (`DispatchEx_*`) for globals exposure and method/property dispatch checks.
    - `IActiveScriptParse` and `IActiveScript` stubs validating host-engine contract.
    - `IClassFactory` stub (`script_cf`) for WTScript engine activation.
- **Dependencies**:
  - COM/ActiveScript interfaces (`ole2.h`, `activscp.h`, `dispex.h`, etc.).
  - Registry APIs (`advapi32`) for class/progid validation.
  - Wine test framework (`wine/test.h`) and `todo_wine` compatibility markers.
- **Integration role**:
  - Registers temporary WTScript engine class + registry keys.
  - Extracts embedded `.wsc` resource to temp file.
  - Calls `DllInstall(TRUE/FALSE, file)` and validates registration/unregistration key trees.
  - Instantiates produced class via `IClassFactory`, tests `IDispatchEx` lookup/invoke semantics across VBScript/JScript/custom script members.
  - Verifies lifecycle transitions (`SetScriptSite`, script states, `Close`, clone fallback behavior).
- **Risks**:
  - Heavy reliance on precise COM callback ordering makes tests brittle to legitimate implementation refactors.
  - Uses global mutable state (`site`, `state`, expectation flags), which is fragile if test isolation changes.
  - Registry operations under `HKEY_CLASSES_ROOT` are sensitive to permission/environment differences.
  - `todo_wine` indicates known divergence; behavior may vary across Wine versions/platforms.
- **Study notes**:
  - Key behavior under test: scrobj creates a validation script engine instance, then either clones or reconstructs engine state for object instances.
  - `ActiveScript_Clone` intentionally toggles between `E_NOTIMPL` and success to exercise both fallback and clone-supported paths.
  - Invocation checks distinguish dispatch flags (`METHOD`, `PROPERTYGET`, `PROPERTYPUT`) and LCID/caller propagation.

### `sources/gaming/wine/dlls/scrobj/tests/scrobj.wsc`
- **Purpose**: Test script component definition consumed by `scrobj.dll` during `DllInstall` and runtime dispatch generation.
- **Important symbols/configuration**:
  - `<registration ... progid="WineTest" version="1.23" classid="{a8a8...}">` drives registry expectations asserted in tests.
  - `<public>` declares:
    - methods: `vbAddOne`, `jsAddTwo`, `wtTest`
    - property: `gsProp` with `<get>` and `<put>`.
  - Script bodies:
    - VBScript `vbAddOne(n)=n+1`
    - JScript `jsAddTwo(n)=n+2`
    - WTScript body text `WTTest body` (validated by parser mock).
- **Dependencies**: `scrobj.dll` parser/registration logic; installed scripting engines for VBScript/JScript; test-registered WTScript engine.
- **Integration role**: Canonical fixture that exercises multi-language script loading plus public dispatch surface synthesis.
- **Risks**:
  - Mixed-language behavior depends on script engine availability/compatibility.
  - XML details (case, parameter tags, PI node) may trigger parser edge cases across implementations.
- **Study notes**:
  - WTScript section is not executable logic here; its text is used to verify parser invocation path and parse flags.
  - Public interface in XML directly maps to `IDispatchEx` IDs and invoke tests in `scrobj.c`.

