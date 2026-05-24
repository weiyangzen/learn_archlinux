# Research: sources/gaming/wine/programs/wscript/tests/Makefile.in

Source group: `group-020471-1af649bc1f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/wscript/tests/Makefile.in`
- **Purpose:** Defines the Wine test target for `wscript` program tests.
- **Important symbols/configuration:**
  - `TESTDLL = wscript.exe` ties tests to the `wscript` test module.
  - `IMPORTS = ole32 oleaut32 psapi advapi32` declares required Win32/COM/registry/process APIs.
  - `SOURCES = rsrc.rc run.c` compiles C test logic plus embedded script resources.
- **Dependencies:** Wine test build system, COM libs (`ole32`, `oleaut32`), process inspection (`psapi`), registry APIs (`advapi32`).
- **Integration role:** Build glue that packages C harness and JS/VBS resource payloads into one runnable Wine test binary.
- **Risks/study notes:** Import list indicates runtime behavior relies on COM registration and process path queries; failures here often surface as skips rather than hard test crashes.

### FILE: `sources/gaming/wine/programs/wscript/tests/rsrc.rc`
- **Purpose:** Embeds script test files as resources consumed by the C harness.
- **Important symbols/configuration:**
  - Resource type is `TESTSCRIPT`.
  - Includes `run.js` and `run.vbs` as named resources.
  - `@makedep` directives ensure rebuilds when script files change.
- **Dependencies:** Resource compiler + Wine build dependency tracking.
- **Integration role:** Enables `EnumResourceNamesA(..., "TESTSCRIPT", ...)` in `run.c` to auto-discover and execute script tests.
- **Risks/study notes:** Resource-name-driven execution means filename/resource-name mismatches break discovery silently except for test failures.

### FILE: `sources/gaming/wine/programs/wscript/tests/run.c`
- **Purpose:** Main Wine test harness for `wscript.exe` and `cscript.exe` behavior, plus COM exposure of a test ActiveX object (`Wine.Test`).
- **Important symbols/configuration:**
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`, etc.) enforce callback sequencing (`reportSuccess`).
  - DISPIDs map script-visible methods/properties: `ok`, `trace`, `reportSuccess`, and wscript path/name properties.
  - `TESTOBJ_CLSID`/`CLSID_TestObj` and class factory expose `IDispatch` object to scripts.
  - Registry key setup: `HKCR\Wine.Test\CLSID` -> CLSID string.
  - `CoRegisterClassObject(..., CLSCTX_SERVER, REGCLS_MULTIPLEUSE, ...)` registers runtime class object.
- **Dependencies:**
  - COM (`ole32`, `oaidl`), BSTR/VARIANT handling (`oleaut32`), process path lookup (`psapi` `GetModuleFileNameExW`), registry (`advapi32`), Win32 process/pipe APIs.
  - Wine test framework (`wine/test.h`) for assertions/skips.
- **Integration role:**
  - Enumerates `TESTSCRIPT` resources and runs each via temporary files (`run_script`).
  - Injects script args (`arg1 2 ar3`) and validates `WScript.Arguments`.
  - Adds targeted `cscript` tests: option parsing, `//nologo`, usage/no-file behavior, stdout vs stderr routing, nonexistent file errors, host-option consumption after filename.
- **Risks:**
  - Uses fixed buffers and `sprintf` (`MAX_PATH` command strings) with potential truncation/overflow risk if paths/args grow.
  - Single `ReadFile` per stream can miss large output; assertions assume short output.
  - Writes under `HKEY_CLASSES_ROOT`; permission/environment differences can force skips/failures.
  - Global mutable state (`script_name`, `wscript_process`) is not thread-safe (acceptable for single-thread test flow).
  - Stub refcounting (`AddRef`/`Release` return constants) is test-only and non-production COM behavior.
- **Study notes:**
  - Good reference for minimal in-proc `IDispatch` + class factory test object wiring.
  - Captures compatibility nuances: Wine intentionally treats some `/...` tokens as filenames for Unix path friendliness.

### FILE: `sources/gaming/wine/programs/wscript/tests/run.js`
- **Purpose:** JScript functional test of `WScript`/`WSH` host object semantics via `Wine.Test` ActiveX bridge.
- **Important symbols/configuration:**
  - Creates `winetest = new ActiveXObject("Wine.Test")`.
  - Validates host identity and metadata (`Name`, `Version`, `BuildVersion`, `FullName`, `Path`, `ScriptName`, `ScriptFullName`).
  - Validates `Arguments` values/count/length and out-of-range exception.
  - Tests mutable properties/methods: `Interactive`, `Sleep(0)`, `Sleep(-1)` exception, `Timeout` set/reset/negative exception.
  - Tests `WScript.CreateObject("Wine.Test")` success and nonexistent progid failure.
  - Ends with `winetest.reportSuccess()`.
- **Dependencies:** JScript engine inside `wscript`, COM ActiveX activation, DISPIDs implemented in `run.c`.
- **Integration role:** Primary script-level conformance checks for JScript host behavior and COM plumbing from C harness.
- **Risks/study notes:** Uses strict value/type checks, so host behavioral drift (especially exception semantics) will break quickly; case-insensitive path compare handled by `.toUpperCase()`.

### FILE: `sources/gaming/wine/programs/wscript/tests/run.vbs`
- **Purpose:** VBScript counterpart focused on `WScript.Timeout` behavior and `WScript is WSH` identity.
- **Important symbols/configuration:**
  - `Option Explicit` enforces declared variables.
  - `CreateObject("Wine.Test")` for assertion callback surface.
  - Confirms default timeout, type name (`Long`), set/reset flow.
  - Negative timeout path uses `On Error Resume Next` and expects `Err.Number = 5`; also verifies timeout value unchanged.
  - Ends with `winetest.reportSuccess()`.
- **Dependencies:** VBScript engine under `wscript`, COM activation of `Wine.Test`.
- **Integration role:** Adds language-specific validation where VBScript error signaling differs from JScript exceptions.
- **Risks/study notes:** Relies on exact VB runtime error code (`5`) for invalid procedure call/argument; behavior portability hinges on VBScript compatibility fidelity.

