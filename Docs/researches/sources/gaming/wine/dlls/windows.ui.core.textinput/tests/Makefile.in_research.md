# Research: sources/gaming/wine/dlls/windows.ui.core.textinput/tests/Makefile.in

Source group: `group-019703-f895121ded6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.ui.core.textinput/tests/Makefile.in`

- **Purpose**: Defines the Wine test module build inputs for `windows.ui.core.textinput` tests.
- **Important configuration**
  - `TESTDLL = windows.ui.core.textinput.dll`: test binary is attached to this DLL test target.
  - `IMPORTS = combase`: links COM base support needed for WinRT/COM activation paths used in tests.
  - `SOURCES = textinput.c`: single test source file.
- **Dependencies**: Build-time dependency on Wine test infrastructure and `combase` import library.
- **Integration role**: Registers this test unit into Wine’s DLL test build so it runs with the broader conformance/regression suite.
- **Risks**
  - Minimal, but wrong `IMPORTS` or source list would cause link/runtime failures or silently missing coverage.
- **Study notes**
  - This file is declarative glue; behavior and assertions are entirely in `textinput.c`.

## `sources/gaming/wine/dlls/windows.ui.core.textinput/tests/textinput.c`

- **Purpose**: Validates WinRT activation and interface surface behavior for text input/view-management runtime classes under Wine.
- **Important symbols and test structure**
  - `check_interface()` helper: central COM contract check via `QueryInterface`; asserts expected support or `E_NOINTERFACE`.
  - `test_CoreInputViewStatics()`: activates `Windows.UI.ViewManagement.Core.CoreInputView`, validates factory interfaces and non-support of `IAgileObject` on factory.
  - `test_CoreInputView()`: gets `ICoreInputView` via statics, checks support for `ICoreInputView{,2,3,4}`, agility/weak ref, and calls `GetCoreInputViewOcclusions()`.
  - `test_CoreTextServicesManager()`: activates `Windows.UI.Text.Core.CoreTextServicesManager`, obtains per-view manager, validates interface support boundaries.
  - `START_TEST(textinput)`: initializes WinRT with `RoInitialize(RO_INIT_MULTITHREADED)`, runs tests, then `RoUninitialize()`.
- **Dependencies**
  - WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `WindowsCreateString`, `IActivationFactory`, `IUnknown`.
  - Generated WinRT headers: `windows.ui.viewmanagement.core.h`, `windows.ui.text.core.h`, `windows.globalization.h`.
  - Wine test framework: `ok`, `win_skip`, `broken`.
  - Weak reference/agility interfaces: `IWeakReferenceSource`, `IAgileObject`.
- **Integration role**
  - Acts as conformance regression coverage for Wine’s implementation/registration of these runtime classes and interfaces.
  - Explicitly tolerates missing runtime class registration (`REGDB_E_CLASSNOTREG`) by skipping, enabling portability across environments where components are not yet present.
- **Risks / fragility points**
  - **Reference-count expectations are strict** (`Release` expected `2`/`1` in places); implementation refcount model changes can break tests even if behavior remains mostly functional.
  - **Per-view APIs** (`GetForCurrentView`) can be environment-sensitive; headless or incomplete UI contexts may affect behavior.
  - **`broken(...)` usage** may hide regressions if overused; currently used only for class-not-registered path.
- **Study notes**
  - Good example of Wine style for WinRT tests: activate by runtime class string, QI-driven capability matrix, skip on missing registration, and verify minimal callable method behavior.
  - Interface checks distinguish factory vs instance contracts, which is important for diagnosing COM object layering issues.

