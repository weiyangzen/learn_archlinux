# Research: sources/gaming/wine/dlls/iertutil/tests/Makefile.in

Source group: `group-018902-201fcf4b4156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/iertutil/tests/Makefile.in`

- **Purpose**: Defines the Wine test module build inputs for `iertutil.dll` tests.
- **Important symbols/config**:
  - `TESTDLL = iertutil.dll`: binds this test target to the `iertutil` DLL test suite.
  - `IMPORTS = combase uuid`: links against COM base and UUID support libraries needed by WinRT/COM interface usage in tests.
  - `SOURCES = iertutil.c`: single test source file.
- **Dependencies**:
  - Wine test build system conventions for `Makefile.in`.
  - Runtime linkage to COM-related import libs.
- **Integration role**:
  - Entry point for including these tests in Wine’s test harness build for `dlls/iertutil`.
- **Risks**:
  - Minimal here; misconfigured imports would break link/resolve for COM GUID/interface operations used in `iertutil.c`.
- **Study notes**:
  - This file is strictly declarative; behavioral coverage is entirely in `iertutil.c`.

---

### `sources/gaming/wine/dlls/iertutil/tests/iertutil.c`

- **Purpose**: Validates WinRT `Windows.Foundation.Uri` behavior exposed through `iertutil`, including factory COM identity, URI creation error handling, normalization/parsing, and property getters.
- **Important symbols/config**:
  - `test_IUriRuntimeClassFactory()`:
    - Initializes WinRT with `RoInitialize(RO_INIT_MULTITHREADED)`.
    - Activates `Windows.Foundation.Uri` via `RoGetActivationFactory`.
    - Verifies `QueryInterface` identity consistency across `IActivationFactory`, `IInspectable`, `IAgileObject`, `IUriRuntimeClassFactory`.
    - Checks `IUriRuntimeClassFactory_CreateUri` for `E_POINTER` on null input and `S_OK` on valid URI.
  - `test_IUriRuntimeClass()`:
    - Large table-driven test vector (`tests[]`) with expected values for:
      - `RawUri`, `AbsoluteUri`, `DisplayUri`, `Domain`, `Extension`, `Fragment`, `Host`, `Password`, `Path`, `Query`, `SchemeName`, `UserName`, `Port`, plus invalid flag.
    - Covers invalid syntax and many valid edge cases: default ports, IPv4/IPv6, whitespace/percent encoding, backslash normalization, dot-segment removal, implicit file scheme, case normalization, custom schemes.
    - Uses helper macros:
      - `TEST_HSTRING(prop)` for string property getter checks and null/non-null expectations.
      - `TEST_INT32(prop)` for integer getter checks with `S_FALSE` when port is undefined (`-1`).
  - `START_TEST(iertutil)` runs both test blocks.
- **Dependencies**:
  - WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `IActivationFactory`, `IUriRuntimeClassFactory`, `IUriRuntimeClass`.
  - Windows string APIs: `WindowsCreateString`, `WindowsGetStringRawBuffer`, `WindowsDeleteString`.
  - Wine test framework: `ok`, `win_skip`, `winetest_push_context/pop_context`, `broken`.
  - Headers: `roapi.h`, `winstring.h`, `windows.foundation.h`, `initguid.h`.
- **Integration role**:
  - Acts as conformance/regression coverage for Wine’s `Windows.Foundation.Uri` implementation pathway in `iertutil`, especially around parsing/normalization semantics and COM interface behavior.
- **Risks**:
  - Platform variance: explicitly tolerates `REGDB_E_CLASSNOTREG` and skips when runtime class is unavailable.
  - High sensitivity to URI normalization details; implementation changes can cause broad regression failures.
  - Possible maintenance fragility from very large expected-value table if upstream Windows behavior differences are discovered later.
- **Study notes**:
  - The table is the core specification surrogate; reviewing category blocks in comments gives a practical map of expected URI semantics.
  - First-loop-only interface checks (`if (i == 0)`) validate COM identity assumptions once, reducing repeated overhead while still guarding interface contracts.

