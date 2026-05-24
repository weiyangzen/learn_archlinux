# Research: sources/gaming/wine/dlls/windows.globalization/tests/globalization.c

Source group: `group-019667-eaef47914c6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.globalization/tests/Makefile.in`

- **Purpose:** Declares the Wine test module for `windows.globalization` and its source list.
- **Important configuration:**
  - `TESTDLL = windows.globalization.dll` ties this test binary to the target DLL namespace.
  - `IMPORTS = combase uuid` indicates COM/WinRT-related link-time dependencies.
  - `SOURCES = globalization.c` makes this a single-compilation-unit test.
- **Dependencies:** Wine test build system conventions (`Makefile.in` format), COM base libs (`combase`, `uuid`).
- **Integration role:** Entry point for building/running this test in Wine’s DLL test harness; ensures `globalization.c` gets compiled into the right test target.
- **Risks:** Minimal by itself; incorrect `IMPORTS` or filename drift would cause build/link failures.
- **Study notes:** This file is a mapping layer; behavioral coverage lives entirely in `globalization.c`.

## FILE: `sources/gaming/wine/dlls/windows.globalization/tests/globalization.c`

- **Purpose:** WinRT/COM conformance tests for `Windows.Globalization` and related `Windows.System.UserProfile` APIs under Wine.
- **Core test areas:**
  - `test_GlobalizationPreferences()` validates activation of `Windows.System.UserProfile.GlobalizationPreferences`, interface identity/agility, and returned language/calendar/clock/currency/geography data.
  - `test_Language()` validates `Windows.Globalization.Language` factory behavior, language tag normalization, invalid tag rejection, and `ILanguage2::get_LayoutDirection`.
  - `test_GeographicRegion()` validates default activation and factory-created `GeographicRegion` objects plus `CodeTwoLetter`.
  - `test_ApplicationLanguages()` validates `ApplicationLanguages::Languages` vector contents include user default locale.
- **Important symbols/configuration:**
  - `check_interface_()` helper enforces successful `QueryInterface` for required IIDs.
  - Dynamic optional API probe: `pGetUserDefaultGeoName` via `GetProcAddress` allows cross-version behavior checks.
  - WinRT bootstrap/teardown in `START_TEST(globalization)`: `RoInitialize(RO_INIT_MULTITHREADED)` and `RoUninitialize()`.
  - Compatibility annotations: `broken(...)` and `todo_wine` encode known Windows-version quirks and unimplemented Wine behavior.
- **Dependencies:**
  - WinRT/COM headers and interfaces: `roapi.h`, `windows.foundation.h`, `windows.globalization.h`, `windows.system.userprofile.h`.
  - Windows string/runtime APIs: `WindowsCreateString`, `WindowsGetStringRawBuffer`, `WindowsDeleteString`, `WindowsCompareStringOrdinal`.
  - Locale APIs: `GetUserDefaultLocaleName`, `GetLocaleInfoEx`, optional `GetUserDefaultGeoName`.
  - Wine test framework: `wine/test.h` (`ok`, `win_skip`, `todo_wine`, `broken`, context helpers).
- **Integration role:** Acts as regression/spec-lock tests for Wine’s WinRT globalization implementation; captures expected COM identity, reference counts, error codes (`E_BOUNDS`, `E_INVALIDARG`, `E_NOINTERFACE`), and locale-driven outputs.
- **Risks and fragility points:**
  - Environment-sensitive assertions (user locale/region, OS registration state) can vary across hosts.
  - Some checks depend on runtimeclass registration and skip otherwise (`REGDB_E_CLASSNOTREG`).
  - `todo_wine` marks known gaps; behavior may intentionally fail in current Wine.
  - Reference-count expectations (`Release` returning exact values) can be brittle if implementation internals change.
- **Study notes:**
  - Good example of Wine style for cross-version Windows behavior: combine strict checks with `broken(...)`.
  - Demonstrates expected semantics for `IVectorView<HSTRING>` (`GetAt`, `GetMany`, `IndexOf`, bounds handling).
  - Useful template for testing WinRT activation factories and interface identity equivalence across queried interfaces.

