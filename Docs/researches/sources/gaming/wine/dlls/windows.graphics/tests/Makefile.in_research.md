# Research: sources/gaming/wine/dlls/windows.graphics/tests/Makefile.in

Source group: `group-019669-6d5c023aad47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.graphics/tests/Makefile.in`

- **Purpose**: Declares a Wine test module for `windows.graphics.dll` and lists test sources.
- **Important configuration**:
  - `TESTDLL = windows.graphics.dll`: binds this test to that DLL test target.
  - `IMPORTS = combase`: links COM base support needed by WinRT/COM activation calls.
  - `SOURCES = graphics.c`: single test implementation unit.
- **Dependencies**: Wine build/test system conventions for `Makefile.in`; `combase` runtime.
- **Integration role**: Registers this test in Wine’s DLL test suite so `graphics.c` runs in the automated test harness.
- **Risks**:
  - Minimal file, but incorrect `IMPORTS` would break link/runtime COM calls.
  - Single-source setup means all coverage is concentrated in one C file.
- **Study notes**:
  - Use this file to confirm test target wiring before debugging functional failures in `graphics.c`.
  - If adding new test files, expand `SOURCES` only; keep `TESTDLL` consistent.

### FILE: `sources/gaming/wine/dlls/windows.graphics/tests/graphics.c`

- **Purpose**: Verifies WinRT activation and interface exposure for `Windows.Graphics.Display.DisplayInformation` statics factory in Wine.
- **Important symbols / behavior**:
  - `check_interface` / `_check_interface`: helper that runs `IUnknown_QueryInterface` and asserts expected support (`S_OK` vs `E_NOINTERFACE`).
  - `test_DisplayInformationStatics()`:
    - Creates class-name `HSTRING` for `RuntimeClass_Windows_Graphics_Display_DisplayInformation`.
    - Calls `RoGetActivationFactory(..., IID_IActivationFactory, ...)`.
    - Accepts `REGDB_E_CLASSNOTREG` as a broken/optional state and skips cleanly.
    - Asserts factory supports `IUnknown`, `IInspectable`, `IActivationFactory`, `IDisplayInformationStatics`.
    - Asserts `IAgileObject` is **not** supported.
    - Releases and checks returned refcount equals `1`.
  - `START_TEST(graphics)`:
    - Initializes WinRT via `RoInitialize(RO_INIT_MULTITHREADED)`.
    - Executes the statics test.
    - Calls `RoUninitialize()`.
- **Dependencies**:
  - WinRT/COM APIs: `WindowsCreateString`, `WindowsDeleteString`, `RoInitialize`, `RoGetActivationFactory`, `RoUninitialize`.
  - Generated WinRT headers: `windows.graphics.display.h` with `WIDL_using_Windows_Graphics_Display`.
  - Wine test framework: `wine/test.h` (`ok`, `win_skip`, `broken`).
- **Integration role**: Acts as conformance coverage for Wine’s `windows.graphics` implementation/registration and COM interface contract of DisplayInformation activation factory.
- **Risks / fragility**:
  - Refcount assertion (`Release` returns `1`) can be brittle if internal reference ownership changes.
  - `IAgileObject` expectation hardcodes current non-support; future implementation changes could require test update.
  - Skipping on `CLASSNOTREG` reduces false failures but can hide missing registration regressions if overused.
  - No guard for alternate `RoInitialize` return (`S_FALSE`) may be stricter than some COM-init patterns.
- **Study notes**:
  - Good template for Wine WinRT factory tests: init RO runtime, activate by runtime class string, QI contract checks, structured skip on unregistered class.
  - To extend coverage, add method-level tests on `IDisplayInformationStatics` after successful factory acquisition.

