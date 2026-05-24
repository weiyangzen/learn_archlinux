# Research: sources/gaming/wine/dlls/graphicscapture/tests/graphicscapture.c

Source group: `group-018870-a48664e9ac69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/graphicscapture/tests/Makefile.in`

**Purpose**
Defines the Wine test module build inputs for `graphicscapture` tests.

**Important symbols / configuration**
- `TESTDLL = graphicscapture.dll`: test binary target.
- `IMPORTS = combase`: links COM base support, required for activation/WinRT COM usage.
- `SOURCES = graphicscapture.c`: single test source file.

**Dependencies**
- Build-time dependency on Wine test infrastructure and `combase` import set.

**Integration role**
- Registers this test into Wine’s `dlls/graphicscapture/tests` suite so it is compiled and run with other Wine conformance tests.

**Risks**
- Minimal file-level risk; incorrect `IMPORTS` would break COM/activation calls at link/runtime.
- Single-source setup means all coverage depends on `graphicscapture.c`.

**Study notes**
- This file is purely declarative; behavior and coverage depth are entirely in the C test file.


### FILE: `sources/gaming/wine/dlls/graphicscapture/tests/graphicscapture.c`

**Purpose**
Conformance test for WinRT `Windows.Graphics.Capture.GraphicsCaptureSession` activation and statics behavior in Wine.

**Important symbols / configuration**
- `check_interface_()` + `check_interface` macro: asserts `QueryInterface` success for expected COM interfaces.
- `test_GraphicsCaptureSessionStatics()`:
  - Creates `HSTRING` for runtime class name.
  - Calls `RoGetActivationFactory` for `IActivationFactory`.
  - Verifies interfaces: `IUnknown`, `IInspectable`, `IAgileObject`.
  - Queries `IID_IGraphicsCaptureSessionStatics`.
  - Calls `IGraphicsCaptureSessionStatics_IsSupported`.
  - Uses `todo_wine` expecting `res == TRUE`.
  - Verifies refcounts on release (`session_statics` -> 1, `factory` -> 0).
- `START_TEST(graphicscapture)`:
  - `RoInitialize(RO_INIT_MULTITHREADED)` setup.
  - Runs test function.
  - `RoUninitialize()` teardown.

**Dependencies**
- WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `IActivationFactory`, `IInspectable`.
- String API: `WindowsCreateString`, `WindowsDeleteString`.
- WinRT interface headers: `windows.foundation.h`, `windows.graphics.capture.h`.
- Wine test framework: `ok`, `todo_wine`, `win_skip`, `broken`.

**Integration role**
- Validates Wine’s implementation/registration of Graphics Capture runtime class and COM interface surface, especially factory access and static capability query.

**Risks**
- Environment sensitivity: explicitly handles `REGDB_E_CLASSNOTREG` and skips if runtime class missing.
- Assumes `RoInitialize` returns `S_OK`; does not accept alternate success codes.
- `check_interface_()` unconditionally releases queried interface after assertion; if assertion fails hard behavior depends on test framework flow.

**Study notes**
- `todo_wine` on `IsSupported == TRUE` indicates known gap/unstable parity area in Wine.
- `broken(REGDB_E_CLASSNOTREG)` marks expected divergence on some setups.
- Refcount assertions provide useful signal for COM lifetime correctness beyond functional API success.

