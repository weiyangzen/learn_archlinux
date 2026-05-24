# Research: sources/gaming/wine/dlls/windows.ui/tests/uisettings.c

Source group: `group-019706-86889dfc28cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.ui/tests/Makefile.in`

- **Purpose**: Defines the Wine test module build inputs for `windows.ui` tests.
- **Important configuration**:
  - `TESTDLL = windows.ui.dll`: test target DLL.
  - `IMPORTS = combase advapi32 user32`: required runtime/imported Win32/COM libraries.
  - `SOURCES = corewindow.c uisettings.c`: test source units included in this test binary.
- **Dependencies**:
  - Build/link dependency on COM base (`combase`) and registry/UI APIs (`advapi32`, `user32`) used by tests.
- **Integration role**:
  - Wires these tests into Wine’s test harness for the `windows.ui` area.
- **Risks**:
  - Missing imports would surface as unresolved symbols when tests expand.
- **Study notes**:
  - This file is minimal but indicates the tested surface is split into CoreWindow and UISettings behavior.

## FILE: `sources/gaming/wine/dlls/windows.ui/tests/corewindow.c`

- **Purpose**: Verifies WinRT activation and baseline COM interface behavior for `Windows.UI.Core.CoreWindow`.
- **Important symbols/configuration**:
  - `check_interface_()`: reusable `QueryInterface` assertion helper.
  - `test_CoreWindow()`: activates runtime class and validates:
    - factory interface support (`IUnknown`, `IAgileObject`, `IInspectable`, `IActivationFactory`, `ICoreWindowStatic`);
    - `ICoreWindowStatic_GetForCurrentThread()` behavior (expects `S_OK` + `NULL` window on current thread).
  - `START_TEST(corewindow)`: initializes WinRT (`RoInitialize(RO_INIT_MULTITHREADED)`), runs test, uninitializes.
- **Dependencies**:
  - WinRT string/activation APIs: `WindowsCreateString`, `RoGetActivationFactory`, `RoInitialize`.
  - Windows UI Core contracts from `windows.ui.core.h`.
  - Wine test harness macros (`ok`, `win_skip`, `broken`).
- **Integration role**:
  - Guards Wine compatibility for CoreWindow activation semantics and interface shape.
  - Uses `win_skip` when runtime class is unregistered, avoiding false failures on unsupported setups.
- **Risks**:
  - Contains Windows-crash-marked blocks (`if (0)`): known invalid-arg probes are intentionally disabled, so error-path coverage is partial.
  - Expects specific refcount (`IActivationFactory_Release` returns `1`), which can be brittle if implementation internals change.
- **Study notes**:
  - The “How to create a ICoreWindow?” comment and `GetForCurrentThread == NULL` expectation imply this test captures current observed behavior, not full object lifecycle creation.

## FILE: `sources/gaming/wine/dlls/windows.ui/tests/uisettings.c`

- **Purpose**: Broad behavioral test suite for `Windows.UI.ViewManagement` WinRT classes (`UISettings`, `AccessibilitySettings`) including color/theme mapping, animation flags, and weak references.
- **Important symbols/configuration**:
  - Registry paths:
    - Theme key: `HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize`, value `AppsUseLightTheme`.
    - Accent key: `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Accent`, value `AccentPalette`.
  - Helpers:
    - `get_app_theme()`, `set_app_theme()`;
    - `get_accent_palette()`, `set_accent_palette()`, `delete_accent_palette()`;
    - `reset_color()`, `compare_dword_color()`, `check_interface_()`.
  - Core tests:
    - `test_UISettings()`: activation, interface matrix (`IUISettings`, `IUISettings2`, `IUISettings3`, agile/weak-ref support), text scale factor range, animation and color checks in light/dark theme.
    - `test_UIElementColor()`: maps many `UIElementType` values to `GetSysColor`; unknown/unsupported types expected to zero color.
    - `test_AnimationsEnabled()`: correlates WinRT property with `SPI_GET/SETCLIENTAREAANIMATION`.
    - `test_AccentColor()`: validates accent family (`Accent`, dark/light variants) against palette entries.
    - `test_UISettings_weak_ref()`: validates `IWeakReferenceSource` and post-destruction resolve semantics (`S_OK` with null target).
    - `test_AccessibilitySettings()`: `HighContrast` vs `SPI_GETHIGHCONTRAST`.
  - `START_TEST(uisettings)`: `RoInitialize`/`RoUninitialize` wrapper.
- **Dependencies**:
  - WinRT APIs/interfaces: `roapi.h`, `windows.foundation.h`, `windows.ui.h`, `windows.ui.viewmanagement.h`, `weakreference.h`.
  - Win32 APIs: registry (`advapi32`), system parameters and colors (`user32`).
  - Wine test harness for assertions/compat gating (`broken`, `win_skip`).
- **Integration role**:
  - Acts as a conformance layer between Wine’s WinRT/UI implementations and observable Windows behavior across themes, accessibility, and weak references.
  - Explicitly documents compatibility tolerances (e.g., `broken(E_NOINTERFACE)` for older Windows behavior).
- **Risks**:
  - Tests mutate user-scoped registry/theme and system animation settings; cleanup is attempted but failures can leave side effects.
  - `set_accent_palette()` passes `(const BYTE *)&colors` (pointer-to-array variable) rather than buffer base `colors`; likely works accidentally due to address equivalence but is type-fragile.
  - Multiple “Crash on Windows” guarded blocks reduce negative-argument robustness checks.
  - Environment-sensitive checks (runtime class registration, permissions, policy restrictions) can cause skips or brittle results.
- **Study notes**:
  - Good reference for expected COM/WinRT interface contracts and real-world behavioral mapping of UISettings to classic Win32 settings.
  - Useful to compare against implementation code when debugging theme/color discrepancies or weak-reference lifetime bugs.

