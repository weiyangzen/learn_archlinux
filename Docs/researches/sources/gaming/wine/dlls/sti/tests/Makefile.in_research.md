# Research: sources/gaming/wine/dlls/sti/tests/Makefile.in

Source group: `group-019491-601e7a7eebb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/sti/tests/Makefile.in`

- **Purpose**
  - Defines the Wine test module build inputs for STI (`sti.dll`) tests.

- **Important symbols/configuration**
  - `TESTDLL = sti.dll`: test target is tied to the STI DLL test suite.
  - `IMPORTS = uuid ole32`: links against COM/GUID-related libs needed by the test code.
  - `SOURCES = sti.c`: single test source file in this unit.

- **Dependencies**
  - Build-time dependency on Wine test infrastructure and imported DLL libs (`uuid`, `ole32`).

- **Integration role**
  - Registers this test as part of Wine’s DLL conformance tests for STI behavior.

- **Risks / observations**
  - Minimal build file; primary risk is dependency drift (if test source adds APIs but `IMPORTS` is not updated).

- **Study notes**
  - Useful as the entry point to understand what runtime components the test expects (`ole32` strongly implies COM path coverage).

---

### FILE: `sources/gaming/wine/dlls/sti/tests/sti.c`

- **Purpose**
  - COM conformance tests for STI creation and behavior in Wine vs Windows, especially A/W selection semantics, COM aggregation behavior, and launch-app registry APIs.

- **Important symbols/configuration**
  - Dynamic STI entry points:
    - `pStiCreateInstance`
    - `pStiCreateInstanceA`
    - `pStiCreateInstanceW`
  - Loader/setup:
    - `init_function_pointers()` loads `sti.dll` and resolves exported functions.
  - Aggregation probe objects:
    - `aggregator_vtbl` with custom `QueryInterface/AddRef/Release`
    - `aggregator_addref_called` flag to detect delegation.
  - Test cases:
    - `test_version_flag_versus_aw()`
    - `test_stillimage_aggregation()`
    - `test_launch_app_registry()`
  - Harness entry:
    - `START_TEST(sti)` with `CoInitialize/CoUninitialize`.

- **Dependencies**
  - Win32/COM headers: `windef.h`, `winbase.h`, `sti.h`, `guiddef.h`, `devguid.h`, `initguid.h`.
  - Wine test framework: `wine/test.h` (`ok`, `skip`, `win_skip`, `todo_wine`, `broken`).
  - COM runtime APIs: `CoInitialize`, `CoCreateInstance`, interface `QueryInterface/AddRef/Release`.

- **Integration role**
  - Validates STI DLL behavior in Wine against observed Windows behavior, including quirks:
    - neutral vs ANSI/Unicode constructor export behavior under `STI_VERSION_FLAG_UNICODE`
    - aggregation handling and interface delegation patterns
    - launch application registration permissions/cleanup.

- **Risks / behavior gaps highlighted by tests**
  - Uses dynamic export lookup; missing exports cause `win_skip` rather than hard fail.
  - Some behavior is intentionally marked uncertain/Windows-specific (`todo_wine`, `broken`, comments about Windows segfault on `IStillImageW_WriteToErrorLog`).
  - Registry test may be environment/privilege-sensitive (`E_ACCESSDENIED` accepted).
  - Aggregation expectations are subtle and non-intuitive; potential compatibility regressions if COM semantics are “cleaned up” without matching Windows quirks.

- **Study notes**
  - Treat this file as a behavioral spec-by-test for STI COM edge cases, not just happy-path API checks.
  - The aggregation section is the most compatibility-critical and least intuitive; read it as documenting empirically observed Windows behavior.
  - Cleanup discipline is good (release interfaces, unregister app, free library), so failures are likely semantic rather than leak-related.

